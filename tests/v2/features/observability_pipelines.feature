@endpoint(observability-pipelines) @endpoint(observability-pipelines-v2)
Feature: Observability Pipelines
  Observability Pipelines allows you to collect and process logs within your
  own infrastructure, and then route them to downstream integrations.

  Background:
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "ObservabilityPipelines" API

  @team:ddoghq/observability-pipelines
  Scenario: Create a new pipeline returns "Bad Request" response
    Given new "CreatePipeline" request
    And body with value {"data": {"attributes": {"config": {"destinations": [{"id": "datadog-logs-destination", "inputs": ["my-processor-group"], "type": "datadog_logs"}], "processor_groups": [{"enabled": true, "id": "unknown-processor", "include": "service:my-service", "inputs": ["datadog-agent-source"], "processors": [{"enabled": true, "id": "filter-processor", "include": "status:error", "type": "filter"}]}], "sources": [{"id": "datadog-agent-source", "type": "datadog_agent"}]}, "name": "Main Observability Pipeline"}, "type": "pipelines"}}
    When the request is sent
    Then the response status is 400 Bad Request
    And the response "errors[0].title" is equal to "component datadog-logs-destination references unknown input: my-processor-group"
    And the response "errors[0].meta.message" is equal to "component datadog-logs-destination references unknown input: my-processor-group"

  @generated @skip @team:ddoghq/observability-pipelines
  Scenario: Create a new pipeline returns "Conflict" response
    Given new "CreatePipeline" request
    And body with value {"data": {"attributes": {"config": {"anomaly_detection": {"enabled": true}, "destinations": [{"id": "datadog-logs-destination", "inputs": ["my-processor-group"], "type": "datadog_logs"}], "end_to_end_acknowledgements": false, "pipeline_type": "logs", "processor_groups": [{"enabled": true, "id": "my-processor-group", "include": "service:my-service", "inputs": ["datadog-agent-source"], "processors": [{"enabled": true, "id": "filter-processor", "include": "status:error", "type": "filter"}, {"enabled": true, "field": "message", "id": "json-processor", "include": "*", "type": "parse_json"}]}], "processors": [], "sources": [{"id": "datadog-agent-source", "type": "datadog_agent"}], "ui_metadata": "eyJzaGFyZWRQcm9jZXNzb3JHcm91cElkIjoiZ3JvdXAtMSIsInByZXByb2Nlc3Nvckdyb3VwSWRzIjpbXX0="}, "name": "Main Observability Pipeline"}, "type": "pipelines"}}
    When the request is sent
    Then the response status is 409 Conflict

  @team:ddoghq/observability-pipelines
  Scenario: Create a new pipeline returns "OK" response
    Given new "CreatePipeline" request
    And body with value {"data": {"attributes": {"config": {"destinations": [{"id": "datadog-logs-destination", "inputs": ["my-processor-group"], "type": "datadog_logs"}], "processor_groups": [{"enabled": true, "id": "my-processor-group", "include": "service:my-service", "inputs": ["datadog-agent-source"], "processors": [{"enabled": true, "id": "filter-processor", "include": "status:error", "type": "filter"}]}], "sources": [{"id": "datadog-agent-source", "type": "datadog_agent"}]}, "name": "Main Observability Pipeline"}, "type": "pipelines"}}
    When the request is sent
    Then the response status is 201 OK
    And the response "data" has field "id"
    And the response "data.type" is equal to "pipelines"
    And the response "data.attributes.name" is equal to "Main Observability Pipeline"
    And the response "data.attributes.config.sources" has length 1
    And the response "data.attributes.config.processor_groups" has length 1
    And the response "data.attributes.config.destinations" has length 1

  @team:ddoghq/observability-pipelines
  Scenario: Create a pipeline preserves encoded empty UI metadata
    Given new "CreatePipeline" request
    And body with value {"data":{"type":"pipelines","attributes":{"name":"UI metadata {{ unique }}","config":{"sources":[{"id":"source-1","type":"datadog_agent"}],"processor_groups":[{"id":"group-1","inputs":["source-1"],"enabled":true,"include":"*","processors":[{"id":"filter-1","type":"filter","include":"*","enabled":true}]}],"destinations":[{"id":"destination-1","type":"datadog_logs","inputs":["group-1"]}],"ui_metadata":"e30="}}}}
    When the request is sent
    Then the response status is 201 OK
    And the response "data.attributes.config.ui_metadata" is equal to "e30="

  @team:ddoghq/observability-pipelines
  Scenario: Create a pipeline preserves opaque UI metadata
    Given new "CreatePipeline" request
    And body with value {"data":{"type":"pipelines","attributes":{"name":"UI metadata {{ unique }}","config":{"sources":[{"id":"source-1","type":"datadog_agent"}],"processor_groups":[{"id":"group-1","inputs":["source-1"],"enabled":true,"include":"*","processors":[{"id":"filter-1","type":"filter","include":"*","enabled":true}]}],"destinations":[{"id":"destination-1","type":"datadog_logs","inputs":["group-1"]}],"ui_metadata":"eyJzaGFyZWRQcm9jZXNzb3JHcm91cElkIjoiZ3JvdXAtMSIsInByZXByb2Nlc3Nvckdyb3VwSWRzIjpbXX0="}}}}
    When the request is sent
    Then the response status is 201 OK
    And the response "data.attributes.config.ui_metadata" is equal to "eyJzaGFyZWRQcm9jZXNzb3JHcm91cElkIjoiZ3JvdXAtMSIsInByZXByb2Nlc3Nvckdyb3VwSWRzIjpbXX0="

  @team:ddoghq/observability-pipelines
  Scenario: Create a pipeline with dedupe processor with cache returns "OK" response
    Given new "CreatePipeline" request
    And body with value {"data": {"attributes": {"config": {"destinations": [{"id": "datadog-logs-destination", "inputs": ["my-processor-group"], "type": "datadog_logs"}], "processor_groups": [{"enabled": true, "id": "my-processor-group", "include": "service:my-service", "inputs": ["datadog-agent-source"], "processors": [{"enabled": true, "id": "dedupe-processor", "include": "service:my-service", "type": "dedupe", "fields": ["message"], "mode": "match", "cache": {"num_events": 5000}}]}], "sources": [{"id": "datadog-agent-source", "type": "datadog_agent"}]}, "name": "Pipeline with Dedupe Cache"}, "type": "pipelines"}}
    When the request is sent
    Then the response status is 201 OK
    And the response "data.attributes.config.processor_groups[0].processors[0].type" is equal to "dedupe"
    And the response "data.attributes.config.processor_groups[0].processors[0].cache.num_events" is equal to 5000

  @team:ddoghq/observability-pipelines
  Scenario: Create a pipeline with dedupe processor without cache returns "OK" response
    Given new "CreatePipeline" request
    And body with value {"data": {"attributes": {"config": {"destinations": [{"id": "datadog-logs-destination", "inputs": ["my-processor-group"], "type": "datadog_logs"}], "processor_groups": [{"enabled": true, "id": "my-processor-group", "include": "service:my-service", "inputs": ["datadog-agent-source"], "processors": [{"enabled": true, "id": "dedupe-processor", "include": "service:my-service", "type": "dedupe", "fields": ["message"], "mode": "match"}]}], "sources": [{"id": "datadog-agent-source", "type": "datadog_agent"}]}, "name": "Pipeline with Dedupe No Cache"}, "type": "pipelines"}}
    When the request is sent
    Then the response status is 201 OK
    And the response "data.attributes.config.processor_groups[0].processors[0].type" is equal to "dedupe"
    And the response "data.attributes.config.processor_groups[0].processors[0].fields[0]" is equal to "message"

  @generated @skip @team:ddoghq/observability-pipelines
  Scenario: Delete a pipeline returns "Conflict" response
    Given new "DeletePipeline" request
    And request contains "pipeline_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 409 Conflict

  @team:ddoghq/observability-pipelines
  Scenario: Delete a pipeline returns "Not Found" response
    Given new "DeletePipeline" request
    And request contains "pipeline_id" parameter with value "3fa85f64-5717-4562-b3fc-2c963f66afa6"
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/observability-pipelines
  Scenario: Delete a pipeline returns "OK" response
    Given there is a valid "pipeline" in the system
    And new "DeletePipeline" request
    And request contains "pipeline_id" parameter from "pipeline.data.id"
    When the request is sent
    Then the response status is 204 OK

  @team:ddoghq/observability-pipelines
  Scenario: Get a pipeline preserves opaque UI metadata
    Given there is a valid "pipeline_with_ui_metadata" in the system
    And new "GetPipeline" request
    And request contains "pipeline_id" parameter from "pipeline_with_ui_metadata.data.id"
    When the request is sent
    Then the response status is 200 OK
    And the response "data.attributes.config.ui_metadata" has the same value as "pipeline_with_ui_metadata.data.attributes.config.ui_metadata"

  @team:ddoghq/observability-pipelines
  Scenario: Get a specific pipeline returns "OK" response
    Given there is a valid "pipeline" in the system
    And new "GetPipeline" request
    And request contains "pipeline_id" parameter from "pipeline.data.id"
    When the request is sent
    Then the response status is 200 OK
    And the response "data" has field "id"
    And the response "data.type" is equal to "pipelines"
    And the response "data.attributes.name" is equal to "Main Observability Pipeline"
    And the response "data.attributes.config.sources" has length 1
    And the response "data.attributes.config.processor_groups" has length 1
    And the response "data.attributes.config.destinations" has length 1

  @team:ddoghq/observability-pipelines
  Scenario: List pipelines returns "Bad Request" response
    Given new "ListPipelines" request
    And request contains "page[size]" parameter with value 0
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/observability-pipelines
  Scenario: List pipelines returns "OK" response
    Given there is a valid "pipeline" in the system
    And new "ListPipelines" request
    When the request is sent
    Then the response status is 200 OK
    And the response "data[0]" has field "id"
    And the response "data[0].type" is equal to "pipelines"
    And the response "data[0].attributes" has field "name"
    And the response "data[0].attributes.config.sources[0]" has field "id"
    And the response "data[0].attributes.config.destinations[0]" has field "id"

  @team:ddoghq/observability-pipelines
  Scenario: Update a pipeline discards invalid base64 UI metadata
    Given there is a valid "pipeline_with_ui_metadata" in the system
    And new "UpdatePipeline" request
    And request contains "pipeline_id" parameter from "pipeline_with_ui_metadata.data.id"
    And body with value {"data":{"id":"{{ pipeline_with_ui_metadata.data.id }}","type":"pipelines","attributes":{"name":"Updated UI metadata {{ unique }}","config":{"sources":[{"id":"source-1","type":"datadog_agent"}],"processor_groups":[{"id":"group-1","inputs":["source-1"],"enabled":true,"include":"*","processors":[{"id":"filter-1","type":"filter","include":"*","enabled":true}]}],"destinations":[{"id":"destination-1","type":"datadog_logs","inputs":["group-1"]}],"ui_metadata":"not-base64"}}}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.attributes.config" does not have field "ui_metadata"

  @team:ddoghq/observability-pipelines
  Scenario: Update a pipeline discards unknown UI metadata properties
    Given there is a valid "pipeline_with_ui_metadata" in the system
    And new "UpdatePipeline" request
    And request contains "pipeline_id" parameter from "pipeline_with_ui_metadata.data.id"
    And body with value {"data":{"id":"{{ pipeline_with_ui_metadata.data.id }}","type":"pipelines","attributes":{"name":"Updated UI metadata {{ unique }}","config":{"sources":[{"id":"source-1","type":"datadog_agent"}],"processor_groups":[{"id":"group-1","inputs":["source-1"],"enabled":true,"include":"*","processors":[{"id":"filter-1","type":"filter","include":"*","enabled":true}]}],"destinations":[{"id":"destination-1","type":"datadog_logs","inputs":["group-1"]}],"ui_metadata":"eyJ1bmtub3duIjoidmFsdWUifQ=="}}}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.attributes.config" does not have field "ui_metadata"

  @team:ddoghq/observability-pipelines
  Scenario: Update a pipeline preserves opaque UI metadata
    Given there is a valid "pipeline_with_ui_metadata" in the system
    And new "UpdatePipeline" request
    And request contains "pipeline_id" parameter from "pipeline_with_ui_metadata.data.id"
    And body with value {"data":{"id":"{{ pipeline_with_ui_metadata.data.id }}","type":"pipelines","attributes":{"name":"Updated UI metadata {{ unique }}","config":{"sources":[{"id":"source-1","type":"datadog_agent"}],"processor_groups":[{"id":"group-1","inputs":["source-1"],"enabled":true,"include":"*","processors":[{"id":"filter-1","type":"filter","include":"*","enabled":true}]}],"destinations":[{"id":"destination-1","type":"datadog_logs","inputs":["group-1"]}],"ui_metadata":"{{ pipeline_with_ui_metadata.data.attributes.config.ui_metadata }}"}}}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.attributes.config.ui_metadata" has the same value as "pipeline_with_ui_metadata.data.attributes.config.ui_metadata"

  @team:ddoghq/observability-pipelines
  Scenario: Update a pipeline removes omitted UI metadata
    Given there is a valid "pipeline_with_ui_metadata" in the system
    And new "UpdatePipeline" request
    And request contains "pipeline_id" parameter from "pipeline_with_ui_metadata.data.id"
    And body with value {"data":{"id":"{{ pipeline_with_ui_metadata.data.id }}","type":"pipelines","attributes":{"name":"Updated UI metadata {{ unique }}","config":{"sources":[{"id":"source-1","type":"datadog_agent"}],"processor_groups":[{"id":"group-1","inputs":["source-1"],"enabled":true,"include":"*","processors":[{"id":"filter-1","type":"filter","include":"*","enabled":true}]}],"destinations":[{"id":"destination-1","type":"datadog_logs","inputs":["group-1"]}]}}}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.attributes.config" does not have field "ui_metadata"

  @team:ddoghq/observability-pipelines
  Scenario: Update a pipeline returns "Bad Request" response
    Given new "UpdatePipeline" request
    And there is a valid "pipeline" in the system
    And request contains "pipeline_id" parameter from "pipeline.data.id"
    And body with value {"data": {"attributes": {"config": {"destinations": [{"id": "datadog-logs-destination", "inputs": ["my-processor-group"], "type": "datadog_logs"}], "processor_groups": [{"enabled": true, "id": "unknown-processor", "include": "service:my-service", "inputs": ["datadog-agent-source"], "processors": [{"enabled": true, "id": "filter-processor", "include": "status:error", "type": "filter"}]}], "sources": [{"id": "datadog-agent-source", "type": "datadog_agent"}]}, "name": "Main Observability Pipeline"}, "id": "3fa85f64-5717-4562-b3fc-2c963f66afa6", "type": "pipelines"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/observability-pipelines
  Scenario: Update a pipeline returns "Conflict" response
    Given new "UpdatePipeline" request
    And request contains "pipeline_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"config": {"anomaly_detection": {"enabled": true}, "destinations": [{"id": "datadog-logs-destination", "inputs": ["my-processor-group"], "type": "datadog_logs"}], "end_to_end_acknowledgements": false, "pipeline_type": "logs", "processor_groups": [{"enabled": true, "id": "my-processor-group", "include": "service:my-service", "inputs": ["datadog-agent-source"], "processors": [{"enabled": true, "id": "filter-processor", "include": "status:error", "type": "filter"}, {"enabled": true, "field": "message", "id": "json-processor", "include": "*", "type": "parse_json"}]}], "processors": [], "sources": [{"id": "datadog-agent-source", "type": "datadog_agent"}], "ui_metadata": "eyJzaGFyZWRQcm9jZXNzb3JHcm91cElkIjoiZ3JvdXAtMSIsInByZXByb2Nlc3Nvckdyb3VwSWRzIjpbXX0="}, "name": "Main Observability Pipeline"}, "id": "3fa85f64-5717-4562-b3fc-2c963f66afa6", "type": "pipelines"}}
    When the request is sent
    Then the response status is 409 Conflict

  @team:ddoghq/observability-pipelines
  Scenario: Update a pipeline returns "Not Found" response
    Given new "UpdatePipeline" request
    And request contains "pipeline_id" parameter with value "3fa85f64-5717-4562-b3fc-2c963f66afa6"
    And body with value {"data": {"attributes": {"config": {"destinations": [{"id": "datadog-logs-destination", "inputs": ["my-processor-group"], "type": "datadog_logs"}], "processor_groups": [{"enabled": true, "id": "my-processor-group", "include": "service:my-service", "inputs": ["datadog-agent-source"], "processors": [{"enabled": true, "id": "filter-processor", "include": "status:error", "type": "filter"}]}], "sources": [{"id": "datadog-agent-source", "type": "datadog_agent"}]}, "name": "Main Observability Pipeline"}, "id": "3fa85f64-5717-4562-b3fc-2c963f66afa6", "type": "pipelines"}}
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/observability-pipelines
  Scenario: Update a pipeline returns "OK" response
    Given there is a valid "pipeline" in the system
    And new "UpdatePipeline" request
    And request contains "pipeline_id" parameter from "pipeline.data.id"
    And body with value {"data": {"attributes": {"config": {"destinations": [{"id": "updated-datadog-logs-destination-id", "inputs": ["my-processor-group"], "type": "datadog_logs"}], "processor_groups": [{"enabled": true, "id": "my-processor-group", "include": "service:my-service", "inputs": ["datadog-agent-source"], "processors": [{"enabled": true, "id": "filter-processor", "include": "status:error", "type": "filter"}]}], "sources": [{"id": "datadog-agent-source", "type": "datadog_agent"}]}, "name": "Updated Pipeline Name"}, "id": "3fa85f64-5717-4562-b3fc-2c963f66afa6", "type": "pipelines"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data" has field "id"
    And the response "data.type" is equal to "pipelines"
    And the response "data.attributes.name" is equal to "Updated Pipeline Name"
    And the response "data.attributes.config.sources" has length 1
    And the response "data.attributes.config.processor_groups" has length 1
    And the response "data.attributes.config.destinations" has length 1
    And the response "data.attributes.config.destinations[0].id" is equal to "updated-datadog-logs-destination-id"

  @team:ddoghq/observability-pipelines
  Scenario: Validate a metrics pipeline with Datadog Metrics destination routes returns "OK" response
    Given new "ValidatePipeline" request
    And body with value {"data": {"attributes": {"config": {"pipeline_type": "metrics", "destinations": [{"id": "datadog-metrics-destination", "inputs": ["my-processor-group"], "type": "datadog_metrics", "routes": [{"route_id": "datadog-metrics-route-us1", "name": "Production metrics", "include": "name:checkout.*", "site": "us1", "api_key_key": "API_KEY_IDENTIFIER"}, {"route_id": "datadog-metrics-route-eu", "include": "name:payments.*", "site": "eu", "api_key_key": "EU_API_KEY_IDENTIFIER"}]}], "processor_groups": [{"enabled": true, "id": "my-processor-group", "include": "*", "inputs": ["datadog-agent-source"], "processors": [{"enabled": true, "id": "filter-processor", "include": "*", "type": "filter"}]}], "sources": [{"id": "datadog-agent-source", "type": "datadog_agent"}]}, "name": "Metrics Pipeline with Datadog Metrics Routes"}, "type": "pipelines"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "errors" has length 0

  @team:ddoghq/observability-pipelines
  Scenario: Validate a metrics pipeline with enrichment table processor file lookup returns "OK" response
    Given new "ValidatePipeline" request
    And body with value {"data": {"attributes": {"config": {"pipeline_type": "metrics", "destinations": [{"id": "datadog-metrics-destination", "inputs": ["my-processor-group"], "type": "datadog_metrics"}], "processor_groups": [{"enabled": true, "id": "my-processor-group", "include": "*", "inputs": ["datadog-agent-source"], "processors": [{"enabled": true, "id": "enrichment-table-processor", "include": "*", "type": "enrichment_table", "file": {"encoding": {"delimiter": ",", "type": "csv", "includes_headers": true}, "key": {"column": "service", "source": {"type": "tag", "name": "service"}}, "path": "/etc/enrichment/lookup.csv"}}]}], "sources": [{"id": "datadog-agent-source", "type": "datadog_agent"}]}, "name": "Metrics Pipeline with Enrichment Table File Lookup"}, "type": "pipelines"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "errors" has length 0

  @team:ddoghq/observability-pipelines
  Scenario: Validate a metrics pipeline with enrichment table processor reference table returns "OK" response
    Given new "ValidatePipeline" request
    And body with value {"data": {"attributes": {"config": {"pipeline_type": "metrics", "destinations": [{"id": "datadog-metrics-destination", "inputs": ["my-processor-group"], "type": "datadog_metrics"}], "processor_groups": [{"enabled": true, "id": "my-processor-group", "include": "*", "inputs": ["datadog-agent-source"], "processors": [{"enabled": true, "id": "enrichment-table-processor", "include": "*", "type": "enrichment_table", "reference_table": {"table_id": "metric-enrichment", "key": {"source": {"type": "metric_name"}}, "columns": ["environment", "team"]}}]}], "sources": [{"id": "datadog-agent-source", "type": "datadog_agent"}]}, "name": "Metrics Pipeline with Enrichment Table Reference Table"}, "type": "pipelines"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "errors" has length 0

  @team:ddoghq/observability-pipelines
  Scenario: Validate a metrics pipeline with opentelemetry source returns "OK" response
    Given new "ValidatePipeline" request
    And body with value {"data": {"attributes": {"config": {"pipeline_type": "metrics", "destinations": [{"id": "datadog-metrics-destination", "inputs": ["my-processor-group"], "type": "datadog_metrics"}], "processor_groups": [{"enabled": true, "id": "my-processor-group", "include": "*", "inputs": ["opentelemetry-source"], "processors": [{"enabled": true, "id": "filter-processor", "include": "env:production", "type": "filter"}]}], "sources": [{"id": "opentelemetry-source", "type": "opentelemetry"}]}, "name": "Metrics OTel Pipeline"}, "type": "pipelines"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "errors" has length 0

  @team:ddoghq/observability-pipelines
  Scenario: Validate an observability pipeline returns "Bad Request" response
    Given new "ValidatePipeline" request
    And body with value {"data": {"attributes": {"config": {"destinations": [{"id": "datadog-logs-destination", "inputs": ["my-processor-group"], "type": "datadog_logs"}], "processor_groups": [{"enabled": true, "id": "my-processor-group", "include": "service:my-service", "inputs": ["datadog-agent-source"], "processors": [{"enabled": true, "id": "filter-processor", "type": "filter"}]}], "sources": [{"id": "datadog-agent-source", "type": "datadog_agent"}]}, "name": "Main Observability Pipeline"}, "type": "pipelines"}}
    When the request is sent
    Then the response status is 400 Bad Request
    And the response "errors[0].title" is equal to "include is required"
    And the response "errors[0].meta.field" is equal to "include"
    And the response "errors[0].meta.id" is equal to "filter-processor"
    And the response "errors[0].meta.message" is equal to "include is required"

  @team:ddoghq/observability-pipelines
  Scenario: Validate an observability pipeline returns "OK" response
    Given new "ValidatePipeline" request
    And body with value {"data": {"attributes": {"config": {"destinations": [{"id": "datadog-logs-destination", "inputs": ["my-processor-group"], "type": "datadog_logs"}], "processor_groups": [{"enabled": true, "id": "my-processor-group", "include": "service:my-service", "inputs": ["datadog-agent-source"], "processors": [{"enabled": true, "id": "filter-processor", "include": "status:error", "type": "filter"}]}], "sources": [{"id": "datadog-agent-source", "type": "datadog_agent"}]}, "name": "Main Observability Pipeline"}, "type": "pipelines"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "errors" has length 0

  @team:ddoghq/observability-pipelines
  Scenario: Validate an observability pipeline with ClickHouse destination arrow_stream format returns "OK" response
    Given new "ValidatePipeline" request
    And body with value {"data": {"attributes": {"config": {"destinations": [{"id": "clickhouse-destination", "inputs": ["my-processor-group"], "type": "clickhouse", "table": "application_logs", "database": "my_database", "format": "arrow_stream", "batch_encoding": {"codec": "arrow_stream", "allow_nullable_fields": false}, "compression": "gzip", "auth": {"strategy": "basic", "username_key": "CLICKHOUSE_USERNAME", "password_key": "CLICKHOUSE_PASSWORD"}, "batch": {"max_events": 1000, "timeout_secs": 1}}], "processor_groups": [{"enabled": true, "id": "my-processor-group", "include": "service:my-service", "inputs": ["datadog-agent-source"], "processors": [{"enabled": true, "id": "filter-processor", "include": "status:error", "type": "filter"}]}], "sources": [{"id": "datadog-agent-source", "type": "datadog_agent"}]}, "name": "Pipeline with ClickHouse Destination Arrow Stream"}, "type": "pipelines"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "errors" has length 0

  @team:ddoghq/observability-pipelines
  Scenario: Validate an observability pipeline with ClickHouse destination returns "OK" response
    Given new "ValidatePipeline" request
    And body with value {"data": {"attributes": {"config": {"destinations": [{"id": "clickhouse-destination", "inputs": ["my-processor-group"], "type": "clickhouse", "table": "application_logs", "database": "my_database", "compression": "gzip", "auth": {"strategy": "basic", "username_key": "CLICKHOUSE_USERNAME", "password_key": "CLICKHOUSE_PASSWORD"}, "batch": {"max_events": 1000, "timeout_secs": 1}}], "processor_groups": [{"enabled": true, "id": "my-processor-group", "include": "service:my-service", "inputs": ["datadog-agent-source"], "processors": [{"enabled": true, "id": "filter-processor", "include": "status:error", "type": "filter"}]}], "sources": [{"id": "datadog-agent-source", "type": "datadog_agent"}]}, "name": "Pipeline with ClickHouse Destination"}, "type": "pipelines"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "errors" has length 0

  @team:ddoghq/observability-pipelines
  Scenario: Validate an observability pipeline with ClickHouse destination with all fields set returns "OK" response
    Given new "ValidatePipeline" request
    And body with value {"data": {"attributes": {"config": {"destinations": [{"id": "clickhouse-destination", "inputs": ["my-processor-group"], "type": "clickhouse", "endpoint_url_key": "CLICKHOUSE_ENDPOINT_URL", "database": "my_database", "table": "application_logs", "format": "arrow_stream", "skip_unknown_fields": true, "date_time_best_effort": true, "compression": {"algorithm": "gzip", "level": 6}, "auth": {"strategy": "basic", "username_key": "CLICKHOUSE_USERNAME", "password_key": "CLICKHOUSE_PASSWORD"}, "batch": {"max_events": 1000, "timeout_secs": 1}, "batch_encoding": {"codec": "arrow_stream", "allow_nullable_fields": true}, "tls": {"crt_file": "/path/to/cert.crt", "ca_file": "/path/to/ca.crt", "key_file": "/path/to/key.key", "key_pass_key": "TLS_KEY_PASSPHRASE"}, "buffer": {"type": "memory", "max_events": 500, "when_full": "block"}}], "processor_groups": [{"enabled": true, "id": "my-processor-group", "include": "service:my-service", "inputs": ["datadog-agent-source"], "processors": [{"enabled": true, "id": "filter-processor", "include": "status:error", "type": "filter"}]}], "sources": [{"id": "datadog-agent-source", "type": "datadog_agent"}]}, "name": "Pipeline with ClickHouse Destination All Fields"}, "type": "pipelines"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "errors" has length 0

  @team:ddoghq/observability-pipelines
  Scenario: Validate an observability pipeline with CrowdStrike FDR source returns "OK" response
    Given new "ValidatePipeline" request
    And body with value {"data": {"attributes": {"config": {"destinations": [{"id": "datadog-logs-destination", "inputs": ["my-processor-group"], "type": "datadog_logs"}], "processor_groups": [{"enabled": true, "id": "my-processor-group", "include": "service:my-service", "inputs": ["crowdstrike-fdr-source"], "processors": [{"enabled": true, "id": "filter-processor", "include": "service:my-service", "type": "filter"}]}], "sources": [{"id": "crowdstrike-fdr-source", "type": "crowdstrike_fdr", "region": "us-west-2", "url_key": "CROWDSTRIKE_FDR_SQS_URL", "access_key_id_key": "CROWDSTRIKE_FDR_AWS_ACCESS_KEY_ID", "secret_access_key_key": "CROWDSTRIKE_FDR_AWS_SECRET_ACCESS_KEY", "visibility_timeout_secs": 300, "client_concurrency": 4, "max_number_of_messages": 1}]}, "name": "Pipeline with CrowdStrike FDR Source"}, "type": "pipelines"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "errors" has length 0

  @team:ddoghq/observability-pipelines
  Scenario: Validate an observability pipeline with HTTP server source client_identity inline allowlist returns "OK" response
    Given new "ValidatePipeline" request
    And body with value {"data": {"attributes": {"config": {"destinations": [{"id": "datadog-logs-destination", "inputs": ["my-processor-group"], "type": "datadog_logs"}], "processor_groups": [{"enabled": true, "id": "my-processor-group", "include": "service:my-service", "inputs": ["http-server-source"], "processors": [{"enabled": true, "id": "filter-processor", "include": "status:error", "type": "filter"}]}], "sources": [{"id": "http-server-source", "type": "http_server", "auth_strategy": "none", "decoding": "json", "tls": {"crt_file": "/path/to/cert.crt", "ca_file": "/path/to/ca.crt", "key_file": "/path/to/key.key", "verify_certificate": true, "client_identity": {"mode": "enforce", "allowlist": {"rules": [{"name": "collectors", "dns_sans": ["*.collectors.example.com"]}]}}}}]}, "name": "Pipeline with HTTP server client identity"}, "type": "pipelines"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "errors" has length 0

  @team:ddoghq/observability-pipelines
  Scenario: Validate an observability pipeline with HTTP server source client_identity without verify_certificate returns "Bad Request" response
    Given new "ValidatePipeline" request
    And body with value {"data": {"attributes": {"config": {"destinations": [{"id": "datadog-logs-destination", "inputs": ["my-processor-group"], "type": "datadog_logs"}], "processor_groups": [{"enabled": true, "id": "my-processor-group", "include": "service:my-service", "inputs": ["http-server-source"], "processors": [{"enabled": true, "id": "filter-processor", "include": "status:error", "type": "filter"}]}], "sources": [{"id": "http-server-source", "type": "http_server", "auth_strategy": "none", "decoding": "json", "tls": {"crt_file": "/path/to/cert.crt", "ca_file": "/path/to/ca.crt", "key_file": "/path/to/key.key", "client_identity": {"mode": "enforce", "allowlist": {"rules": [{"name": "collectors", "dns_sans": ["*.collectors.example.com"]}]}}}}]}, "name": "Pipeline with HTTP server client identity"}, "type": "pipelines"}}
    When the request is sent
    Then the response status is 400 Bad Request
    And the response "errors[0].title" is equal to "verify_certificate must be true when client_identity is set"
    And the response "errors[0].meta.field" is equal to "tls.verify_certificate"
    And the response "errors[0].meta.id" is equal to "http-server-source"
    And the response "errors[0].meta.message" is equal to "verify_certificate must be true when client_identity is set"

  @team:ddoghq/observability-pipelines
  Scenario: Validate an observability pipeline with HTTP server source headers returns "OK" response
    Given new "ValidatePipeline" request
    And body with value {"data": {"attributes": {"config": {"destinations": [{"id": "datadog-logs-destination", "inputs": ["my-processor-group"], "type": "datadog_logs"}], "processor_groups": [{"enabled": true, "id": "my-processor-group", "include": "service:my-service", "inputs": ["http-server-source"], "processors": [{"enabled": true, "id": "filter-processor", "include": "status:error", "type": "filter"}]}], "sources": [{"id": "http-server-source", "type": "http_server", "auth_strategy": "none", "decoding": "json", "headers": ["X-Tenant-Id", "X-Correlation-Id"]}]}, "name": "Pipeline with HTTP server request headers"}, "type": "pipelines"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "errors" has length 0

  @team:ddoghq/observability-pipelines
  Scenario: Validate an observability pipeline with HTTP server source valid_tokens returns "OK" response
    Given new "ValidatePipeline" request
    And body with value {"data": {"attributes": {"config": {"destinations": [{"id": "datadog-logs-destination", "inputs": ["my-processor-group"], "type": "datadog_logs"}], "processor_groups": [{"enabled": true, "id": "my-processor-group", "include": "service:my-service", "inputs": ["http-server-source"], "processors": [{"enabled": true, "id": "filter-processor", "include": "status:error", "type": "filter"}]}], "sources": [{"id": "http-server-source", "type": "http_server", "auth_strategy": "none", "decoding": "json", "valid_tokens": [{"token_key": "HTTP_SERVER_TOKEN", "enabled": true, "path_to_token": {"header": "X-Token"}, "field_to_add": {"key": "token_name", "value": "primary_token"}}, {"token_key": "HTTP_SERVER_TOKEN_BACKUP", "enabled": true, "path_to_token": "path"}]}]}, "name": "Pipeline with HTTP server valid_tokens"}, "type": "pipelines"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "errors" has length 0

  @team:ddoghq/observability-pipelines
  Scenario: Validate an observability pipeline with OCSF mapper custom mapping returns "OK" response
    Given new "ValidatePipeline" request
    And body with value {"data": {"attributes": {"config": {"destinations": [{"id": "datadog-logs-destination", "inputs": ["my-processor-group"], "type": "datadog_logs"}], "processor_groups": [{"enabled": true, "id": "my-processor-group", "include": "service:my-service", "inputs": ["datadog-agent-source"], "processors": [{"enabled": true, "id": "ocsf-mapper-processor", "include": "service:my-service", "mappings": [{"include": "source:custom", "mapping": {"mapping": [{"default": "", "dest": "time", "source": "timestamp"}, {"default": "", "dest": "severity", "source": "level"}, {"default": "", "dest": "device.type", "lookup": {"table": [{"contains": "Desktop", "value": "desktop"}]}, "source": "host.type"}], "metadata": {"class": "Device Inventory Info", "profiles": ["container"], "version": "1.3.0"}, "version": 1}}], "type": "ocsf_mapper"}]}], "sources": [{"id": "datadog-agent-source", "type": "datadog_agent"}]}, "name": "OCSF Custom Mapper Pipeline"}, "type": "pipelines"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "errors" has length 0

  @team:ddoghq/observability-pipelines
  Scenario: Validate an observability pipeline with OCSF mapper invalid custom mapping returns "Bad Request" response
    Given new "ValidatePipeline" request
    And body with value {"data": {"attributes": {"config": {"destinations": [{"id": "datadog-logs-destination", "inputs": ["my-processor-group"], "type": "datadog_logs"}], "processor_groups": [{"enabled": true, "id": "my-processor-group", "include": "service:my-service", "inputs": ["datadog-agent-source"], "processors": [{"enabled": true, "id": "ocsf-mapper-processor", "include": "service:my-service", "mappings": [{"include": "source:custom", "mapping": {"mapping": [{"dest": "time", "source": "timestamp"}], "metadata": {"class": "Invalid Class", "profiles": ["container"], "version": "1.3.0"}, "version": 0}}], "type": "ocsf_mapper"}]}], "sources": [{"id": "datadog-agent-source", "type": "datadog_agent"}]}, "name": "OCSF Invalid Mapper Pipeline"}, "type": "pipelines"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/observability-pipelines
  Scenario: Validate an observability pipeline with OCSF mapper keep_unmatched returns "OK" response
    Given new "ValidatePipeline" request
    And body with value {"data": {"attributes": {"config": {"destinations": [{"id": "datadog-logs-destination", "inputs": ["my-processor-group"], "type": "datadog_logs"}], "processor_groups": [{"enabled": true, "id": "my-processor-group", "include": "service:my-service", "inputs": ["datadog-agent-source"], "processors": [{"enabled": true, "id": "ocsf-mapper-processor", "include": "service:my-service", "type": "ocsf_mapper", "keep_unmatched": true, "mappings": [{"include": "source:cloudtrail", "mapping": "CloudTrail Account Change"}]}]}], "sources": [{"id": "datadog-agent-source", "type": "datadog_agent"}]}, "name": "OCSF Mapper Keep Unmatched Pipeline"}, "type": "pipelines"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "errors" has length 0

  @team:ddoghq/observability-pipelines
  Scenario: Validate an observability pipeline with OCSF mapper library mapping returns "OK" response
    Given new "ValidatePipeline" request
    And body with value {"data": {"attributes": {"config": {"destinations": [{"id": "datadog-logs-destination", "inputs": ["my-processor-group"], "type": "datadog_logs"}], "processor_groups": [{"enabled": true, "id": "my-processor-group", "include": "service:my-service", "inputs": ["datadog-agent-source"], "processors": [{"enabled": true, "id": "ocsf-mapper-processor", "include": "service:my-service", "type": "ocsf_mapper", "mappings": [{"include": "source:cloudtrail", "mapping": "CloudTrail Account Change"}]}]}], "sources": [{"id": "datadog-agent-source", "type": "datadog_agent"}]}, "name": "OCSF Mapper Pipeline"}, "type": "pipelines"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "errors" has length 0

  @team:ddoghq/observability-pipelines
  Scenario: Validate an observability pipeline with OpenTelemetry source HTTP headers returns "OK" response
    Given new "ValidatePipeline" request
    And body with value {"data": {"attributes": {"config": {"destinations": [{"id": "datadog-logs-destination", "inputs": ["my-processor-group"], "type": "datadog_logs"}], "processor_groups": [{"enabled": true, "id": "my-processor-group", "include": "service:my-service", "inputs": ["opentelemetry-source"], "processors": [{"enabled": true, "id": "filter-processor", "include": "status:error", "type": "filter"}]}], "sources": [{"id": "opentelemetry-source", "type": "opentelemetry", "http": {"headers": ["X-Tenant-Id"]}}]}, "name": "Pipeline with OpenTelemetry request headers"}, "type": "pipelines"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "errors" has length 0

  @team:ddoghq/observability-pipelines
  Scenario: Validate an observability pipeline with Splunk HEC destination endpoint_target returns "OK" response
    Given new "ValidatePipeline" request
    And body with value {"data": {"attributes": {"config": {"destinations": [{"id": "splunk-hec-destination", "inputs": ["my-processor-group"], "type": "splunk_hec", "token_key": "SPLUNK_HEC_TOKEN", "endpoint_target": "raw"}], "processor_groups": [{"enabled": true, "id": "my-processor-group", "include": "service:my-service", "inputs": ["datadog-agent-source"], "processors": [{"enabled": true, "id": "filter-processor", "include": "status:error", "type": "filter"}]}], "sources": [{"id": "datadog-agent-source", "type": "datadog_agent"}]}, "name": "Pipeline with Splunk HEC endpoint_target"}, "type": "pipelines"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "errors" has length 0

  @team:ddoghq/observability-pipelines
  Scenario: Validate an observability pipeline with Splunk HEC destination token_strategy returns "OK" response
    Given new "ValidatePipeline" request
    And body with value {"data": {"attributes": {"config": {"destinations": [{"id": "splunk-hec-destination", "inputs": ["my-processor-group"], "type": "splunk_hec", "token_key": "SPLUNK_HEC_TOKEN", "token_strategy": "custom"}], "processor_groups": [{"enabled": true, "id": "my-processor-group", "include": "service:my-service", "inputs": ["datadog-agent-source"], "processors": [{"enabled": true, "id": "filter-processor", "include": "status:error", "type": "filter"}]}], "sources": [{"id": "datadog-agent-source", "type": "datadog_agent"}]}, "name": "Pipeline with Splunk HEC token_strategy"}, "type": "pipelines"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "errors" has length 0

  @team:ddoghq/observability-pipelines
  Scenario: Validate an observability pipeline with Splunk HEC source store_hec_token returns "OK" response
    Given new "ValidatePipeline" request
    And body with value {"data": {"attributes": {"config": {"destinations": [{"id": "datadog-logs-destination", "inputs": ["my-processor-group"], "type": "datadog_logs"}], "processor_groups": [{"enabled": true, "id": "my-processor-group", "include": "service:my-service", "inputs": ["splunk-hec-source"], "processors": [{"enabled": true, "id": "filter-processor", "include": "status:error", "type": "filter"}]}], "sources": [{"id": "splunk-hec-source", "type": "splunk_hec", "store_hec_token": true}]}, "name": "Pipeline with Splunk HEC store_hec_token"}, "type": "pipelines"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "errors" has length 0

  @team:ddoghq/observability-pipelines
  Scenario: Validate an observability pipeline with Splunk HEC source valid_tokens returns "OK" response
    Given new "ValidatePipeline" request
    And body with value {"data": {"attributes": {"config": {"destinations": [{"id": "datadog-logs-destination", "inputs": ["my-processor-group"], "type": "datadog_logs"}], "processor_groups": [{"enabled": true, "id": "my-processor-group", "include": "service:my-service", "inputs": ["splunk-hec-source"], "processors": [{"enabled": true, "id": "filter-processor", "include": "status:error", "type": "filter"}]}], "sources": [{"id": "splunk-hec-source", "type": "splunk_hec", "valid_tokens": [{"token_key": "SPLUNK_HEC_TOKEN", "enabled": true, "field_to_add": {"key": "token_name", "value": "primary_token"}}, {"token_key": "SPLUNK_HEC_TOKEN_BACKUP", "enabled": false}]}]}, "name": "Pipeline with Splunk HEC valid_tokens"}, "type": "pipelines"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "errors" has length 0

  @team:ddoghq/observability-pipelines
  Scenario: Validate an observability pipeline with Splunk TCP source client_identity allowlist file returns "OK" response
    Given new "ValidatePipeline" request
    And body with value {"data": {"attributes": {"config": {"destinations": [{"id": "datadog-logs-destination", "inputs": ["my-processor-group"], "type": "datadog_logs"}], "processor_groups": [{"enabled": true, "id": "my-processor-group", "include": "service:my-service", "inputs": ["splunk-tcp-source"], "processors": [{"enabled": true, "id": "filter-processor", "include": "status:error", "type": "filter"}]}], "sources": [{"id": "splunk-tcp-source", "type": "splunk_tcp", "tls": {"crt_file": "/path/to/cert.crt", "ca_file": "/path/to/ca.crt", "key_file": "/path/to/key.key", "verify_certificate": true, "client_identity": {"mode": "audit", "allowlist_file": "client-allowlist.yaml"}}}]}, "name": "Pipeline with Splunk TCP client identity"}, "type": "pipelines"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "errors" has length 0

  @team:ddoghq/observability-pipelines
  Scenario: Validate an observability pipeline with Splunk TCP source max_connection_duration_secs returns "OK" response
    Given new "ValidatePipeline" request
    And body with value {"data": {"attributes": {"config": {"destinations": [{"id": "datadog-logs-destination", "inputs": ["my-processor-group"], "type": "datadog_logs"}], "processor_groups": [{"enabled": true, "id": "my-processor-group", "include": "service:my-service", "inputs": ["splunk-tcp-source"], "processors": [{"enabled": true, "id": "filter-processor", "include": "status:error", "type": "filter"}]}], "sources": [{"id": "splunk-tcp-source", "type": "splunk_tcp", "max_connection_duration_secs": 3600}]}, "name": "Pipeline with Splunk TCP max connection duration"}, "type": "pipelines"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "errors" has length 0

  @team:ddoghq/observability-pipelines
  Scenario: Validate an observability pipeline with amazon S3 source compression returns "OK" response
    Given new "ValidatePipeline" request
    And body with value {"data": {"attributes": {"config": {"destinations": [{"id": "datadog-logs-destination", "inputs": ["my-processor-group"], "type": "datadog_logs"}], "processor_groups": [{"enabled": true, "id": "my-processor-group", "include": "service:my-service", "inputs": ["amazon-s3-source"], "processors": [{"enabled": true, "id": "filter-processor", "include": "service:my-service", "type": "filter"}]}], "sources": [{"id": "amazon-s3-source", "type": "amazon_s3", "region": "us-east-1", "compression": "gzip"}]}, "name": "Pipeline with S3 Source Compression"}, "type": "pipelines"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "errors" has length 0

  @team:ddoghq/observability-pipelines
  Scenario: Validate an observability pipeline with an empty processor group returns "OK" response
    Given new "ValidatePipeline" request
    And body with value {"data": {"attributes": {"config": {"destinations": [{"id": "datadog-logs-destination", "inputs": ["my-processor-group"], "type": "datadog_logs"}], "processor_groups": [{"enabled": true, "id": "my-processor-group", "include": "*", "inputs": ["datadog-agent-source"]}], "sources": [{"id": "datadog-agent-source", "type": "datadog_agent"}]}, "name": "Pipeline with Empty Processor Group"}, "type": "pipelines"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "errors" has length 0

  @skip @team:ddoghq/observability-pipelines
  Scenario: Validate an observability pipeline with cloud_prem destination buffer returns "OK" response
    Given new "ValidatePipeline" request
    And body with value {"data": {"attributes": {"config": {"destinations": [{"id": "cloud-prem-destination", "inputs": ["my-processor-group"], "type": "cloud_prem", "endpoint_url_key": "CLOUDPREM_ENDPOINT_URL", "buffer": {"type": "disk", "max_size": 1073741824, "when_full": "block"}}], "processor_groups": [{"enabled": true, "id": "my-processor-group", "include": "service:my-service", "inputs": ["datadog-agent-source"], "processors": [{"enabled": true, "id": "filter-processor", "include": "status:error", "type": "filter"}]}], "sources": [{"id": "datadog-agent-source", "type": "datadog_agent"}]}, "name": "Pipeline with CloudPrem Buffer"}, "type": "pipelines"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "errors" has length 0

  @team:ddoghq/observability-pipelines
  Scenario: Validate an observability pipeline with database source mssql engine returns "OK" response
    Given new "ValidatePipeline" request
    And body with value {"data": {"attributes": {"config": {"destinations": [{"id": "datadog-logs-destination", "inputs": ["my-processor-group"], "type": "datadog_logs"}], "processor_groups": [{"enabled": true, "id": "my-processor-group", "include": "service:my-service", "inputs": ["database-source"], "processors": [{"enabled": true, "id": "filter-processor", "include": "service:my-service", "type": "filter"}]}], "sources": [{"id": "database-source", "type": "database", "engine": {"type": "mssql", "connection_string_key": "SOURCE_DATABASE_CONNECTION_STRING", "auth": {"strategy": "entra_id", "credential": {"azure_credential_kind": "managed_identity"}}}, "queries": [{"name": "recent-orders", "file_path": "queries/recent_orders.sql", "execution": {"mode": "batch"}, "schedule": "0 2 * * *"}]}]}, "name": "Pipeline with Database Source MSSQL"}, "type": "pipelines"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "errors" has length 0

  @team:ddoghq/observability-pipelines
  Scenario: Validate an observability pipeline with database source multiple queries returns "OK" response
    Given new "ValidatePipeline" request
    And body with value {"data": {"attributes": {"config": {"destinations": [{"id": "datadog-logs-destination", "inputs": ["my-processor-group"], "type": "datadog_logs"}], "processor_groups": [{"enabled": true, "id": "my-processor-group", "include": "service:my-service", "inputs": ["database-source"], "processors": [{"enabled": true, "id": "filter-processor", "include": "service:my-service", "type": "filter"}]}], "sources": [{"id": "database-source", "type": "database", "engine": {"type": "mysql"}, "max_connections": 2, "queries": [{"name": "orders-snapshot", "file_path": "queries/orders_snapshot.sql", "execution": {"mode": "batch"}, "schedule": "0 0 * * 0"}, {"name": "new-orders", "file_path": "queries/new_orders.sql", "execution": {"mode": "incremental", "column": "order_id", "start_value": "0"}, "schedule": "*/30 * * * *"}]}]}, "name": "Pipeline with Database Source Multiple Queries"}, "type": "pipelines"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "errors" has length 0

  @team:ddoghq/observability-pipelines
  Scenario: Validate an observability pipeline with destination secret key returns "OK" response
    Given new "ValidatePipeline" request
    And body with value {"data": {"attributes": {"config": {"destinations": [{"id": "sumo-logic-destination", "inputs": ["my-processor-group"], "type": "sumo_logic", "endpoint_url_key": "SUMO_LOGIC_ENDPOINT_URL"}], "processor_groups": [{"enabled": true, "id": "my-processor-group", "include": "service:my-service", "inputs": ["datadog-agent-source"], "processors": [{"enabled": true, "id": "filter-processor", "include": "status:error", "type": "filter"}]}], "sources": [{"id": "datadog-agent-source", "type": "datadog_agent"}]}, "name": "Pipeline with Secret Key"}, "type": "pipelines"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "errors" has length 0

  @team:ddoghq/observability-pipelines
  Scenario: Validate an observability pipeline with enrichment table secret field lookup returns "OK" response
    Given new "ValidatePipeline" request
    And body with value {"data": {"attributes": {"config": {"destinations": [{"id": "datadog-logs-destination", "inputs": ["my-processor-group"], "type": "datadog_logs"}], "processor_groups": [{"enabled": true, "id": "my-processor-group", "include": "service:my-service", "inputs": ["datadog-agent-source"], "processors": [{"enabled": true, "id": "enrichment-processor", "include": "*", "target": "enriched", "type": "enrichment_table", "file": {"encoding": {"delimiter": ",", "type": "csv", "includes_headers": true}, "key": [{"column": "user_id", "comparison": "equals", "field": {"secret": "LOOKUP_KEY_SECRET"}}], "path": "/etc/enrichment/lookup.csv", "schema": [{"column": "user_id", "type": "string"}]}}]}], "sources": [{"id": "datadog-agent-source", "type": "datadog_agent"}]}, "name": "Pipeline with Enrichment Table Secret Field Lookup"}, "type": "pipelines"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "errors" has length 0

  @team:ddoghq/observability-pipelines
  Scenario: Validate an observability pipeline with grok library rules returns "OK" response
    Given new "ValidatePipeline" request
    And body with value {"data": {"attributes": {"config": {"destinations": [{"id": "datadog-logs-destination", "inputs": ["my-processor-group"], "type": "datadog_logs"}], "processor_groups": [{"enabled": true, "id": "my-processor-group", "include": "*", "inputs": ["datadog-agent-source"], "processors": [{"enabled": true, "id": "parse-grok-processor", "include": "*", "type": "parse_grok"}]}], "sources": [{"id": "datadog-agent-source", "type": "datadog_agent"}]}, "name": "Pipeline with Grok Library Rules"}, "type": "pipelines"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "errors" has length 0

  @team:ddoghq/observability-pipelines
  Scenario: Validate an observability pipeline with named and unnamed parse grok include rules returns "OK" response
    Given new "ValidatePipeline" request
    And body with value {"data": {"attributes": {"config": {"destinations": [{"id": "datadog-logs-destination", "inputs": ["my-processor-group"], "type": "datadog_logs"}], "processor_groups": [{"enabled": true, "id": "my-processor-group", "include": "service:my-service", "inputs": ["datadog-agent-source"], "processors": [{"enabled": true, "id": "parse-grok-processor", "include": "*", "type": "parse_grok", "field": "content", "rules": [{"include": "service:payments", "name": "payments", "match_rules": [{"name": "MyParsingRule", "rule": "%{word:user}"}]}, {"include": "service:checkout", "name": "checkout", "match_rules": [{"name": "MyParsingRule", "rule": "%{word:user}"}]}, {"include": "*", "match_rules": [{"name": "MyParsingRule", "rule": "%{word:user}"}]}]}]}], "sources": [{"id": "datadog-agent-source", "type": "datadog_agent"}]}, "name": "Pipeline with Named and Unnamed Grok Include Rules"}, "type": "pipelines"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "errors" has length 0

  @team:ddoghq/observability-pipelines
  Scenario: Validate an observability pipeline with parse grok processor include rules returns "OK" response
    Given new "ValidatePipeline" request
    And body with value {"data": {"attributes": {"config": {"destinations": [{"id": "datadog-logs-destination", "inputs": ["my-processor-group"], "type": "datadog_logs"}], "processor_groups": [{"enabled": true, "id": "my-processor-group", "include": "service:my-service", "inputs": ["datadog-agent-source"], "processors": [{"enabled": true, "id": "parse-grok-processor", "include": "*", "type": "parse_grok", "field": "content", "rules": [{"include": "service:foo", "match_rules": [{"name": "MyParsingRule", "rule": "%{word:user}"}]}]}]}], "sources": [{"id": "datadog-agent-source", "type": "datadog_agent"}]}, "name": "Pipeline with Parse Grok Include Rules"}, "type": "pipelines"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "errors" has length 0

  @team:ddoghq/observability-pipelines
  Scenario: Validate an observability pipeline with parse grok processor source rules returns "OK" response
    Given new "ValidatePipeline" request
    And body with value {"data": {"attributes": {"config": {"destinations": [{"id": "datadog-logs-destination", "inputs": ["my-processor-group"], "type": "datadog_logs"}], "processor_groups": [{"enabled": true, "id": "my-processor-group", "include": "service:my-service", "inputs": ["datadog-agent-source"], "processors": [{"enabled": true, "id": "parse-grok-processor", "include": "*", "type": "parse_grok", "rules": [{"source": "message", "match_rules": [{"name": "MyParsingRule", "rule": "%{word:user}"}]}]}]}], "sources": [{"id": "datadog-agent-source", "type": "datadog_agent"}]}, "name": "Pipeline with Parse Grok Source Rules"}, "type": "pipelines"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "errors" has length 0

  @team:ddoghq/observability-pipelines
  Scenario: Validate an observability pipeline with source secret key returns "OK" response
    Given new "ValidatePipeline" request
    And body with value {"data": {"attributes": {"config": {"destinations": [{"id": "datadog-logs-destination", "inputs": ["my-processor-group"], "type": "datadog_logs"}], "processor_groups": [{"enabled": true, "id": "my-processor-group", "include": "service:my-service", "inputs": ["http-client-source"], "processors": [{"enabled": true, "id": "filter-processor", "include": "status:error", "type": "filter"}]}], "sources": [{"id": "http-client-source", "type": "http_client", "decoding": "bytes", "scrape_interval_secs": 15, "scrape_timeout_secs": 5, "auth_strategy": "bearer", "token_key": "HTTP_CLIENT_TOKEN"}]}, "name": "Pipeline with Source Secret"}, "type": "pipelines"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "errors" has length 0

  @team:ddoghq/observability-pipelines
  Scenario: Validate an observability pipeline with spike protection processor returns "OK" response
    Given new "ValidatePipeline" request
    And body with value {"data": {"attributes": {"config": {"destinations": [{"id": "datadog-logs-destination", "inputs": ["my-processor-group"], "type": "datadog_logs"}], "processor_groups": [{"enabled": true, "id": "my-processor-group", "include": "service:my-service", "inputs": ["datadog-agent-source"], "processors": [{"enabled": true, "id": "spike-protection-processor", "include": "*", "type": "spike_protection", "name": "MySpikeProtection", "spike_action": "drop", "spike_threshold": 5, "minimal_threshold": 107374182400}]}], "sources": [{"id": "datadog-agent-source", "type": "datadog_agent"}]}, "name": "Pipeline with Spike Protection"}, "type": "pipelines"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "errors" has length 0

  @team:ddoghq/observability-pipelines
  Scenario: Validate an observability pipeline with spike protection processor threshold overrides returns "OK" response
    Given new "ValidatePipeline" request
    And body with value {"data": {"attributes": {"config": {"destinations": [{"id": "datadog-logs-destination", "inputs": ["my-processor-group"], "type": "datadog_logs"}], "processor_groups": [{"enabled": true, "id": "my-processor-group", "include": "service:my-service", "inputs": ["datadog-agent-source"], "processors": [{"enabled": true, "id": "spike-protection-processor", "include": "*", "type": "spike_protection", "name": "MyPartitionedSpikeProtection", "spike_action": "no_action", "partition_fields": ["service"], "action_when_missing_partitions": "default_bucket", "minimal_threshold_overrides": [{"fields": [{"name": "service", "value": "checkout"}], "minimal_threshold": {"type": "threshold", "bytes": 53687091200}}, {"fields": [{"name": "service", "value": "payments"}], "minimal_threshold": {"type": "always_keep"}}]}]}], "sources": [{"id": "datadog-agent-source", "type": "datadog_agent"}]}, "name": "Pipeline with Spike Protection Threshold Overrides"}, "type": "pipelines"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "errors" has length 0

  @team:ddoghq/observability-pipelines
  Scenario: Validate an observability pipeline with websocket source bearer auth returns "OK" response
    Given new "ValidatePipeline" request
    And body with value {"data": {"attributes": {"config": {"destinations": [{"id": "datadog-logs-destination", "inputs": ["my-processor-group"], "type": "datadog_logs"}], "processor_groups": [{"enabled": true, "id": "my-processor-group", "include": "service:my-service", "inputs": ["websocket-source"], "processors": [{"enabled": true, "id": "filter-processor", "include": "status:error", "type": "filter"}]}], "sources": [{"id": "websocket-source", "type": "websocket", "decoding": "json", "auth_strategy": "bearer", "token_key": "WS_BEARER_TOKEN", "uri_key": "WS_URI", "tls": {"mode": "enabled"}}]}, "name": "Pipeline with WebSocket Source"}, "type": "pipelines"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "errors" has length 0
