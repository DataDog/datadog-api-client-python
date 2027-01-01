@endpoint(monitors) @endpoint(monitors-v1)
Feature: Monitors
  [Monitors](https://docs.datadoghq.com/monitors) allow you to watch a
  metric or check that you care about and notifies your team when a defined
  threshold has exceeded.  For more information, see [Creating
  Monitors](https://docs.datadoghq.com/monitors/create/types/).  **Note:**
  `curl` commands require [url encoding](https://curl.se/docs/url-
  syntax.html).

  Background:
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "Monitors" API

  @generated @skip @team:ddoghq/monitor-app
  Scenario: Check if a monitor can be deleted returns "Bad Request" response
    Given new "CheckCanDeleteMonitor" request
    And request contains "monitor_ids" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/monitor-app
  Scenario: Check if a monitor can be deleted returns "Deletion conflict error" response
    Given new "CheckCanDeleteMonitor" request
    And request contains "monitor_ids" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 409 Deletion conflict error

  @team:ddoghq/monitor-app
  Scenario: Check if a monitor can be deleted returns "OK" response
    Given there is a valid "monitor" in the system
    And new "CheckCanDeleteMonitor" request
    And request contains "monitor_ids" parameter with value [{{monitor.id}}]
    When the request is sent
    Then the response status is 200 OK
    And the response "data.ok[0]" has the same value as "monitor.id"

  @team:ddoghq/monitor-app
  Scenario: Create a Cost Monitor returns "OK" response
    Given new "CreateMonitor" request
    And body with value {"name": "Example Monitor", "type": "cost alert", "query": "formula(\"exclude_null(query1)\").last(\"7d\").anomaly(direction=\"above\", threshold=10) >= 5", "message": "some message Notify: @hipchat-channel", "tags": ["test:examplemonitor", "env:ci"], "priority": 3, "options": {"thresholds": {"critical": 5, "warning": 3}, "variables": [{"data_source": "cloud_cost", "query": "sum:aws.cost.net.amortized.shared.resources.allocated{aws_product IN (amplify ,athena, backup, bedrock ) } by {aws_product}.rollup(sum, 86400)", "name": "query1", "aggregator": "sum"}], "include_tags": true}}
    When the request is sent
    Then the response status is 200 OK

  @team:ddoghq/monitor-app
  Scenario: Create a Data Jobs duration monitor returns "OK" response
    Given new "CreateMonitor" request
    And body with value {"name": "{{ unique }}", "type": "data-jobs alert", "query": "formula(\"job_duration(run_query)\").detection(anomaly).by(name,workspace_name,entity_id) > 0", "message": "Data jobs duration alert triggered", "tags": ["test:{{ unique_lower_alnum }}", "env:ci"], "options": {"variables": [{"name": "run_query", "data_source": "data_quality_metrics", "schema_version": "0.0.1", "measure": "duration", "filter": "search for databricks_job", "run_filter": "env:prod", "group_by": ["name", "workspace_name", "entity_id"], "monitor_options": {"detection_type": "anomaly", "consecutive_runs": 2}}]}}
    When the request is sent
    Then the response status is 200 OK
    And the response "name" is equal to "{{ unique }}"
    And the response "type" is equal to "data-jobs alert"
    And the response "options.variables[0].run_filter" is equal to "env:prod"
    And the response "options.variables[0].monitor_options.detection_type" is equal to "anomaly"
    And the response "options.variables[0].monitor_options.consecutive_runs" is equal to 2

  @team:ddoghq/monitor-app
  Scenario: Create a Data Jobs monitor returns "OK" response
    Given new "CreateMonitor" request
    And body with value {"name": "{{ unique }}", "type": "data-jobs alert", "query": "formula(\"failed_runs(run_query)\").by(job_name,workspace_name).last(10d) > 0", "message": "Data jobs alert triggered", "tags": ["test:{{ unique_lower_alnum }}", "env:ci"], "options": {"thresholds": {"critical": 0}, "variables": [{"name": "run_query", "jobs_query": "job_name:*", "job_type": "databricks.job", "query_dialect": "metric"}]}}
    When the request is sent
    Then the response status is 200 OK
    And the response "name" is equal to "{{ unique }}"
    And the response "type" is equal to "data-jobs alert"

  @team:ddoghq/monitor-app
  Scenario: Create a Data Jobs monitor with the aastra query dialect returns "OK" response
    Given new "CreateMonitor" request
    And body with value {"name": "{{ unique }}", "type": "data-jobs alert", "query": "formula(\"failed_runs(run_query)\").by(name,workspace_name,entity_id).last(1d) > 0", "message": "Data jobs alert triggered", "tags": ["test:{{ unique_lower_alnum }}", "env:ci"], "options": {"thresholds": {"critical": 0}, "variables": [{"name": "run_query", "jobs_query": "search for databricks_job", "job_type": "databricks.job", "query_dialect": "aastra", "run_filter": "env:prod"}]}}
    When the request is sent
    Then the response status is 200 OK
    And the response "name" is equal to "{{ unique }}"
    And the response "type" is equal to "data-jobs alert"
    And the response "options.variables[0].query_dialect" is equal to "aastra"
    And the response "options.variables[0].run_filter" is equal to "env:prod"

  @team:ddoghq/monitor-app
  Scenario: Create a Data Quality monitor returns "OK" response
    Given new "CreateMonitor" request
    And body with value {"name": "{{ unique }}", "type": "data-quality alert", "query": "formula(\"query1\").last(\"5m\") > 100", "message": "Data quality alert triggered", "tags": ["test:{{ unique_lower_alnum }}", "env:ci"], "priority": 3, "options": {"thresholds": {"critical": 100}, "variables": [{"name": "query1", "data_source": "data_quality_metrics", "measure": "row_count", "filter": "search for column where `database:production AND table:users`", "group_by": ["entity_id"]}]}}
    When the request is sent
    Then the response status is 200 OK
    And the response "name" is equal to "{{ unique }}"
    And the response "type" is equal to "data-quality alert"

  @team:ddoghq/monitor-app
  Scenario: Create a Data Quality monitor with a model configuration returns "OK" response
    Given new "CreateMonitor" request
    And body with value {"name": "{{ unique }}", "type": "data-quality alert", "query": "formula(\"query1\").last(\"5m\") > 100", "message": "Data quality alert triggered", "tags": ["test:{{ unique_lower_alnum }}", "env:ci"], "priority": 3, "options": {"thresholds": {"critical": 100}, "variables": [{"name": "query1", "data_source": "data_quality_metrics", "measure": "row_count", "filter": "search for column where `database:production AND table:users`", "group_by": ["entity_id"], "monitor_options": {"model_configuration": {"auto_resolve_days": 7, "enable_flatline_detection": true, "function": "DIFF", "min_lower_bound_size": 10.0, "min_upper_bound_size": 10.0, "model_bounds_override": "UPPER_ONLY"}}}]}}
    When the request is sent
    Then the response status is 200 OK
    And the response "name" is equal to "{{ unique }}"
    And the response "type" is equal to "data-quality alert"
    And the response "options.variables[0].monitor_options.model_configuration.auto_resolve_days" is equal to 7
    And the response "options.variables[0].monitor_options.model_configuration.function" is equal to "DIFF"
    And the response "options.variables[0].monitor_options.model_configuration.model_bounds_override" is equal to "UPPER_ONLY"

  @team:ddoghq/monitor-app
  Scenario: Create a Data Quality monitor with a source to target configuration returns "OK" response
    Given new "CreateMonitor" request
    And body with value {"name": "{{ unique }}", "type": "data-quality alert", "query": "formula(\"query1\").last(\"5m\") > 100", "message": "Data quality alert triggered", "tags": ["test:{{ unique_lower_alnum }}", "env:ci"], "priority": 3, "options": {"thresholds": {"critical": 100}, "variables": [{"name": "query1", "data_source": "data_quality_metrics", "measure": "row_count", "filter": "search for column where `database:production AND table:users`", "group_by": ["entity_id"], "monitor_options": {"source_to_target_config": {"source": {"entity_id": "source-entity-id", "entity_type": "table"}, "target": {"entity_id": "target-entity-id", "entity_type": "table"}, "diff_type": "absolute", "entity_type": "table"}}}]}}
    When the request is sent
    Then the response status is 200 OK
    And the response "name" is equal to "{{ unique }}"
    And the response "type" is equal to "data-quality alert"
    And the response "options.variables[0].monitor_options.source_to_target_config.diff_type" is equal to "absolute"
    And the response "options.variables[0].monitor_options.source_to_target_config.source.entity_id" is equal to "source-entity-id"
    And the response "options.variables[0].monitor_options.source_to_target_config.target.entity_id" is equal to "target-entity-id"

  @team:ddoghq/monitor-app
  Scenario: Create a Data Quality monitor with sensitivity returns "OK" response
    Given new "CreateMonitor" request
    And body with value {"name": "{{ unique }}", "type": "data-quality alert", "query": "formula(\"query1\").last(\"5m\") > 100", "message": "Data quality alert triggered", "tags": ["test:{{ unique_lower_alnum }}", "env:ci"], "priority": 3, "options": {"thresholds": {"critical": 100}, "variables": [{"name": "query1", "data_source": "data_quality_metrics", "measure": "row_count", "filter": "search for column where `database:production AND table:users`", "group_by": ["entity_id"], "monitor_options": {"sensitivity": 2.5}}]}}
    When the request is sent
    Then the response status is 200 OK
    And the response "name" is equal to "{{ unique }}"
    And the response "type" is equal to "data-quality alert"
    And the response "options.variables[0].monitor_options.sensitivity" is equal to 2.5

  @team:ddoghq/monitor-app
  Scenario: Create a RUM formula and functions monitor returns "OK" response
    Given new "CreateMonitor" request
    And body with value {"name": "{{ unique }}","type": "rum alert","query": "formula(\"query2 / query1 * 100\").last(\"15m\") >= 0.8","message": "some message Notify: @hipchat-channel", "tags": ["test:{{ unique_lower_alnum }}", "env:ci"],"priority": 3,"options":{"thresholds":{"critical":0.8},"variables":[{"data_source": "rum","name": "query2","search": {"query": ""},"indexes": ["*"],"compute": {"aggregation": "count"},"group_by": []}, {"data_source": "rum","name": "query1","search": {"query": "status:error"},"indexes": ["*"],"compute": {"aggregation": "count"},"group_by": []}]}}
    When the request is sent
    Then the response status is 200 OK
    And the response "name" is equal to "{{ unique }}"
    And the response "type" is equal to "rum alert"
    And the response "draft_status" is equal to "published"

  @team:ddoghq/monitor-app
  Scenario: Create a ci-pipelines formula and functions monitor returns "OK" response
    Given new "CreateMonitor" request
    And body with value {"name": "{{ unique }}","type": "ci-pipelines alert","query": "formula(\"query1 / query2 * 100\").last(\"15m\") >= 0.8","message": "some message Notify: @hipchat-channel","tags": ["test:{{ unique_lower_alnum }}", "env:ci"],"priority": 3,"options": {"thresholds": {"critical": 0.8},"variables": [{"data_source": "ci_pipelines","name": "query1","search": {"query": "@ci.status:error"},"indexes": ["*"],"compute": {"aggregation": "count"},"group_by": []},{"data_source": "ci_pipelines","name": "query2","search": {"query": ""},"indexes": ["*"],"compute": {"aggregation": "count"},"group_by": []}]}}
    When the request is sent
    Then the response status is 200 OK
    And the response "name" is equal to "{{ unique }}"
    And the response "type" is equal to "ci-pipelines alert"
    And the response "query" is equal to "formula(\"query1 / query2 * 100\").last(\"15m\") >= 0.8"

  @team:ddoghq/monitor-app
  Scenario: Create a ci-pipelines monitor returns "OK" response
    Given new "CreateMonitor" request
    And body with value {"name": "{{ unique }}","type": "ci-pipelines alert","query": "ci-pipelines(\"ci_level:pipeline @git.branch:staging* @ci.status:error\").rollup(\"count\").by(\"@git.branch,@ci.pipeline.name\").last(\"5m\") >= 1","message": "some message Notify: @hipchat-channel",	"tags": ["test:{{ unique_lower_alnum }}", "env:ci"],"priority": 3,"options":{"thresholds":{"critical":1}}}
    When the request is sent
    Then the response status is 200 OK
    And the response "name" is equal to "{{ unique }}"
    And the response "type" is equal to "ci-pipelines alert"
    And the response "query" is equal to "ci-pipelines(\"ci_level:pipeline @git.branch:staging* @ci.status:error\").rollup(\"count\").by(\"@git.branch,@ci.pipeline.name\").last(\"5m\") >= 1"

  @team:ddoghq/monitor-app
  Scenario: Create a ci-tests formula and functions monitor returns "OK" response
    Given new "CreateMonitor" request
    And body with value {"name": "{{ unique }}","type": "ci-tests alert","query": "formula(\"query1 / query2 * 100\").last(\"15m\") >= 0.8","message": "some message Notify: @hipchat-channel","tags": ["test:{{ unique_lower_alnum }}", "env:ci"],"priority": 3,"options": {"thresholds": {"critical": 0.8},"variables": [{"data_source": "ci_tests","name": "query1","search": {"query": "@test.status:fail"},"indexes": ["*"],"compute": {"aggregation": "count"},"group_by": []},{"data_source": "ci_tests","name": "query2","search": {"query": ""},"indexes": ["*"],"compute": {"aggregation": "count"},"group_by": []}]}}
    When the request is sent
    Then the response status is 200 OK
    And the response "name" is equal to "{{ unique }}"
    And the response "type" is equal to "ci-tests alert"
    And the response "query" is equal to "formula(\"query1 / query2 * 100\").last(\"15m\") >= 0.8"

  @team:ddoghq/monitor-app
  Scenario: Create a ci-tests monitor returns "OK" response
    Given new "CreateMonitor" request
    And body with value {"name": "{{ unique }}","type": "ci-tests alert","query": "ci-tests(\"type:test @git.branch:staging* @test.status:fail\").rollup(\"count\").by(\"@test.name\").last(\"5m\") >= 1","message": "some message Notify: @hipchat-channel", "tags": ["test:{{ unique_lower_alnum }}", "env:ci"],"priority": 3,"options":{"thresholds":{"critical":1}}}
    When the request is sent
    Then the response status is 200 OK
    And the response "name" is equal to "{{ unique }}"
    And the response "type" is equal to "ci-tests alert"
    And the response "query" is equal to "ci-tests(\"type:test @git.branch:staging* @test.status:fail\").rollup(\"count\").by(\"@test.name\").last(\"5m\") >= 1"

  @team:ddoghq/monitor-app
  Scenario: Create a metric monitor returns "OK" response
    Given new "CreateMonitor" request
    And body with value {"name": "{{ unique }}", "type": "metric alert", "query": "avg(current_1mo):avg:system.load.5{*} > 0.5", "message": "some message Notify: @hipchat-channel", "options":{"thresholds":{"critical":0.5}, "scheduling_options":{"evaluation_window":{"day_starts":"04:00", "month_starts":1}}}}
    When the request is sent
    Then the response status is 200 OK
    And the response "name" is equal to "{{ unique }}"
    And the response "query" is equal to "avg(current_1mo):avg:system.load.5{*} > 0.5"

  @team:ddoghq/monitor-app
  Scenario: Create a metric monitor with a custom schedule returns "OK" response
    Given new "CreateMonitor" request
    And body with value {"message":"some message Notify: @hipchat-channel","name":"{{ unique }}","query":"avg(current_1mo):avg:system.load.5{*} > 0.5","tags":[],"options":{"thresholds":{"critical":0.5},"notify_audit":false,"include_tags":false,"on_missing_data":"default","scheduling_options":{"evaluation_window":{"day_starts":"04:00", "month_starts":1},"custom_schedule":{"recurrences":[{"rrule":"FREQ=DAILY;INTERVAL=1","timezone":"America/Los_Angeles","start":"2024-10-26T09:13:00"}]}}},"type":"query alert", "draft_status": "published"}
    When the request is sent
    Then the response status is 200 OK
    And the response "name" is equal to "{{ unique }}"
    And the response "draft_status" is equal to "published"
    And the response "options.scheduling_options.custom_schedule.recurrences[0].rrule" is equal to "FREQ=DAILY;INTERVAL=1"
    And the response "options.scheduling_options.custom_schedule.recurrences[0].start" is equal to "2024-10-26T09:13:00"
    And the response "options.scheduling_options.custom_schedule.recurrences[0].timezone" is equal to "America/Los_Angeles"

  @team:ddoghq/monitor-app
  Scenario: Create a monitor returns "Bad Request" response
    Given new "CreateMonitor" request
    And body with value {"type": "log alert", "query": "query"}
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/monitor-app
  Scenario: Create a monitor returns "OK" response
    Given there is a valid "role" in the system
    And new "CreateMonitor" request
    And body with value {"name": "{{ unique }}", "type": "log alert", "query": "logs(\"service:foo AND type:error\").index(\"main\").rollup(\"count\").by(\"source\").last(\"5m\") > 2", "message": "some message Notify: @hipchat-channel", "tags": ["test:{{ unique_lower_alnum }}", "env:ci"], "priority": 3, "restricted_roles": ["{{ role.data.id }}"]}
    When the request is sent
    Then the response status is 200 OK
    And the response "name" is equal to "{{ unique }}"
    And the response "type" is equal to "log alert"
    And the response "query" is equal to "logs(\"service:foo AND type:error\").index(\"main\").rollup(\"count\").by(\"source\").last(\"5m\") > 2"

  @team:ddoghq/monitor-app
  Scenario: Create a monitor with a metrics formula variable returns "OK" response
    Given new "CreateMonitor" request
    And body with value {"name": "{{ unique }}", "type": "query alert", "query": "formula(\"query1 / query2\").rollup(\"avg\").last(\"5m\") > threshold", "message": "some message Notify: @hipchat-channel", "tags": ["test:{{ unique_lower_alnum }}", "env:ci"], "options": {"thresholds": {"critical_query": "formula(\"query1 / query2\").rollup(\"p99\").last(\"1w\").multiplier(1.5)"}, "variables": [{"name": "query1", "data_source": "metrics", "query": "sum:trace.http.request.errors{*}.as_count()"}, {"name": "query2", "data_source": "metrics", "query": "sum:trace.http.request.hits{*}.as_count()"}]}}
    When the request is sent
    Then the response status is 200 OK
    And the response "options.variables[0].data_source" is equal to "metrics"
    And the response "options.variables[0].name" is equal to "query1"
    And the response "options.variables[1].data_source" is equal to "metrics"
    And the response "options.variables[1].name" is equal to "query2"

  @team:ddoghq/monitor-app
  Scenario: Create a monitor with aggregate augmented query variables returns "OK" response
    Given new "CreateMonitor" request
    And body with value {"name":"{{ unique }}","type":"query alert","query":"formula(\"query1\").rollup(\"sum\").last(\"5m\") > 124","message":"test message","options":{"thresholds":{"critical":124},"variables":[{"data_source":"aggregate_augmented_query","name":"query1","group_by":[{"facet":"org_id"},{"facet":"name"}],"compute":[{"name":"compute_result","aggregation":"max"}],"augment_query":{"name":"filter_query","data_source":"reference_table","table_name":"test_table","columns":[{"name":"org_id"},{"name":"name"}]},"base_query":{"data_source":"metrics","name":"query1","query":"avg:dd{*} by {org_id}.as_count()"},"join_condition":{"augment_attribute":"org_id","base_attribute":"org_id","join_type":"inner"}}]}}
    When the request is sent
    Then the response status is 200 OK
    And the response "name" is equal to "{{ unique }}"
    And the response "options.variables[0].data_source" is equal to "aggregate_augmented_query"
    And the response "options.variables[0].join_condition.join_type" is equal to "inner"

  @team:ddoghq/monitor-app
  Scenario: Create a monitor with aggregate filtered query variables returns "OK" response
    Given new "CreateMonitor" request
    And body with value {"name":"{{ unique }}","type":"query alert","query":"formula(\"query1\").rollup(\"sum\").last(\"5m\") > 100","message":"test message","options":{"thresholds":{"critical":100},"variables":[{"data_source":"aggregate_filtered_query","name":"query1","base_query":{"data_source":"metrics","name":"query1","query":"max:container.cpu.usage{*} by {kube_cluster_name}.rollup(max)"},"filter_query":{"name":"filter_query","data_source":"reference_table","table_name":"test_table","columns":[{"name":"cluster_name"}]},"filters":[{"base_attribute":"kube_cluster_name","filter_attribute":"cluster_name"}]}]}}
    When the request is sent
    Then the response status is 200 OK
    And the response "name" is equal to "{{ unique }}"
    And the response "options.variables[0].data_source" is equal to "aggregate_filtered_query"
    And the response "options.variables[0].filters[0].base_attribute" is equal to "kube_cluster_name"

  @team:ddoghq/monitor-app
  Scenario: Create a monitor with assets returns "OK" response
    Given new "CreateMonitor" request
    And body with value {"assets": [{"category": "runbook", "name": "Monitor Runbook", "resource_key": "12345", "resource_type": "notebook", "url": "/notebooks/12345"}], "name": "{{ unique }}", "type": "metric alert", "query": "avg(current_1mo):avg:system.load.5{*} > 0.5", "message": "some message Notify: @hipchat-channel", "options":{"thresholds":{"critical":0.5}, "scheduling_options":{"evaluation_window":{"day_starts":"04:00", "month_starts":1}}}}
    When the request is sent
    Then the response status is 200 OK
    And the response "assets[0].category" is equal to "runbook"
    And the response "assets[0].name" is equal to "Monitor Runbook"
    And the response "assets[0].resource_key" is equal to "12345"
    And the response "assets[0].resource_type" is equal to "notebook"
    And the response "assets[0].url" is equal to "/notebooks/12345"

  @team:ddoghq/monitor-app
  Scenario: Create an APM metric monitor returns "OK" response
    Given new "CreateMonitor" request
    And body with value {"name": "{{ unique }}", "type": "apm-metric alert", "query": "formula(\"query1\").rollup(\"avg\").last(\"5m\") > 0.5", "message": "APM metric alert triggered", "tags": ["test:{{ unique_lower_alnum }}", "env:ci"], "options": {"thresholds": {"critical": 0.5}, "variables": [{"name": "query1", "data_source": "apm_metrics", "stat": "latency_p95", "service": "web-store", "span_kind": "server", "operation_mode": "union", "group_by": ["operation_name"], "query_filter": "env:prod"}]}}
    When the request is sent
    Then the response status is 200 OK
    And the response "name" is equal to "{{ unique }}"
    And the response "type" is equal to "apm-metric alert"
    And the response "options.variables[0].stat" is equal to "latency_p95"
    And the response "options.variables[0].data_source" is equal to "apm_metrics"
    And the response "options.variables[0].operation_mode" is equal to "union"

  @team:ddoghq/monitor-app
  Scenario: Create an Error Tracking monitor returns "OK" response
    Given new "CreateMonitor" request
    And body from file "monitor_error_tracking_alert_payload.json"
    When the request is sent
    Then the response status is 200 OK
    And the response "name" is equal to "{{ unique }}"
    And the response "type" is equal to "error-tracking alert"
    And the response "query" is equal to "error-tracking-rum(\"service:foo AND @error.source:source\").rollup(\"count\").by(\"@issue.id\").last(\"1h\") >= 1"
    And the response "draft_status" is equal to "draft"

  @team:ddoghq/monitor-app
  Scenario: Create an LLM Observability monitor returns "OK" response
    Given new "CreateMonitor" request
    And body with value {"name": "{{ unique }}", "type": "llm-observability alert", "query": "llm-observability(\"*\").rollup(\"count\").last(\"2h\") > 0", "message": "LLM observability alert triggered", "tags": ["test:{{ unique_lower_alnum }}", "env:ci"], "options": {"thresholds": {"critical": 0}, "include_tags": true, "notify_audit": false}}
    When the request is sent
    Then the response status is 200 OK
    And the response "name" is equal to "{{ unique }}"
    And the response "type" is equal to "llm-observability alert"

  @generated @skip @team:ddoghq/monitor-app
  Scenario: Delete a monitor returns "Bad Request" response
    Given new "DeleteMonitor" request
    And request contains "monitor_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/monitor-app
  Scenario: Delete a monitor returns "Item not found error" response
    Given new "DeleteMonitor" request
    And request contains "monitor_id" parameter with value 0
    When the request is sent
    Then the response status is 404 Item not found error

  @team:ddoghq/monitor-app
  Scenario: Delete a monitor returns "OK" response
    Given there is a valid "monitor" in the system
    And new "DeleteMonitor" request
    And request contains "monitor_id" parameter from "monitor.id"
    When the request is sent
    Then the response status is 200 OK
    And the response "deleted_monitor_id" has the same value as "monitor.id"

  @generated @skip @team:ddoghq/monitor-app
  Scenario: Edit a monitor returns "Bad Request" response
    Given new "UpdateMonitor" request
    And request contains "monitor_id" parameter from "REPLACE.ME"
    And body with value {"assets": [{"category": "runbook", "name": "Monitor Runbook", "resource_key": "12345", "resource_type": "notebook", "url": "/notebooks/12345"}], "draft_status": "published", "options": {"evaluation_delay": null, "include_tags": true, "min_failure_duration": 0, "min_location_failed": 1, "new_group_delay": null, "new_host_delay": 300, "no_data_timeframe": null, "notification_preset_name": "show_all", "notify_audit": false, "notify_by": [], "on_missing_data": "default", "renotify_interval": null, "renotify_occurrences": null, "renotify_statuses": ["alert"], "scheduling_options": {"custom_schedule": {"recurrences": [{"rrule": "FREQ=WEEKLY;BYDAY=MO,TU,WE,TH,FR", "start": "2023-08-31T16:30:00", "timezone": "Europe/Paris"}]}, "evaluation_window": {"day_starts": "04:00", "hour_starts": 0, "month_starts": 1, "timezone": "Europe/Paris"}}, "synthetics_check_id": null, "threshold_windows": {"recovery_window": null, "trigger_window": null}, "thresholds": {"critical_query": "formula(\"2 * query1\").rollup(\"avg\").last(\"6mo\")", "critical_recovery": null, "critical_recovery_query": "formula(\"1.5 * query1\").rollup(\"avg\").last(\"3mo\")", "ok": null, "unknown": null, "warning": null, "warning_recovery": null}, "timeout_h": null, "variables": [{"compute": {"aggregation": "avg", "interval": 60000, "metric": "@duration", "name": "compute_result", "source": "filter_query"}, "data_source": "rum", "group_by": [{"facet": "status", "limit": 10, "sort": {"aggregation": "avg", "order": "asc"}, "source": "filter_query"}], "indexes": ["days-3", "days-7"], "name": "query_errors", "search": {"query": "service:query"}}]}, "priority": null, "restricted_roles": [], "tags": [], "type": "query alert"}
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/monitor-app
  Scenario: Edit a monitor returns "Monitor Not Found error" response
    Given new "UpdateMonitor" request
    And request contains "monitor_id" parameter with value 0
    And body with value {"name": "updated", "options": {"evaluation_delay": null, "new_group_delay": 600, "new_host_delay":null, "renotify_interval":null, "thresholds": {"critical":2, "warning": null}, "timeout_h": null}}
    When the request is sent
    Then the response status is 404 Monitor Not Found error

  @team:ddoghq/monitor-app
  Scenario: Edit a monitor returns "OK" response
    Given there is a valid "monitor" in the system
    And new "UpdateMonitor" request
    And request contains "monitor_id" parameter from "monitor.id"
    And body with value {"name": "{{ monitor.name }}-updated", "priority": null, "options": {"evaluation_delay": null, "new_group_delay": 600, "new_host_delay":null, "renotify_interval":null, "thresholds": {"critical":2, "warning": null}, "timeout_h": null}}
    When the request is sent
    Then the response status is 200 OK
    And the response "name" is equal to "{{ monitor.name }}-updated"
    And the response "priority" is equal to null

  @generated @skip @team:ddoghq/monitor-app
  Scenario: Get a monitor's details returns "Bad Request" response
    Given new "GetMonitor" request
    And request contains "monitor_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/monitor-app
  Scenario: Get a monitor's details returns "Monitor Not Found error" response
    Given new "GetMonitor" request
    And request contains "monitor_id" parameter with value 12345
    When the request is sent
    Then the response status is 404 Monitor Not Found error

  @team:ddoghq/monitor-app
  Scenario: Get a monitor's details returns "OK" response
    Given there is a valid "monitor" in the system
    And new "GetMonitor" request
    And request contains "monitor_id" parameter from "monitor.id"
    And request contains "with_downtimes" parameter with value true
    When the request is sent
    Then the response status is 200 OK
    And the response "id" has the same value as "monitor.id"

  @replay-only @team:ddoghq/monitor-app
  Scenario: Get a monitor's details with downtime returns "OK" response
    Given there is a valid "monitor" in the system
    And there is a valid "downtime" for a "monitor" in the system
    And new "GetMonitor" request
    And request contains "monitor_id" parameter from "monitor.id"
    And request contains "with_downtimes" parameter with value true
    When the request is sent
    Then the response status is 200 OK
    And the response "id" has the same value as "monitor.id"
    And the response "matching_downtimes" has length 1
    And the response "matching_downtimes[0].id" has the same value as "downtime_monitor.id"

  @team:ddoghq/monitor-app
  Scenario: Get a synthetics monitor's details
    Given there is a valid "synthetics_api_test" in the system
    And new "GetMonitor" request
    And request contains "monitor_id" parameter from "synthetics_api_test.monitor_id"
    When the request is sent
    Then the response status is 200 OK
    And the response "options.synthetics_check_id" has the same value as "synthetics_api_test.public_id"

  @team:ddoghq/monitor-app
  Scenario: Get all monitors returns "Bad Request" response
    Given new "ListMonitors" request
    And request contains "group_states" parameter with value "notagroupstate"
    When the request is sent
    Then the response status is 400 Bad Request

  @integration-only @team:ddoghq/monitor-app
  Scenario: Get all monitors returns "OK" response
    Given new "ListMonitors" request
    When the request is sent
    Then the response status is 200 OK

  @replay-only @skip-validation @team:ddoghq/monitor-app @with-pagination
  Scenario: Get all monitors returns "OK" response with pagination
    Given new "ListMonitors" request
    And request contains "page_size" parameter with value 2
    When the request with pagination is sent
    Then the response status is 200 OK
    And the response has 3 items

  @skip @team:ddoghq/monitor-app
  Scenario: Get all monitors with tags
    Given there is a valid "monitor" in the system
    And new "ListMonitors" request
    And request contains "tags" parameter with value "test:{{ unique_lower_alnum }}"
    And request contains "page_size" parameter with value 1
    When the request is sent
    Then the response status is 200 OK
    And the response "[0].id" has the same value as "monitor.id"

  @team:ddoghq/monitor-app
  Scenario: Monitors group search returns "Bad Request" response
    Given new "SearchMonitorGroups" request
    And request contains "query" parameter with value "status:notastatus"
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/monitor-app
  Scenario: Monitors group search returns "OK" response
    Given new "SearchMonitorGroups" request
    When the request is sent
    Then the response status is 200 OK
    And the response "metadata.page" is equal to 0

  @team:ddoghq/monitor-app
  Scenario: Monitors search returns "Bad Request" response
    Given new "SearchMonitors" request
    And request contains "query" parameter with value "status:notastatus"
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/monitor-app
  Scenario: Monitors search returns "OK" response
    Given new "SearchMonitors" request
    When the request is sent
    Then the response status is 200 OK
    And the response "metadata.page" is equal to 0

  @team:ddoghq/monitor-app
  Scenario: Validate a monitor returns "Invalid JSON" response
    Given new "ValidateMonitor" request
    And body with value {"type": "log alert", "query": "query"}
    When the request is sent
    Then the response status is 400 Invalid JSON

  @team:ddoghq/monitor-app
  Scenario: Validate a monitor returns "OK" response
    Given new "ValidateMonitor" request
    And body from file "monitor_payload.json"
    When the request is sent
    Then the response status is 200 OK

  @team:ddoghq/monitor-app
  Scenario: Validate a multi-alert monitor returns "OK" response
    Given new "ValidateMonitor" request
    And body from file "multi_alert_monitor_payload.json"
    When the request is sent
    Then the response status is 200 OK

  @team:ddoghq/monitor-app
  Scenario: Validate an existing monitor returns "Invalid JSON" response
    Given there is a valid "monitor" in the system
    And new "ValidateExistingMonitor" request
    And request contains "monitor_id" parameter from "monitor.id"
    And body with value {"type": "log alert", "query": "query"}
    When the request is sent
    Then the response status is 400 Invalid JSON

  @skip @team:ddoghq/monitor-app
  Scenario: Validate an existing monitor returns "Item not found error" response
    Given new "ValidateExistingMonitor" request
    And request contains "monitor_id" parameter with value 0
    When the request is sent
    Then the response status is 404 Item not found error

  @team:ddoghq/monitor-app
  Scenario: Validate an existing monitor returns "OK" response
    Given there is a valid "monitor" in the system
    And new "ValidateExistingMonitor" request
    And request contains "monitor_id" parameter from "monitor.id"
    And body from file "monitor_payload.json"
    When the request is sent
    Then the response status is 200 OK
