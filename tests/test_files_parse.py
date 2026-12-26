"""Every Python, YAML, JSON and SQL file in the repository must parse.

- Python: notebook magics (%sql, %pip) are commented out first. Fragments that are only a chain of
  .option(...) calls are checked inside a spark.read chain.
- SQL: parsed with sqlglot's Databricks dialect, one statement at a time. Statements that are valid on
  Databricks but that sqlglot does not know yet are listed in DATABRICKS_ONLY and skipped.
- Listings with a known problem as printed are listed in KNOWN_PRINTED_ISSUES and described in ERRATA.md.
"""
import ast
import json
import logging
import pathlib
import re

import pytest
import sqlglot
import yaml
from sqlglot.errors import ParseError

ROOT = pathlib.Path(__file__).resolve().parents[1]
logging.getLogger("sqlglot").setLevel(logging.ERROR)

FILES = sorted(p for p in list((ROOT / "chapters").rglob("*")) + list((ROOT / "retail_pipeline").rglob("*"))
               if p.is_file() and "__pycache__" not in p.parts)

DATABRICKS_ONLY = [
    r"^RESTORE\s+TABLE",
    r"^UNDROP\s+TABLE",
    r"^DESCRIBE\s+(DETAIL|CATALOG)",
    r"\bCLUSTER\s+BY\b",
    r"\bEXPECT\s*\(",
]

KNOWN_PRINTED_ISSUES = {
    # Lab 15, Step 5: the SQL statement and the CLI commands are printed in one block
    "15.11-lab-deploy-the-retail-bundle-step-5-promote-to.sql",
}


def ids(paths):
    return [str(p.relative_to(ROOT)) for p in paths]


PY = [p for p in FILES if p.suffix == ".py"]
YML = [p for p in FILES if p.suffix == ".yml"]
SQL = [p for p in FILES if p.suffix == ".sql"]
JSONS = [p for p in FILES if p.suffix == ".json"]


@pytest.mark.parametrize("path", PY, ids=ids(PY))
def test_python_parses(path):
    lines = path.read_text().split("\n")
    src = "\n".join(("# " + l if l.lstrip().startswith(("%", "!")) else l) for l in lines)
    code = "\n".join(l for l in src.split("\n") if not l.lstrip().startswith("#")).strip()
    if code.startswith("."):
        src = "_ = (spark.read\n" + code + "\n)"
    ast.parse(src)


@pytest.mark.parametrize("path", YML, ids=ids(YML))
def test_yaml_loads(path):
    assert yaml.safe_load(path.read_text()) is not None


@pytest.mark.parametrize("path", JSONS, ids=ids(JSONS))
def test_json_loads(path):
    text = path.read_text()
    try:
        json.loads(text)
    except json.JSONDecodeError:
        [json.loads(l) for l in text.splitlines() if l.strip()]  # JSON lines


def statements(text):
    text = "\n".join(l for l in text.split("\n") if not l.strip().startswith(("%", "--")))
    return [s.strip() for s in text.split(";") if s.strip()]


@pytest.mark.parametrize("path", SQL, ids=ids(SQL))
def test_sql_parses(path):
    if path.name in KNOWN_PRINTED_ISSUES:
        pytest.xfail("known printed issue, see ERRATA.md")
    for stmt in statements(path.read_text()):
        if any(re.search(p, stmt, re.I | re.S) for p in DATABRICKS_ONLY):
            continue
        stmt = re.sub(r"\$\{\w+\}", "x", stmt)  # pipeline configuration values
        try:
            sqlglot.parse_one(stmt, read="databricks")
        except ParseError as e:
            pytest.fail(f"{path.name}: {e}\n{stmt}")


def test_bundle_structure():
    bundle = yaml.safe_load((ROOT / "retail_pipeline" / "databricks.yml").read_text())
    assert bundle["bundle"]["name"] == "retail_pipeline"
    assert set(bundle["targets"]) == {"dev", "prod"}
    job = yaml.safe_load((ROOT / "retail_pipeline" / "resources" / "retail_daily.job.yml").read_text())
    tasks = job["resources"]["jobs"]["retail_daily"]["tasks"]
    assert [t["task_key"] for t in tasks] == ["ingest_orders", "build_silver", "validate", "refresh_gold"]
    for t in tasks:
        if "notebook_task" in t:
            nb = (ROOT / "retail_pipeline" / "resources" / t["notebook_task"]["notebook_path"]).resolve()
            assert nb.exists(), nb
    pipe = yaml.safe_load((ROOT / "retail_pipeline" / "resources" / "retail_gold.pipeline.yml").read_text())
    lib = pipe["resources"]["pipelines"]["retail_gold"]["libraries"][0]["file"]["path"]
    assert (ROOT / "retail_pipeline" / "resources" / lib).resolve().exists()


SH = [p for p in FILES if p.suffix == ".sh"]


@pytest.mark.parametrize("path", SH, ids=ids(SH))
def test_shell_parses(path):
    import subprocess
    script = re.sub(r"<[^<>\n]+>", "PLACEHOLDER", path.read_text())  # fragments: fill in <placeholders>
    subprocess.run(["bash", "-n"], input=script, text=True, check=True)
