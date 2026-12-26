-- Chapter 16: Monitoring Jobs and Diagnosing Failures
-- Section: Spotting trends against a baseline > With system tables

SELECT j.name,
       count(*)                                              AS runs,
       count_if(r.result_state = 'FAILED')                   AS failed,
       round(count_if(r.result_state = 'FAILED') / count(*), 3) AS failure_rate
FROM system.lakeflow.job_run_timeline r
JOIN system.lakeflow.jobs j
  ON r.job_id = j.job_id AND r.workspace_id = j.workspace_id
WHERE r.result_state IS NOT NULL
  AND r.period_start_time >= current_date() - INTERVAL 30 DAYS
GROUP BY j.name
ORDER BY failure_rate DESC;
