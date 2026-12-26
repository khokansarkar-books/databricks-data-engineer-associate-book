-- Chapter 16: Monitoring Jobs and Diagnosing Failures
-- Section: Spotting trends against a baseline > With system tables

WITH runs AS (
  SELECT t.task_key,
         t.job_run_id,
         timestampdiff(SECOND, min(t.period_start_time), max(t.period_end_time)) AS seconds,
         max(t.period_end_time) AS finished
  FROM system.lakeflow.job_task_run_timeline t
  JOIN system.lakeflow.jobs j
    ON t.job_id = j.job_id AND t.workspace_id = j.workspace_id
  WHERE j.name = 'retail_daily'
    AND t.period_start_time >= current_date() - INTERVAL 30 DAYS
  GROUP BY t.task_key, t.job_run_id
)
SELECT task_key,
       percentile(seconds, 0.5)                         AS median_seconds,
       max_by(seconds, finished)                        AS latest_seconds,
       round(max_by(seconds, finished) / percentile(seconds, 0.5), 2) AS latest_vs_median
FROM runs
GROUP BY task_key
ORDER BY latest_vs_median DESC;
