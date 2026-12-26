import os
import sys
import pathlib

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "retail_pipeline" / "setup"))


@pytest.fixture(scope="session")
def spark(tmp_path_factory):
    from pyspark.sql import SparkSession

    warehouse = tmp_path_factory.mktemp("warehouse")
    session = (SparkSession.builder
               .master("local[2]")
               .appName("retail-tests")
               .config("spark.sql.warehouse.dir", str(warehouse))
               .config("spark.sql.shuffle.partitions", "4")
               .config("spark.sql.session.timeZone", "UTC")
               .config("spark.ui.enabled", "false")
               .getOrCreate())
    yield session
    session.stop()


class FakeDbutils:
    """Just enough of dbutils for the project notebooks: widgets and task values."""

    def __init__(self, widgets):
        outer = self
        self.task_values = {}

        class Widgets:
            def text(self, name, default):
                widgets.setdefault(name, default)

            def get(self, name):
                return widgets[name]

        class TaskValues:
            def set(self, key, value):
                outer.task_values[key] = value

        class Jobs:
            taskValues = TaskValues()

        self.widgets = Widgets()
        self.jobs = Jobs()


def run_notebook(path, spark, widgets):
    """Execute a Databricks notebook source file with a local SparkSession and a fake dbutils."""
    dbutils = FakeDbutils(dict(widgets))
    source = pathlib.Path(path).read_text()
    exec(compile(source, str(path), "exec"), {"spark": spark, "dbutils": dbutils, "display": print})
    return dbutils
