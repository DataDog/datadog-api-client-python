@endpoint(metrics) @endpoint(metrics-v2)
Feature: Metrics
  The metrics endpoint allows you to:  - Post metrics data so it can be
  graphed on Datadog’s dashboards - Query metrics from any time period
  (timeseries and scalar) - Modify tag configurations for metrics - View
  tags and volumes for metrics  **Note**: A graph can only contain a set
  number of points and as the timeframe over which a metric is viewed
  increases, aggregation between points occurs to stay below that set
  number.  The Post, Patch, and Delete `manage_tags` API methods can only be
  performed by a user who has the `Manage Tags for Metrics` permission.  See
  the [Metrics page](https://docs.datadoghq.com/metrics/) for more
  information.

  Background:
    Given a valid "apiKeyAuth" key in the system
    And an instance of "Metrics" API

  @team:ddoghq/metrics-experience
  Scenario: Create a derived metric returns "Bad Request" response
    Given a valid "appKeyAuth" key in the system
    And new "CreateDerivedMetric" request
    And body with value {"data": {"attributes": {"definition": {"formula": "a", "queries": [{"data_source": "metrics", "name": "a", "query": "avg:system.cpu.user{*}"}]}}, "id": "1invalid.metric", "type": "derived_metrics"}}
    When the request is sent
    Then the response status is 400 Bad Request
    And the response "errors" has length 1

  @team:ddoghq/metrics-experience
  Scenario: Create a derived metric returns "Conflict" response
    Given a valid "appKeyAuth" key in the system
    And there is a valid "derived_metric" in the system
    And new "CreateDerivedMetric" request
    And body with value {"data": {"attributes": {"definition": {"formula": "a", "queries": [{"data_source": "metrics", "name": "a", "query": "avg:system.cpu.user{*}"}]}}, "id": "{{ derived_metric.data.id }}", "type": "derived_metrics"}}
    When the request is sent
    Then the response status is 409 Conflict
    And the response "errors" has length 1

  @team:ddoghq/metrics-experience
  Scenario: Create a derived metric returns "Created" response
    Given a valid "appKeyAuth" key in the system
    And new "CreateDerivedMetric" request
    And body with value {"data": {"attributes": {"definition": {"formula": "a", "queries": [{"data_source": "metrics", "name": "a", "query": "avg:system.cpu.user{*}"}]}}, "id": "test.derived.{{ unique_lower_alnum }}", "type": "derived_metrics"}}
    When the request is sent
    Then the response status is 201 Created
    And the response "data.id" is equal to "test.derived.{{ unique_lower_alnum }}"
    And the response "data.type" is equal to "derived_metrics"
    And the response "data.attributes.definition.formula" is equal to "a"

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Create a tag configuration returns "Bad Request" response
    Given a valid "appKeyAuth" key in the system
    And new "CreateTagConfiguration" request
    And request contains "metric_name" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"include_percentiles": false, "metric_type": "distribution", "tags": ["app", "datacenter"]}, "id": "http.endpoint.request", "type": "manage_tags"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Create a tag configuration returns "Conflict" response
    Given a valid "appKeyAuth" key in the system
    And new "CreateTagConfiguration" request
    And request contains "metric_name" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"include_percentiles": false, "metric_type": "distribution", "tags": ["app", "datacenter"]}, "id": "http.endpoint.request", "type": "manage_tags"}}
    When the request is sent
    Then the response status is 409 Conflict

  @replay-only @skip-validation @team:ddoghq/metrics-experience
  Scenario: Create a tag configuration returns "Created" response
    Given a valid "appKeyAuth" key in the system
    And new "CreateTagConfiguration" request
    And there is a valid "metric" in the system
    And request contains "metric_name" parameter with value "{{ unique_alnum }}"
    And body with value {"data": {"type": "manage_tags", "id": "{{ unique_alnum }}", "attributes": {"tags": ["app","datacenter"], "metric_type": "gauge"}}}
    When the request is sent
    Then the response status is 201 Created

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Create a tag indexing rule exemption returns "Bad Request" response
    Given a valid "appKeyAuth" key in the system
    And operation "CreateTagIndexingRuleExemption" enabled
    And new "CreateTagIndexingRuleExemption" request
    And request contains "metric_name" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"reason": "This metric has a pre-existing tag configuration."}, "type": "tag_indexing_rule_exemptions"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Create a tag indexing rule exemption returns "Created" response
    Given a valid "appKeyAuth" key in the system
    And operation "CreateTagIndexingRuleExemption" enabled
    And new "CreateTagIndexingRuleExemption" request
    And request contains "metric_name" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"reason": "This metric has a pre-existing tag configuration."}, "type": "tag_indexing_rule_exemptions"}}
    When the request is sent
    Then the response status is 201 Created

  @team:ddoghq/metrics-experience
  Scenario: Create a tag indexing rule returns "Bad Request" response
    Given a valid "appKeyAuth" key in the system
    And new "CreateTagIndexingRule" request
    And body with value {"data": {"type": "tag_indexing_rules", "attributes": {"name": "test", "metric_name_matches": ["dd.test.*"], "options": {"version": 99, "data": {"override_previous_rules": false, "manage_preexisting_metrics": true}}}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/metrics-experience
  Scenario: Create a tag indexing rule returns "Created" response
    Given a valid "appKeyAuth" key in the system
    And new "CreateTagIndexingRule" request
    And body with value {"data": {"attributes": {"exclude_tags_mode": false, "ignored_metric_name_matches": [], "metric_name_matches": ["dd.test.*"], "name": "my-indexing-rule", "options": {"data": {"dynamic_tags": {}, "manage_preexisting_metrics": true, "metric_match": {"queried_window_seconds": 3600}, "override_previous_rules": false}, "version": 1}, "tags": ["env", "service"]}, "type": "tag_indexing_rules"}}
    When the request is sent
    Then the response status is 201 Created

  @team:ddoghq/metrics-experience
  Scenario: Create a tag indexing rule with exclude-mode tag usage fields returns "Created" response
    Given a valid "appKeyAuth" key in the system
    And new "CreateTagIndexingRule" request
    And body with value {"data": {"attributes": {"exclude_tags_mode": true, "ignored_metric_name_matches": [], "metric_name_matches": ["dd.test.*"], "name": "my-indexing-rule", "options": {"data": {"dynamic_tags": {"exclude_not_queried_window_seconds": 3600, "exclude_not_used_in_assets": true}, "manage_preexisting_metrics": true, "override_previous_rules": false}, "version": 1}, "tags": ["env", "service"]}, "type": "tag_indexing_rules"}}
    When the request is sent
    Then the response status is 201 Created

  @team:ddoghq/metrics-experience
  Scenario: Create a tag indexing rule with exclude_not_queried_window_seconds and exclude_tags_mode false returns "Bad Request" response
    Given a valid "appKeyAuth" key in the system
    And new "CreateTagIndexingRule" request
    And body with value {"data": {"attributes": {"exclude_tags_mode": false, "ignored_metric_name_matches": [], "metric_name_matches": ["dd.test.*"], "name": "my-indexing-rule", "options": {"data": {"dynamic_tags": {"exclude_not_queried_window_seconds": 3600}, "manage_preexisting_metrics": true, "override_previous_rules": false}, "version": 1}, "tags": ["env", "service"]}, "type": "tag_indexing_rules"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @skip @team:ddoghq/metrics-experience
  Scenario: Create a tag indexing rule with exclude_not_queried_window_seconds over the maximum returns "Bad Request" response
    Given a valid "appKeyAuth" key in the system
    And new "CreateTagIndexingRule" request
    And body with value {"data": {"attributes": {"exclude_tags_mode": true, "ignored_metric_name_matches": [], "metric_name_matches": ["dd.test.*"], "name": "my-indexing-rule", "options": {"data": {"dynamic_tags": {"exclude_not_queried_window_seconds": 7776001}, "manage_preexisting_metrics": true, "override_previous_rules": false}, "version": 1}, "tags": ["env", "service"]}, "type": "tag_indexing_rules"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/metrics-experience
  Scenario: Create a tag indexing rule with exclude_not_used_in_assets and exclude_tags_mode false returns "Bad Request" response
    Given a valid "appKeyAuth" key in the system
    And new "CreateTagIndexingRule" request
    And body with value {"data": {"attributes": {"exclude_tags_mode": false, "ignored_metric_name_matches": [], "metric_name_matches": ["dd.test.*"], "name": "my-indexing-rule", "options": {"data": {"dynamic_tags": {"exclude_not_used_in_assets": true}, "manage_preexisting_metrics": true, "override_previous_rules": false}, "version": 1}, "tags": ["env", "service"]}, "type": "tag_indexing_rules"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/metrics-experience
  Scenario: Delete a derived metric returns "Bad Request" response
    Given a valid "appKeyAuth" key in the system
    And new "DeleteDerivedMetric" request
    And request contains "metric_name" parameter with value "1invalid.metric"
    When the request is sent
    Then the response status is 400 Bad Request
    And the response "errors" has length 1

  @team:ddoghq/metrics-experience
  Scenario: Delete a derived metric returns "No Content" response
    Given a valid "appKeyAuth" key in the system
    And there is a valid "derived_metric" in the system
    And new "DeleteDerivedMetric" request
    And request contains "metric_name" parameter from "derived_metric.data.id"
    When the request is sent
    Then the response status is 204 No Content

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Delete a historical metrics configuration returns "Bad Request" response
    Given a valid "appKeyAuth" key in the system
    And new "DeleteHistoricalMetricsConfiguration" request
    And request contains "metric_name" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Delete a historical metrics configuration returns "No Content" response
    Given a valid "appKeyAuth" key in the system
    And new "DeleteHistoricalMetricsConfiguration" request
    And request contains "metric_name" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 204 No Content

  @replay-only @skip-validation @team:ddoghq/metrics-experience
  Scenario: Delete a tag configuration returns "No Content" response
    Given there is a valid "metric" in the system
    And there is a valid "metric_tag_configuration" in the system
    And a valid "appKeyAuth" key in the system
    And new "DeleteTagConfiguration" request
    And request contains "metric_name" parameter with value "{{ unique_alnum }}"
    When the request is sent
    Then the response status is 204 No Content

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Delete a tag configuration returns "Not found" response
    Given a valid "appKeyAuth" key in the system
    And new "DeleteTagConfiguration" request
    And request contains "metric_name" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not found

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Delete a tag indexing rule exemption returns "Bad Request" response
    Given a valid "appKeyAuth" key in the system
    And operation "DeleteTagIndexingRuleExemption" enabled
    And new "DeleteTagIndexingRuleExemption" request
    And request contains "metric_name" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Delete a tag indexing rule exemption returns "No Content" response
    Given a valid "appKeyAuth" key in the system
    And operation "DeleteTagIndexingRuleExemption" enabled
    And new "DeleteTagIndexingRuleExemption" request
    And request contains "metric_name" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 204 No Content

  @team:ddoghq/metrics-experience
  Scenario: Delete a tag indexing rule returns "Bad Request" response
    Given a valid "appKeyAuth" key in the system
    And new "DeleteTagIndexingRule" request
    And request contains "id" parameter with value "not-a-valid-uuid"
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/metrics-experience
  Scenario: Delete a tag indexing rule returns "No Content" response
    Given a valid "appKeyAuth" key in the system
    And there is a valid "tag_indexing_rule" in the system
    And new "DeleteTagIndexingRule" request
    And request contains "id" parameter from "tag_indexing_rule.data.id"
    When the request is sent
    Then the response status is 204 No Content

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Disable percentile aggregations returns "Bad Request" response
    Given a valid "appKeyAuth" key in the system
    And new "DeleteMetricPercentileAggregations" request
    And request contains "metric_name" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Disable percentile aggregations returns "No Content" response
    Given a valid "appKeyAuth" key in the system
    And new "DeleteMetricPercentileAggregations" request
    And request contains "metric_name" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 204 No Content

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Enable historical metrics ingestion returns "Bad Request" response
    Given a valid "appKeyAuth" key in the system
    And new "CreateHistoricalMetricsConfiguration" request
    And body with value {"data": {"id": "dd.test.metric", "type": "historical_metrics_configurations"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Enable historical metrics ingestion returns "Created" response
    Given a valid "appKeyAuth" key in the system
    And new "CreateHistoricalMetricsConfiguration" request
    And body with value {"data": {"id": "dd.test.metric", "type": "historical_metrics_configurations"}}
    When the request is sent
    Then the response status is 201 Created

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Enable historical metrics ingestion returns "Not Found" response
    Given a valid "appKeyAuth" key in the system
    And new "CreateHistoricalMetricsConfiguration" request
    And body with value {"data": {"id": "dd.test.metric", "type": "historical_metrics_configurations"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Enable historical metrics ingestion returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "CreateHistoricalMetricsConfiguration" request
    And body with value {"data": {"id": "dd.test.metric", "type": "historical_metrics_configurations"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Enable historical metrics ingestion returns "Unprocessable Entity" response
    Given a valid "appKeyAuth" key in the system
    And new "CreateHistoricalMetricsConfiguration" request
    And body with value {"data": {"id": "dd.test.metric", "type": "historical_metrics_configurations"}}
    When the request is sent
    Then the response status is 422 Unprocessable Entity

  @team:ddoghq/metrics-experience
  Scenario: Get a derived metric returns "Bad Request" response
    Given a valid "appKeyAuth" key in the system
    And new "GetDerivedMetric" request
    And request contains "metric_name" parameter with value "1invalid.metric"
    When the request is sent
    Then the response status is 400 Bad Request
    And the response "errors" has length 1

  @team:ddoghq/metrics-experience
  Scenario: Get a derived metric returns "Not Found" response
    Given a valid "appKeyAuth" key in the system
    And new "GetDerivedMetric" request
    And request contains "metric_name" parameter with value "test.derived.missing.{{ unique_lower_alnum }}"
    When the request is sent
    Then the response status is 404 Not Found
    And the response "errors" has length 1

  @team:ddoghq/metrics-experience
  Scenario: Get a derived metric returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And there is a valid "derived_metric" in the system
    And new "GetDerivedMetric" request
    And request contains "metric_name" parameter from "derived_metric.data.id"
    When the request is sent
    Then the response status is 200 OK
    And the response "data.id" has the same value as "derived_metric.data.id"
    And the response "data.type" is equal to "derived_metrics"
    And the response "data.attributes.definition.formula" is equal to "a"

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Get a historical metrics configuration returns "Bad Request" response
    Given a valid "appKeyAuth" key in the system
    And new "GetHistoricalMetricsConfiguration" request
    And request contains "metric_name" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Get a historical metrics configuration returns "Not Found" response
    Given a valid "appKeyAuth" key in the system
    And new "GetHistoricalMetricsConfiguration" request
    And request contains "metric_name" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Get a historical metrics configuration returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "GetHistoricalMetricsConfiguration" request
    And request contains "metric_name" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @replay-only @skip-validation @team:ddoghq/metrics-experience @with-pagination
  Scenario: Get a list of metrics returns "Success" response with pagination
    Given a valid "appKeyAuth" key in the system
    And new "ListTagConfigurations" request
    And request contains "page[size]" parameter with value 2
    When the request with pagination is sent
    Then the response status is 200 Success
    And the response has 3 items

  @team:ddoghq/metrics-experience
  Scenario: Get a list of metrics with a tag filter returns "Success" response
    Given a valid "appKeyAuth" key in the system
    And new "ListTagConfigurations" request
    And request contains "filter[tags]" parameter with value "{{ unique_alnum }}"
    When the request is sent
    Then the response status is 200 Success
    And the response "data" has length 0

  @replay-only @team:ddoghq/metrics-experience
  Scenario: Get a list of metrics with configured filter returns "Success" response
    Given a valid "appKeyAuth" key in the system
    And new "ListTagConfigurations" request
    And request contains "filter[configured]" parameter with value true
    When the request is sent
    Then the response status is 200 Success
    And the response "data[0].type" is equal to "manage_tags"

  @team:ddoghq/metrics-experience
  Scenario: Get a list of metrics with is_custom filter returns "Success" response
    Given a valid "appKeyAuth" key in the system
    And new "ListTagConfigurations" request
    And request contains "filter[is_custom]" parameter with value true
    And request contains "page[size]" parameter with value 1
    When the request is sent
    Then the response status is 200 Success

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Get a tag indexing rule exemption returns "Bad Request" response
    Given a valid "appKeyAuth" key in the system
    And operation "GetTagIndexingRuleExemption" enabled
    And new "GetTagIndexingRuleExemption" request
    And request contains "metric_name" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Get a tag indexing rule exemption returns "Not Found" response
    Given a valid "appKeyAuth" key in the system
    And operation "GetTagIndexingRuleExemption" enabled
    And new "GetTagIndexingRuleExemption" request
    And request contains "metric_name" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Get a tag indexing rule exemption returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And operation "GetTagIndexingRuleExemption" enabled
    And new "GetTagIndexingRuleExemption" request
    And request contains "metric_name" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @team:ddoghq/metrics-experience
  Scenario: Get a tag indexing rule returns "Bad Request" response
    Given a valid "appKeyAuth" key in the system
    And new "GetTagIndexingRule" request
    And request contains "id" parameter with value "not-a-valid-uuid"
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/metrics-experience
  Scenario: Get a tag indexing rule returns "Not Found" response
    Given a valid "appKeyAuth" key in the system
    And new "GetTagIndexingRule" request
    And request contains "id" parameter with value "00000000-0000-0000-0000-000000000000"
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/metrics-experience
  Scenario: Get a tag indexing rule returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And there is a valid "tag_indexing_rule" in the system
    And new "GetTagIndexingRule" request
    And request contains "id" parameter from "tag_indexing_rule.data.id"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Get percentile aggregations returns "Bad Request" response
    Given a valid "appKeyAuth" key in the system
    And new "GetMetricPercentileAggregations" request
    And request contains "metric_name" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Get percentile aggregations returns "Not Found" response
    Given a valid "appKeyAuth" key in the system
    And new "GetMetricPercentileAggregations" request
    And request contains "metric_name" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Get percentile aggregations returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "GetMetricPercentileAggregations" request
    And request contains "metric_name" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Get tag key cardinality details returns "Bad Request" response
    Given a valid "appKeyAuth" key in the system
    And new "GetMetricTagCardinalityDetails" request
    And request contains "metric_name" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Get tag key cardinality details returns "Not Found" response
    Given a valid "appKeyAuth" key in the system
    And new "GetMetricTagCardinalityDetails" request
    And request contains "metric_name" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Get tag key cardinality details returns "Success" response
    Given a valid "appKeyAuth" key in the system
    And new "GetMetricTagCardinalityDetails" request
    And request contains "metric_name" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 Success

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: List active tags and aggregations returns "Bad Request" response
    Given a valid "appKeyAuth" key in the system
    And new "ListActiveMetricConfigurations" request
    And request contains "metric_name" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: List active tags and aggregations returns "Not Found" response
    Given a valid "appKeyAuth" key in the system
    And new "ListActiveMetricConfigurations" request
    And request contains "metric_name" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @skip-validation @team:ddoghq/metrics-experience
  Scenario: List active tags and aggregations returns "Success" response
    Given a valid "appKeyAuth" key in the system
    And there is a valid "metric_static" in the system
    And new "ListActiveMetricConfigurations" request
    And request contains "metric_name" parameter with value "static_test_metric_donotdelete"
    When the request is sent
    Then the response status is 200 Success
    And the response "data.type" is equal to "actively_queried_configurations"
    And the response "data.id" is equal to "static_test_metric_donotdelete"

  @team:ddoghq/metrics-experience
  Scenario: List all metrics with volumes and query activity for metrics not queried in the last 30 days returns "Success" response
    Given a valid "appKeyAuth" key in the system
    And new "ListTagConfigurations" request
    And request contains "filter[queried]" parameter with value false
    And request contains "include" parameter with value "metric_volumes"
    And request contains "page[size]" parameter with value 100
    When the request is sent
    Then the response status is 200 Success

  @team:ddoghq/metrics-experience
  Scenario: List all metrics with volumes and query activity for metrics without a tag configuration returns "Success" response
    Given a valid "appKeyAuth" key in the system
    And new "ListTagConfigurations" request
    And request contains "filter[configured]" parameter with value false
    And request contains "page[size]" parameter with value 100
    When the request is sent
    Then the response status is 200 Success

  @team:ddoghq/metrics-experience
  Scenario: List all metrics with volumes and query activity for top metrics by indexed volume returns "Success" response
    Given a valid "appKeyAuth" key in the system
    And new "ListTagConfigurations" request
    And request contains "include" parameter with value "metric_volumes"
    And request contains "sort" parameter with value "-metric_volumes.indexed_volume"
    And request contains "page[size]" parameter with value 20
    When the request is sent
    Then the response status is 200 Success

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: List all metrics with volumes and query activity returns "Bad Request" response
    Given a valid "appKeyAuth" key in the system
    And new "ListTagConfigurations" request
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: List all metrics with volumes and query activity returns "Gone" response
    Given a valid "appKeyAuth" key in the system
    And new "ListTagConfigurations" request
    When the request is sent
    Then the response status is 410 Gone

  @skip @team:ddoghq/metrics-experience
  Scenario: List all metrics with volumes and query activity returns "Success" response
    Given a valid "appKeyAuth" key in the system
    And there is a valid "metric_tag_configuration" in the system
    And new "ListTagConfigurations" request
    And request contains "page[size]" parameter with value 100
    When the request is sent
    Then the response status is 200 Success

  @generated @skip @team:ddoghq/metrics-experience @with-pagination
  Scenario: List all metrics with volumes and query activity returns "Success" response with pagination
    Given a valid "appKeyAuth" key in the system
    And new "ListTagConfigurations" request
    When the request with pagination is sent
    Then the response status is 200 Success

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: List distinct metric volumes by metric name returns "Bad Request" response
    Given a valid "appKeyAuth" key in the system
    And new "ListVolumesByMetricName" request
    And request contains "metric_name" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: List distinct metric volumes by metric name returns "Not Found" response
    Given a valid "appKeyAuth" key in the system
    And new "ListVolumesByMetricName" request
    And request contains "metric_name" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @skip-validation @team:ddoghq/metrics-experience
  Scenario: List distinct metric volumes by metric name returns "Success" response
    Given a valid "appKeyAuth" key in the system
    And there is a valid "metric_static" in the system
    And new "ListVolumesByMetricName" request
    And request contains "metric_name" parameter with value "static_test_metric_donotdelete"
    When the request is sent
    Then the response status is 200 Success
    And the response "data.type" is equal to "metric_volumes"
    And the response "data.id" is equal to "static_test_metric_donotdelete"

  @skip @team:ddoghq/metrics-experience
  Scenario: List metadata for multiple metrics returns "Bad Request" response
    Given a valid "appKeyAuth" key in the system
    And operation "ListMetricMetadata" enabled
    And new "ListMetricMetadata" request
    And request contains "filter[metric_name]" parameter with value ""
    When the request is sent
    Then the response status is 400 Bad Request

  @skip @team:ddoghq/metrics-experience
  Scenario: List metadata for multiple metrics returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And there is a valid "metric_static" in the system
    And operation "ListMetricMetadata" enabled
    And new "ListMetricMetadata" request
    And request contains "filter[metric_name]" parameter with value "static_test_metric_donotdelete,static_test_metric_donotdelete,not.a.real.metric.{{ unique_lower_alnum }}"
    When the request is sent
    Then the response status is 200 OK
    And the response "data" has length 1
    And the response "data[0].type" is equal to "metric_metadata"
    And the response "data[0].id" is equal to "static_test_metric_donotdelete"

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: List tag configuration by name returns "No tag configuration exists for the metric" response
    Given a valid "appKeyAuth" key in the system
    And new "ListTagConfigurationByName" request
    And request contains "metric_name" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 No tag configuration exists for the metric

  @replay-only @skip-validation @team:ddoghq/metrics-experience
  Scenario: List tag configuration by name returns "Success" response
    Given a valid "appKeyAuth" key in the system
    And there is a valid "metric" in the system
    And there is a valid "metric_tag_configuration" in the system
    And new "ListTagConfigurationByName" request
    And request contains "metric_name" parameter from "metric_tag_configuration.data.id"
    When the request is sent
    Then the response status is 200 Success
    And the response "data.id" has the same value as "metric_tag_configuration.data.id"

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: List tag indexing rule exemptions returns "Bad Request" response
    Given a valid "appKeyAuth" key in the system
    And operation "ListTagIndexingRuleExemptions" enabled
    And new "ListTagIndexingRuleExemptions" request
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: List tag indexing rule exemptions returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And operation "ListTagIndexingRuleExemptions" enabled
    And new "ListTagIndexingRuleExemptions" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/metrics-experience @with-pagination
  Scenario: List tag indexing rule exemptions returns "OK" response with pagination
    Given a valid "appKeyAuth" key in the system
    And operation "ListTagIndexingRuleExemptions" enabled
    And new "ListTagIndexingRuleExemptions" request
    When the request with pagination is sent
    Then the response status is 200 OK

  @team:ddoghq/metrics-experience
  Scenario: List tag indexing rules for a metric returns "Bad Request" response
    Given a valid "appKeyAuth" key in the system
    And new "ListTagIndexingRulesForMetric" request
    And request contains "metric_name" parameter with value "1invalid"
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/metrics-experience
  Scenario: List tag indexing rules for a metric returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "ListTagIndexingRulesForMetric" request
    And request contains "metric_name" parameter with value "{{ unique_alnum }}"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: List tag indexing rules returns "Bad Request" response
    Given a valid "appKeyAuth" key in the system
    And new "ListTagIndexingRules" request
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/metrics-experience
  Scenario: List tag indexing rules returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "ListTagIndexingRules" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: List tags by metric name returns "Bad Request" response
    Given a valid "appKeyAuth" key in the system
    And new "ListTagsByMetricName" request
    And request contains "metric_name" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: List tags by metric name returns "Not Found" response
    Given a valid "appKeyAuth" key in the system
    And new "ListTagsByMetricName" request
    And request contains "metric_name" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @replay-only @skip-validation @team:ddoghq/metrics-experience
  Scenario: List tags by metric name returns "Success" response
    Given a valid "appKeyAuth" key in the system
    And there is a valid "metric" in the system
    And there is a valid "metric_tag_configuration" in the system
    And new "ListTagsByMetricName" request
    And request contains "metric_name" parameter from "metric_tag_configuration.data.id"
    When the request is sent
    Then the response status is 200 Success
    And the response "data.id" has the same value as "metric_tag_configuration.data.id"

  @generated @skip @team:ddoghq/timeseries-query
  Scenario: Query scalar data across multiple products returns "Bad Request" response
    Given a valid "appKeyAuth" key in the system
    And new "QueryScalarData" request
    And body with value {"data": {"attributes": {"formulas": [{"formula": "a+b", "limit": {"count": 10, "order": "desc"}}], "from": 1568899800000, "queries": [{"aggregator": "avg", "data_source": "metrics", "name": "a", "query": "avg:system.cpu.user{*} by {env}"}, {"aggregator": "avg", "data_source": "metrics", "name": "b", "query": "avg:system.cpu.system{*} by {env}"}], "to": 1568923200000}, "type": "scalar_request"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/timeseries-query
  Scenario: Query scalar data across multiple products returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "QueryScalarData" request
    And body with value {"data": {"attributes": {"formulas": [{"formula": "a+b", "limit": {"count": 10, "order": "desc"}}], "from": 1568899800000, "queries": [{"aggregator": "avg", "data_source": "metrics", "name": "a", "query": "avg:system.cpu.user{*} by {env}"}, {"aggregator": "avg", "data_source": "metrics", "name": "b", "query": "avg:system.cpu.system{*} by {env}"}], "to": 1568923200000}, "type": "scalar_request"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/timeseries-query
  Scenario: Query timeseries data across multiple products returns "Bad Request" response
    Given a valid "appKeyAuth" key in the system
    And new "QueryTimeseriesData" request
    And body with value {"data": {"attributes": {"formulas": [{"formula": "a+b", "limit": {"count": 10, "order": "desc"}}], "from": 1568899800000, "interval": 5000, "queries": [{"data_source": "metrics", "name": "a", "query": "avg:system.cpu.user{*} by {env}"}, {"data_source": "metrics", "name": "b", "query": "avg:system.cpu.system{*} by {env}"}], "to": 1568923200000}, "type": "timeseries_request"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/timeseries-query
  Scenario: Query timeseries data across multiple products returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "QueryTimeseriesData" request
    And body with value {"data": {"attributes": {"formulas": [{"formula": "a+b", "limit": {"count": 10, "order": "desc"}}], "from": 1568899800000, "interval": 5000, "queries": [{"data_source": "metrics", "name": "a", "query": "avg:system.cpu.user{*} by {env}"}, {"data_source": "metrics", "name": "b", "query": "avg:system.cpu.system{*} by {env}"}], "to": 1568923200000}, "type": "timeseries_request"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Related Assets to a Metric returns "API error response." response
    Given a valid "appKeyAuth" key in the system
    And new "ListMetricAssets" request
    And request contains "metric_name" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 API error response.

  @team:ddoghq/metrics-experience
  Scenario: Related Assets to a Metric returns "Success" response
    Given a valid "appKeyAuth" key in the system
    And new "ListMetricAssets" request
    And request contains "metric_name" parameter with value "system.cpu.user"
    When the request is sent
    Then the response status is 200 Success
    And the response "data.type" is equal to "metrics"
    And the response "data.id" is equal to "system.cpu.user"

  @team:ddoghq/metrics-experience
  Scenario: Reorder tag indexing rules returns "Bad Request" response
    Given a valid "appKeyAuth" key in the system
    And new "ReorderTagIndexingRules" request
    And body with value {"data": {"attributes": {"rule_ids": []}, "type": "tag_indexing_rules"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @skip-terraform-config @team:ddoghq/metrics-experience
  Scenario: Reorder tag indexing rules returns "No Content" response
    Given a valid "appKeyAuth" key in the system
    And there is a valid "tag_indexing_rule" in the system
    And new "ReorderTagIndexingRules" request
    And body with value {"data": {"attributes": {"rule_ids": ["{{ tag_indexing_rule.data.id }}"]}, "type": "tag_indexing_rules"}}
    When the request is sent
    Then the response status is 204 No Content

  @team:ddoghq/metrics-experience
  Scenario: Reorder tag indexing rules returns "Not Found" response
    Given a valid "appKeyAuth" key in the system
    And new "ReorderTagIndexingRules" request
    And body with value {"data": {"attributes": {"rule_ids": ["00000000-0000-0000-0000-000000000001", "00000000-0000-0000-0000-000000000002"]}, "type": "tag_indexing_rules"}}
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/timeseries-query
  Scenario: Scalar cross product query returns "Bad Request" response
    Given a valid "appKeyAuth" key in the system
    And new "QueryScalarData" request
    And body with value {"data": {"attributes": {"formulas": [{"formula": "a+b", "limit": {"count": 10, "order": "desc"}}], "from": 1568899800000, "queries": [{"aggregator": "avg", "data_source": "metrics", "query": "avg:system.cpu.user{*}", "name": "a"}], "to": 1568923200000}, "type": "scalar_request"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/timeseries-query
  Scenario: Scalar cross product query returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "QueryScalarData" request
    And body with value {"data": {"attributes": {"formulas": [{"formula": "a", "limit": {"count": 10, "order": "desc"}}], "from": {{ timestamp('now - 1h') }}000, "queries": [{"aggregator": "avg", "data_source": "metrics", "query": "avg:system.cpu.user{*}", "name": "a"}], "to": {{ timestamp('now') }}000}, "type": "scalar_request"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "scalar_response"
    And the response "data.attributes.columns[0].name" is equal to "a"

  @skip-validation @team:ddoghq/timeseries-query
  Scenario: Scalar cross product query with RUM data source returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "QueryScalarData" request
    And body with value {"data": {"attributes": {"formulas": [{"formula": "a", "limit": {"count": 10, "order": "desc"}}], "from": {{ timestamp('now - 1h') }}000, "queries": [{"data_source": "rum", "name": "a", "compute": {"aggregation": "count"}, "search": {"query": "*"}, "indexes": ["*"]}], "to": {{ timestamp('now') }}000}, "type": "scalar_request"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "scalar_response"

  @skip-validation @team:ddoghq/timeseries-query
  Scenario: Scalar cross product query with apm_dependency_stats data source returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "QueryScalarData" request
    And body with value {"data": {"attributes": {"formulas": [{"formula": "a", "limit": {"count": 10, "order": "desc"}}], "from": {{ timestamp('now - 1h') }}000, "queries": [{"data_source": "apm_dependency_stats", "name": "a", "env": "ci", "service": "cassandra", "stat": "avg_duration", "operation_name": "cassandra.query", "resource_name": "DELETE FROM monitor_history.monitor_state_change_history WHERE org_id = ? AND monitor_id IN ? AND group = ?", "primary_tag_name": "datacenter", "primary_tag_value": "edge-eu1.prod.dog"}], "to": {{ timestamp('now') }}000}, "type": "scalar_request"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "scalar_response"

  @skip-validation @team:ddoghq/timeseries-query
  Scenario: Scalar cross product query with apm_metrics data source and span_kind returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "QueryScalarData" request
    And body with value {"data": {"attributes": {"formulas": [{"formula": "a", "limit": {"count": 10, "order": "desc"}}], "from": {{ timestamp('now - 1h') }}000, "queries": [{"data_source": "apm_metrics", "name": "a", "stat": "hits", "service": "web-store", "query_filter": "env:prod", "span_kind": "server", "group_by": ["resource_name"]}], "to": {{ timestamp('now') }}000}, "type": "scalar_request"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "scalar_response"

  @skip-validation @team:ddoghq/timeseries-query
  Scenario: Scalar cross product query with apm_metrics data source returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "QueryScalarData" request
    And body with value {"data": {"attributes": {"formulas": [{"formula": "a", "limit": {"count": 10, "order": "desc"}}], "from": {{ timestamp('now - 1h') }}000, "queries": [{"data_source": "apm_metrics", "name": "a", "stat": "hits", "service": "web-store", "query_filter": "env:prod", "group_by": ["resource_name"]}], "to": {{ timestamp('now') }}000}, "type": "scalar_request"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "scalar_response"

  @skip-validation @team:ddoghq/timeseries-query
  Scenario: Scalar cross product query with apm_resource_stats data source returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "QueryScalarData" request
    And body with value {"data": {"attributes": {"formulas": [{"formula": "a", "limit": {"count": 10, "order": "desc"}}], "from": {{ timestamp('now - 1h') }}000, "queries": [{"data_source": "apm_resource_stats", "name": "a", "env": "staging", "service": "azure-bill-import", "stat": "hits", "operation_name": "cassandra.query", "group_by": ["resource_name"], "primary_tag_name": "datacenter", "primary_tag_value": "*"}], "to": {{ timestamp('now') }}000}, "type": "scalar_request"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "scalar_response"

  @skip-validation @team:ddoghq/timeseries-query
  Scenario: Scalar cross product query with audit data source returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "QueryScalarData" request
    And body with value {"data": {"attributes": {"formulas": [{"formula": "a", "limit": {"count": 10, "order": "desc"}}], "from": {{ timestamp('now - 1h') }}000, "queries": [{"data_source": "audit", "name": "a", "compute": {"aggregation": "count"}, "search": {"query": "*"}, "indexes": ["*"]}], "to": {{ timestamp('now') }}000}, "type": "scalar_request"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "scalar_response"

  @skip-validation @team:ddoghq/timeseries-query
  Scenario: Scalar cross product query with ci_pipelines data source returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "QueryScalarData" request
    And body with value {"data": {"attributes": {"formulas": [{"formula": "a", "limit": {"count": 10, "order": "desc"}}], "from": {{ timestamp('now - 1h') }}000, "queries": [{"data_source": "ci_pipelines", "name": "a", "compute": {"aggregation": "count"}, "search": {"query": "*"}, "indexes": ["*"]}], "to": {{ timestamp('now') }}000}, "type": "scalar_request"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "scalar_response"

  @skip-validation @team:ddoghq/timeseries-query
  Scenario: Scalar cross product query with ci_tests data source returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "QueryScalarData" request
    And body with value {"data": {"attributes": {"formulas": [{"formula": "a", "limit": {"count": 10, "order": "desc"}}], "from": {{ timestamp('now - 1h') }}000, "queries": [{"data_source": "ci_tests", "name": "a", "compute": {"aggregation": "count"}, "search": {"query": "*"}, "indexes": ["*"]}], "to": {{ timestamp('now') }}000}, "type": "scalar_request"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "scalar_response"

  @skip-validation @team:ddoghq/timeseries-query
  Scenario: Scalar cross product query with container data source returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "QueryScalarData" request
    And body with value {"data": {"attributes": {"formulas": [{"formula": "a", "limit": {"count": 10, "order": "desc"}}], "from": {{ timestamp('now - 1h') }}000, "queries": [{"data_source": "container", "name": "a", "metric": "process.stat.container.cpu.system_pct", "aggregator": "avg", "tag_filters": [], "limit": 10, "sort": "desc"}], "to": {{ timestamp('now') }}000}, "type": "scalar_request"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "scalar_response"

  @skip-validation @team:ddoghq/timeseries-query
  Scenario: Scalar cross product query with events data source returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "QueryScalarData" request
    And body with value {"data": {"attributes": {"formulas": [{"formula": "a", "limit": {"count": 10, "order": "desc"}}], "from": {{ timestamp('now - 1h') }}000, "queries": [{"data_source": "events", "name": "a", "compute": {"aggregation": "count"}, "search": {"query": "*"}, "indexes": ["*"]}], "to": {{ timestamp('now') }}000}, "type": "scalar_request"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "scalar_response"

  @skip-validation @team:ddoghq/timeseries-query
  Scenario: Scalar cross product query with logs data source returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "QueryScalarData" request
    And body with value {"data": {"attributes": {"formulas": [{"formula": "a", "limit": {"count": 10, "order": "desc"}}], "from": {{ timestamp('now - 1h') }}000, "queries": [{"data_source": "logs", "name": "a", "compute": {"aggregation": "count"}, "search": {"query": "*"}, "indexes": ["*"]}], "to": {{ timestamp('now') }}000}, "type": "scalar_request"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "scalar_response"

  @skip-validation @team:ddoghq/timeseries-query
  Scenario: Scalar cross product query with network data source returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "QueryScalarData" request
    And body with value {"data": {"attributes": {"formulas": [{"formula": "a", "limit": {"count": 10, "order": "desc"}}], "from": {{ timestamp('now - 1h') }}000, "queries": [{"data_source": "network", "name": "a", "compute": {"aggregation": "count"}, "search": {"query": "*"}, "indexes": ["*"]}], "to": {{ timestamp('now') }}000}, "type": "scalar_request"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "scalar_response"

  @skip-validation @team:ddoghq/timeseries-query
  Scenario: Scalar cross product query with on_call_events data source returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "QueryScalarData" request
    And body with value {"data": {"attributes": {"formulas": [{"formula": "a", "limit": {"count": 10, "order": "desc"}}], "from": {{ timestamp('now - 1h') }}000, "queries": [{"data_source": "on_call_events", "name": "a", "compute": {"aggregation": "count"}, "search": {"query": "*"}, "indexes": ["*"]}], "to": {{ timestamp('now') }}000}, "type": "scalar_request"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "scalar_response"

  @skip-validation @team:ddoghq/timeseries-query
  Scenario: Scalar cross product query with process data source returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "QueryScalarData" request
    And body with value {"data": {"attributes": {"formulas": [{"formula": "a", "limit": {"count": 10, "order": "desc"}}], "from": {{ timestamp('now - 1h') }}000, "queries": [{"data_source": "process", "name": "a", "metric": "process.stat.cpu.total_pct", "aggregator": "avg", "text_filter": "", "tag_filters": [], "limit": 10, "sort": "desc", "is_normalized_cpu": false}], "to": {{ timestamp('now') }}000}, "type": "scalar_request"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "scalar_response"

  @skip-validation @team:ddoghq/timeseries-query
  Scenario: Scalar cross product query with product_analytics data source returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "QueryScalarData" request
    And body with value {"data": {"attributes": {"formulas": [{"formula": "a", "limit": {"count": 10, "order": "desc"}}], "from": {{ timestamp('now - 1h') }}000, "queries": [{"data_source": "product_analytics", "name": "a", "compute": {"aggregation": "count"}, "search": {"query": "*"}, "indexes": ["*"]}], "to": {{ timestamp('now') }}000}, "type": "scalar_request"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "scalar_response"

  @skip-validation @team:ddoghq/timeseries-query
  Scenario: Scalar cross product query with profiles data source returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "QueryScalarData" request
    And body with value {"data": {"attributes": {"formulas": [{"formula": "a", "limit": {"count": 10, "order": "desc"}}], "from": {{ timestamp('now - 1h') }}000, "queries": [{"data_source": "profiles", "name": "a", "compute": {"aggregation": "count"}, "search": {"query": "*"}, "indexes": ["*"]}], "to": {{ timestamp('now') }}000}, "type": "scalar_request"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "scalar_response"

  @skip-validation @team:ddoghq/timeseries-query
  Scenario: Scalar cross product query with security_signals data source returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "QueryScalarData" request
    And body with value {"data": {"attributes": {"formulas": [{"formula": "a", "limit": {"count": 10, "order": "desc"}}], "from": {{ timestamp('now - 1h') }}000, "queries": [{"data_source": "security_signals", "name": "a", "compute": {"aggregation": "count"}, "search": {"query": "*"}, "indexes": ["*"]}], "to": {{ timestamp('now') }}000}, "type": "scalar_request"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "scalar_response"

  @skip-validation @team:ddoghq/timeseries-query
  Scenario: Scalar cross product query with slo data source returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "QueryScalarData" request
    And body with value {"data": {"attributes": {"formulas": [{"formula": "a", "limit": {"count": 10, "order": "desc"}}], "from": {{ timestamp('now - 1h') }}000, "queries": [{"data_source": "slo", "name": "a", "slo_id": "12345678910", "measure": "slo_status", "slo_query_type": "metric", "group_mode": "overall", "additional_query_filters": "*"}], "to": {{ timestamp('now') }}000}, "type": "scalar_request"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "scalar_response"

  @skip-validation @team:ddoghq/timeseries-query
  Scenario: Scalar cross product query with spans data source returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "QueryScalarData" request
    And body with value {"data": {"attributes": {"formulas": [{"formula": "a", "limit": {"count": 10, "order": "desc"}}], "from": {{ timestamp('now - 1h') }}000, "queries": [{"data_source": "spans", "name": "a", "compute": {"aggregation": "count"}, "search": {"query": "*"}, "indexes": ["*"]}], "to": {{ timestamp('now') }}000}, "type": "scalar_request"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "scalar_response"

  @generated @skip @team:ddoghq/metrics-intake
  Scenario: Submit metrics returns "Bad Request" response
    Given new "SubmitMetrics" request
    And body with value {"series": [{"metric": "system.load.1", "points": [{"timestamp": 1475317847, "value": 0.7}], "resources": [{"name": "dummyhost", "type": "host"}]}]}
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/metrics-intake
  Scenario: Submit metrics returns "Payload accepted" response
    Given new "SubmitMetrics" request
    And body with value {"series": [{"metric": "system.load.1", "type": 0, "points": [{"timestamp": {{ timestamp('now') }}, "value": 0.7}], "resources": [{"name": "dummyhost", "type": "host"}]}]}
    When the request is sent
    Then the response status is 202 Payload accepted
    And the response "errors" has length 0

  @generated @skip @team:ddoghq/metrics-intake
  Scenario: Submit metrics returns "Payload too large" response
    Given new "SubmitMetrics" request
    And body with value {"series": [{"metric": "system.load.1", "points": [{"timestamp": 1475317847, "value": 0.7}], "resources": [{"name": "dummyhost", "type": "host"}]}]}
    When the request is sent
    Then the response status is 413 Payload too large

  @generated @skip @team:ddoghq/metrics-intake
  Scenario: Submit metrics returns "Request timeout" response
    Given new "SubmitMetrics" request
    And body with value {"series": [{"metric": "system.load.1", "points": [{"timestamp": 1475317847, "value": 0.7}], "resources": [{"name": "dummyhost", "type": "host"}]}]}
    When the request is sent
    Then the response status is 408 Request timeout

  @integration-only @skip-terraform-config @skip-validation @team:ddoghq/metrics-intake
  Scenario: Submit metrics with compression returns "Payload accepted" response
    Given new "SubmitMetrics" request
    And body with value {"series": [{"metric": "system.load.1", "type": 0, "points": [{"timestamp": {{ timestamp('now') }}, "value": 0.7}]}]}
    And request contains "Content-Encoding" parameter with value "zstd1"
    When the request is sent
    Then the response status is 202 Payload accepted

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Tag Configuration Cardinality Estimator returns "API error response." response
    Given a valid "appKeyAuth" key in the system
    And new "EstimateMetricsOutputSeries" request
    And request contains "metric_name" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 API error response.

  @replay-only @team:ddoghq/metrics-experience
  Scenario: Tag Configuration Cardinality Estimator returns "Success" response
    Given new "EstimateMetricsOutputSeries" request
    And request contains "metric_name" parameter with value "system.cpu.idle"
    And request contains "filter[groups]" parameter with value "app,host"
    And request contains "filter[num_aggregations]" parameter with value 4
    When the request is sent
    Then the response status is 200 Success

  @skip @team:ddoghq/timeseries-query
  Scenario: Timeseries cross product query returns "Bad Request" response
    Given a valid "appKeyAuth" key in the system
    And new "QueryTimeseriesData" request
    And body with value {"data": {"attributes": {"formulas": [{"formula": "a+b", "limit": {"count": 10, "order": "desc"}}], "from": {{ timestamp('now - 1h') }}, "interval": 5000, "queries": [{"data_source": "metrics", "query": "avg:system.cpu.user{*}"}], "to": {{ timestamp('now') }}}, "type": "timeseries_rquest"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/timeseries-query
  Scenario: Timeseries cross product query returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "QueryTimeseriesData" request
    And body with value {"data": {"attributes": {"formulas": [{"formula": "a", "limit": {"count": 10, "order": "desc"}}], "from": {{ timestamp('now - 1h') }}000, "interval": 5000, "queries": [{"data_source": "metrics", "query": "avg:datadog.estimated_usage.metrics.custom{*}", "name": "a"}], "to": {{ timestamp('now') }}000}, "type": "timeseries_request"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "timeseries_response"

  @skip-validation @team:ddoghq/timeseries-query
  Scenario: Timeseries cross product query with RUM data source returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "QueryTimeseriesData" request
    And body with value {"data": {"attributes": {"formulas": [{"formula": "a", "limit": {"count": 10, "order": "desc"}}], "from": {{ timestamp('now - 1h') }}000, "interval": 5000, "queries": [{"data_source": "rum", "name": "a", "compute": {"aggregation": "count"}, "search": {"query": "*"}, "indexes": ["*"]}], "to": {{ timestamp('now') }}000}, "type": "timeseries_request"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "timeseries_response"

  @skip-validation @team:ddoghq/timeseries-query
  Scenario: Timeseries cross product query with apm_dependency_stats data source returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "QueryTimeseriesData" request
    And body with value {"data": {"attributes": {"formulas": [{"formula": "a", "limit": {"count": 10, "order": "desc"}}], "from": {{ timestamp('now - 1h') }}000, "interval": 5000, "queries": [{"data_source": "apm_dependency_stats", "name": "a", "env": "ci", "service": "cassandra", "stat": "avg_duration", "operation_name": "cassandra.query", "resource_name": "DELETE FROM monitor_history.monitor_state_change_history WHERE org_id = ? AND monitor_id IN ? AND group = ?", "primary_tag_name": "datacenter", "primary_tag_value": "edge-eu1.prod.dog"}], "to": {{ timestamp('now') }}000}, "type": "timeseries_request"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "timeseries_response"

  @skip-validation @team:ddoghq/timeseries-query
  Scenario: Timeseries cross product query with apm_metrics data source and span_kind returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "QueryTimeseriesData" request
    And body with value {"data": {"attributes": {"formulas": [{"formula": "a", "limit": {"count": 10, "order": "desc"}}], "from": {{ timestamp('now - 1h') }}000, "interval": 5000, "queries": [{"data_source": "apm_metrics", "name": "a", "stat": "hits", "service": "web-store", "query_filter": "env:prod", "span_kind": "server", "group_by": ["resource_name"]}], "to": {{ timestamp('now') }}000}, "type": "timeseries_request"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "timeseries_response"

  @skip-validation @team:ddoghq/timeseries-query
  Scenario: Timeseries cross product query with apm_metrics data source returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "QueryTimeseriesData" request
    And body with value {"data": {"attributes": {"formulas": [{"formula": "a", "limit": {"count": 10, "order": "desc"}}], "from": {{ timestamp('now - 1h') }}000, "interval": 5000, "queries": [{"data_source": "apm_metrics", "name": "a", "stat": "hits", "service": "web-store", "query_filter": "env:prod", "group_by": ["resource_name"]}], "to": {{ timestamp('now') }}000}, "type": "timeseries_request"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "timeseries_response"

  @skip-validation @team:ddoghq/timeseries-query
  Scenario: Timeseries cross product query with apm_resource_stats data source returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "QueryTimeseriesData" request
    And body with value {"data": {"attributes": {"formulas": [{"formula": "a", "limit": {"count": 10, "order": "desc"}}], "from": {{ timestamp('now - 1h') }}000, "interval": 5000, "queries": [{"data_source": "apm_resource_stats", "name": "a", "env": "staging", "service": "azure-bill-import", "stat": "hits", "operation_name": "cassandra.query", "group_by": ["resource_name"], "primary_tag_name": "datacenter", "primary_tag_value": "*"}], "to": {{ timestamp('now') }}000}, "type": "timeseries_request"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "timeseries_response"

  @skip-validation @team:ddoghq/timeseries-query
  Scenario: Timeseries cross product query with audit data source returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "QueryTimeseriesData" request
    And body with value {"data": {"attributes": {"formulas": [{"formula": "a", "limit": {"count": 10, "order": "desc"}}], "from": {{ timestamp('now - 1h') }}000, "interval": 5000, "queries": [{"data_source": "audit", "name": "a", "compute": {"aggregation": "count"}, "search": {"query": "*"}, "indexes": ["*"]}], "to": {{ timestamp('now') }}000}, "type": "timeseries_request"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "timeseries_response"

  @skip-validation @team:ddoghq/timeseries-query
  Scenario: Timeseries cross product query with ci_pipelines data source returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "QueryTimeseriesData" request
    And body with value {"data": {"attributes": {"formulas": [{"formula": "a", "limit": {"count": 10, "order": "desc"}}], "from": {{ timestamp('now - 1h') }}000, "interval": 5000, "queries": [{"data_source": "ci_pipelines", "name": "a", "compute": {"aggregation": "count"}, "search": {"query": "*"}, "indexes": ["*"]}], "to": {{ timestamp('now') }}000}, "type": "timeseries_request"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "timeseries_response"

  @skip-validation @team:ddoghq/timeseries-query
  Scenario: Timeseries cross product query with ci_tests data source returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "QueryTimeseriesData" request
    And body with value {"data": {"attributes": {"formulas": [{"formula": "a", "limit": {"count": 10, "order": "desc"}}], "from": {{ timestamp('now - 1h') }}000, "interval": 5000, "queries": [{"data_source": "ci_tests", "name": "a", "compute": {"aggregation": "count"}, "search": {"query": "*"}, "indexes": ["*"]}], "to": {{ timestamp('now') }}000}, "type": "timeseries_request"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "timeseries_response"

  @skip-validation @team:ddoghq/timeseries-query
  Scenario: Timeseries cross product query with container data source returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "QueryTimeseriesData" request
    And body with value {"data": {"attributes": {"formulas": [{"formula": "a", "limit": {"count": 10, "order": "desc"}}], "from": {{ timestamp('now - 1h') }}000, "interval": 5000, "queries": [{"data_source": "container", "name": "a", "metric": "process.stat.container.cpu.system_pct", "tag_filters": [], "limit": 10, "sort": "desc"}], "to": {{ timestamp('now') }}000}, "type": "timeseries_request"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "timeseries_response"

  @skip-validation @team:ddoghq/timeseries-query
  Scenario: Timeseries cross product query with events data source returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "QueryTimeseriesData" request
    And body with value {"data": {"attributes": {"formulas": [{"formula": "a", "limit": {"count": 10, "order": "desc"}}], "from": {{ timestamp('now - 1h') }}000, "interval": 5000, "queries": [{"data_source": "events", "name": "a", "compute": {"aggregation": "count"}, "search": {"query": "*"}, "indexes": ["*"]}], "to": {{ timestamp('now') }}000}, "type": "timeseries_request"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "timeseries_response"

  @skip-validation @team:ddoghq/timeseries-query
  Scenario: Timeseries cross product query with logs data source returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "QueryTimeseriesData" request
    And body with value {"data": {"attributes": {"formulas": [{"formula": "a", "limit": {"count": 10, "order": "desc"}}], "from": {{ timestamp('now - 1h') }}000, "interval": 5000, "queries": [{"data_source": "logs", "name": "a", "compute": {"aggregation": "count"}, "search": {"query": "*"}, "indexes": ["*"]}], "to": {{ timestamp('now') }}000}, "type": "timeseries_request"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "timeseries_response"

  @skip-validation @team:ddoghq/timeseries-query
  Scenario: Timeseries cross product query with network data source returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "QueryTimeseriesData" request
    And body with value {"data": {"attributes": {"formulas": [{"formula": "a", "limit": {"count": 10, "order": "desc"}}], "from": {{ timestamp('now - 1h') }}000, "interval": 5000, "queries": [{"data_source": "network", "name": "a", "compute": {"aggregation": "count"}, "search": {"query": "*"}, "indexes": ["*"]}], "to": {{ timestamp('now') }}000}, "type": "timeseries_request"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "timeseries_response"

  @skip-validation @team:ddoghq/timeseries-query
  Scenario: Timeseries cross product query with on_call_events data source returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "QueryTimeseriesData" request
    And body with value {"data": {"attributes": {"formulas": [{"formula": "a", "limit": {"count": 10, "order": "desc"}}], "from": {{ timestamp('now - 1h') }}000, "interval": 5000, "queries": [{"data_source": "on_call_events", "name": "a", "compute": {"aggregation": "count"}, "search": {"query": "*"}, "indexes": ["*"]}], "to": {{ timestamp('now') }}000}, "type": "timeseries_request"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "timeseries_response"

  @skip-validation @team:ddoghq/timeseries-query
  Scenario: Timeseries cross product query with process data source returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "QueryTimeseriesData" request
    And body with value {"data": {"attributes": {"formulas": [{"formula": "a", "limit": {"count": 10, "order": "desc"}}], "from": {{ timestamp('now - 1h') }}000, "interval": 5000, "queries": [{"data_source": "process", "name": "a", "metric": "process.stat.cpu.total_pct", "text_filter": "", "tag_filters": [], "limit": 10, "sort": "desc", "is_normalized_cpu": false}], "to": {{ timestamp('now') }}000}, "type": "timeseries_request"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "timeseries_response"

  @skip-validation @team:ddoghq/timeseries-query
  Scenario: Timeseries cross product query with product_analytics data source returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "QueryTimeseriesData" request
    And body with value {"data": {"attributes": {"formulas": [{"formula": "a", "limit": {"count": 10, "order": "desc"}}], "from": {{ timestamp('now - 1h') }}000, "interval": 5000, "queries": [{"data_source": "product_analytics", "name": "a", "compute": {"aggregation": "count"}, "search": {"query": "*"}, "indexes": ["*"]}], "to": {{ timestamp('now') }}000}, "type": "timeseries_request"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "timeseries_response"

  @skip-validation @team:ddoghq/timeseries-query
  Scenario: Timeseries cross product query with profiles data source returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "QueryTimeseriesData" request
    And body with value {"data": {"attributes": {"formulas": [{"formula": "a", "limit": {"count": 10, "order": "desc"}}], "from": {{ timestamp('now - 1h') }}000, "interval": 5000, "queries": [{"data_source": "profiles", "name": "a", "compute": {"aggregation": "count"}, "search": {"query": "*"}, "indexes": ["*"]}], "to": {{ timestamp('now') }}000}, "type": "timeseries_request"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "timeseries_response"

  @skip-validation @team:ddoghq/timeseries-query
  Scenario: Timeseries cross product query with security_signals data source returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "QueryTimeseriesData" request
    And body with value {"data": {"attributes": {"formulas": [{"formula": "a", "limit": {"count": 10, "order": "desc"}}], "from": {{ timestamp('now - 1h') }}000, "interval": 5000, "queries": [{"data_source": "security_signals", "name": "a", "compute": {"aggregation": "count"}, "search": {"query": "*"}, "indexes": ["*"]}], "to": {{ timestamp('now') }}000}, "type": "timeseries_request"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "timeseries_response"

  @skip-validation @team:ddoghq/timeseries-query
  Scenario: Timeseries cross product query with slo data source returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "QueryTimeseriesData" request
    And body with value {"data": {"attributes": {"formulas": [{"formula": "a", "limit": {"count": 10, "order": "desc"}}], "from": {{ timestamp('now - 1h') }}000, "interval": 5000, "queries": [{"data_source": "slo", "name": "a", "slo_id": "12345678910", "measure": "slo_status", "slo_query_type": "metric", "group_mode": "overall", "additional_query_filters": "*"}], "to": {{ timestamp('now') }}000}, "type": "timeseries_request"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "timeseries_response"

  @skip-validation @team:ddoghq/timeseries-query
  Scenario: Timeseries cross product query with spans data source returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "QueryTimeseriesData" request
    And body with value {"data": {"attributes": {"formulas": [{"formula": "a", "limit": {"count": 10, "order": "desc"}}], "from": {{ timestamp('now - 1h') }}000, "interval": 5000, "queries": [{"data_source": "spans", "name": "a", "compute": {"aggregation": "count"}, "search": {"query": "*"}, "indexes": ["*"]}], "to": {{ timestamp('now') }}000}, "type": "timeseries_request"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "timeseries_response"

  @team:ddoghq/metrics-experience
  Scenario: Update a derived metric returns "Bad Request" response
    Given a valid "appKeyAuth" key in the system
    And new "UpdateDerivedMetric" request
    And request contains "metric_name" parameter with value "test.derived.{{ unique_lower_alnum }}"
    And body with value {"data": {"attributes": {"definition": {"formula": "a", "queries": [{"data_source": "metrics", "name": "a", "query": "avg:system.cpu.user{*}"}]}}, "id": "test.derived.mismatch.{{ unique_lower_alnum }}", "type": "derived_metrics"}}
    When the request is sent
    Then the response status is 400 Bad Request
    And the response "errors" has length 1

  @team:ddoghq/metrics-experience
  Scenario: Update a derived metric returns "Not Found" response
    Given a valid "appKeyAuth" key in the system
    And new "UpdateDerivedMetric" request
    And request contains "metric_name" parameter with value "test.derived.missing.{{ unique_lower_alnum }}"
    And body with value {"data": {"attributes": {"definition": {"formula": "a", "queries": [{"data_source": "metrics", "name": "a", "query": "avg:system.cpu.user{*}"}]}}, "id": "test.derived.missing.{{ unique_lower_alnum }}", "type": "derived_metrics"}}
    When the request is sent
    Then the response status is 404 Not Found
    And the response "errors" has length 1

  @team:ddoghq/metrics-experience
  Scenario: Update a derived metric returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And there is a valid "derived_metric" in the system
    And new "UpdateDerivedMetric" request
    And request contains "metric_name" parameter from "derived_metric.data.id"
    And body with value {"data": {"attributes": {"definition": {"formula": "a * 2", "queries": [{"data_source": "metrics", "name": "a", "query": "avg:system.cpu.user{*}"}]}}, "id": "{{ derived_metric.data.id }}", "type": "derived_metrics"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.id" has the same value as "derived_metric.data.id"
    And the response "data.type" is equal to "derived_metrics"
    And the response "data.attributes.definition.formula" is equal to "a * 2"

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Update a tag configuration returns "Bad Request" response
    Given a valid "appKeyAuth" key in the system
    And new "UpdateTagConfiguration" request
    And request contains "metric_name" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"group_by": ["app", "datacenter"], "include_percentiles": false}, "id": "http.endpoint.request", "type": "manage_tags"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @replay-only @skip-validation @team:ddoghq/metrics-experience
  Scenario: Update a tag configuration returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And there is a valid "metric" in the system
    And there is a valid "metric_tag_configuration" in the system
    And new "UpdateTagConfiguration" request
    And request contains "metric_name" parameter from "metric_tag_configuration.data.id"
    And body with value {"data": {"type": "manage_tags", "id": "{{ metric_tag_configuration.data.id }}", "attributes": {"tags": ["app"]}}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.attributes.tags[0]" is equal to "app"

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Update a tag configuration returns "Unprocessable Entity" response
    Given a valid "appKeyAuth" key in the system
    And new "UpdateTagConfiguration" request
    And request contains "metric_name" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"group_by": ["app", "datacenter"], "include_percentiles": false}, "id": "http.endpoint.request", "type": "manage_tags"}}
    When the request is sent
    Then the response status is 422 Unprocessable Entity

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Update a tag indexing rule exemption returns "Bad Request" response
    Given a valid "appKeyAuth" key in the system
    And operation "UpdateTagIndexingRuleExemption" enabled
    And new "UpdateTagIndexingRuleExemption" request
    And request contains "metric_name" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"reason": "This metric must remain exempt because of its query requirements."}, "type": "tag_indexing_rule_exemptions"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Update a tag indexing rule exemption returns "Not Found" response
    Given a valid "appKeyAuth" key in the system
    And operation "UpdateTagIndexingRuleExemption" enabled
    And new "UpdateTagIndexingRuleExemption" request
    And request contains "metric_name" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"reason": "This metric must remain exempt because of its query requirements."}, "type": "tag_indexing_rule_exemptions"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Update a tag indexing rule exemption returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And operation "UpdateTagIndexingRuleExemption" enabled
    And new "UpdateTagIndexingRuleExemption" request
    And request contains "metric_name" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"reason": "This metric must remain exempt because of its query requirements."}, "type": "tag_indexing_rule_exemptions"}}
    When the request is sent
    Then the response status is 200 OK

  @skip @team:ddoghq/metrics-experience
  Scenario: Update a tag indexing rule exemption with only a legacy tag configuration returns "Not Found" response
    Given a valid "appKeyAuth" key in the system
    And operation "UpdateTagIndexingRuleExemption" enabled
    And there is a valid "metric" in the system
    And there is a valid "metric_tag_configuration" in the system
    And new "UpdateTagIndexingRuleExemption" request
    And request contains "metric_name" parameter from "metric_tag_configuration.data.id"
    And body with value {"data": {"attributes": {"reason": "This metric must remain exempt because of its query requirements."}, "type": "tag_indexing_rule_exemptions"}}
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/metrics-experience
  Scenario: Update a tag indexing rule returns "Bad Request" response
    Given a valid "appKeyAuth" key in the system
    And new "UpdateTagIndexingRule" request
    And request contains "id" parameter with value "not-a-valid-uuid"
    And body with value {"data": {"attributes": {"ignored_metric_name_matches": [], "metric_name_matches": ["dd.test.*"], "name": "my-indexing-rule", "options": {"data": {"dynamic_tags": {}, "manage_preexisting_metrics": true, "metric_match": {"queried_window_seconds": 3600}, "override_previous_rules": false}, "version": 1}, "rule_order": 2, "tags": ["env", "service"]}, "type": "tag_indexing_rules"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Update a tag indexing rule returns "Conflict" response
    Given a valid "appKeyAuth" key in the system
    And new "UpdateTagIndexingRule" request
    And request contains "id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"ignored_metric_name_matches": [], "metric_name_matches": ["dd.test.*"], "name": "my-indexing-rule", "options": {"data": {"dynamic_tags": {"exclude_not_queried_window_seconds": 3600, "exclude_not_used_in_assets": false}, "manage_preexisting_metrics": true, "metric_match": {"queried_window_seconds": 3600}, "override_previous_rules": false}, "version": 1}, "rule_order": 2, "tags": ["env", "service"]}, "type": "tag_indexing_rules"}}
    When the request is sent
    Then the response status is 409 Conflict

  @team:ddoghq/metrics-experience
  Scenario: Update a tag indexing rule returns "Not Found" response
    Given a valid "appKeyAuth" key in the system
    And new "UpdateTagIndexingRule" request
    And request contains "id" parameter with value "00000000-0000-0000-0000-000000000000"
    And body with value {"data": {"attributes": {"ignored_metric_name_matches": [], "metric_name_matches": ["dd.test.*"], "name": "my-indexing-rule", "options": {"data": {"dynamic_tags": {}, "manage_preexisting_metrics": true, "metric_match": {"queried_window_seconds": 3600}, "override_previous_rules": false}, "version": 1}, "rule_order": 2, "tags": ["env", "service"]}, "type": "tag_indexing_rules"}}
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/metrics-experience
  Scenario: Update a tag indexing rule returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And there is a valid "tag_indexing_rule" in the system
    And new "UpdateTagIndexingRule" request
    And request contains "id" parameter from "tag_indexing_rule.data.id"
    And body with value {"data": {"attributes": {"ignored_metric_name_matches": [], "metric_name_matches": ["dd.test.*"], "name": "my-indexing-rule", "options": {"data": {"dynamic_tags": {}, "manage_preexisting_metrics": true, "metric_match": {"queried_window_seconds": 3600}, "override_previous_rules": false}, "version": 1}, "tags": ["env", "service"]}, "type": "tag_indexing_rules"}}
    When the request is sent
    Then the response status is 200 OK

  @team:ddoghq/metrics-experience
  Scenario: Update a tag indexing rule with exclude-mode tag usage fields returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And there is a valid "tag_indexing_rule_exclude_mode" in the system
    And new "UpdateTagIndexingRule" request
    And request contains "id" parameter from "tag_indexing_rule_exclude_mode.data.id"
    And body with value {"data": {"attributes": {"exclude_tags_mode": true, "ignored_metric_name_matches": [], "metric_name_matches": ["dd.test.*"], "name": "my-indexing-rule", "options": {"data": {"dynamic_tags": {"exclude_not_queried_window_seconds": 7200, "exclude_not_used_in_assets": true}, "manage_preexisting_metrics": true, "override_previous_rules": false}, "version": 1}, "tags": ["env", "service"]}, "type": "tag_indexing_rules"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Update percentile aggregations returns "Bad Request" response
    Given a valid "appKeyAuth" key in the system
    And new "UpdateMetricPercentileAggregations" request
    And request contains "metric_name" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"enabled": true}, "type": "percentile_aggregations"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Update percentile aggregations returns "Not Found" response
    Given a valid "appKeyAuth" key in the system
    And new "UpdateMetricPercentileAggregations" request
    And request contains "metric_name" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"enabled": true}, "type": "percentile_aggregations"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Update percentile aggregations returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "UpdateMetricPercentileAggregations" request
    And request contains "metric_name" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"enabled": true}, "type": "percentile_aggregations"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Create a tag aggregation rule returns "Bad Request" response
    Given a valid "appKeyAuth" key in the system
    And operation "CreateTagAggregationRule" enabled
    And new "CreateTagAggregationRule" request
    And body with value {"data": {"type": "metric_tag_aggregation_rules", "attributes": {"rule_name": "my-rule", "metric_names": ["my.metric"]}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Create a tag aggregation rule returns "Created" response
    Given a valid "appKeyAuth" key in the system
    And operation "CreateTagAggregationRule" enabled
    And new "CreateTagAggregationRule" request
    And body with value {"data": {"type": "metric_tag_aggregation_rules", "attributes": {"rule_name": "my-rule", "metric_names": ["my.metric"]}}}
    When the request is sent
    Then the response status is 201 Created

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Delete a tag aggregation rule returns "Bad Request" response
    Given a valid "appKeyAuth" key in the system
    And operation "DeleteTagAggregationRule" enabled
    And new "DeleteTagAggregationRule" request
    And request contains "id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Delete a tag aggregation rule returns "No Content" response
    Given a valid "appKeyAuth" key in the system
    And operation "DeleteTagAggregationRule" enabled
    And new "DeleteTagAggregationRule" request
    And request contains "id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 204 No Content

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Delete a tag aggregation rule returns "Not Found" response
    Given a valid "appKeyAuth" key in the system
    And operation "DeleteTagAggregationRule" enabled
    And new "DeleteTagAggregationRule" request
    And request contains "id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Get a tag aggregation rule returns "Bad Request" response
    Given a valid "appKeyAuth" key in the system
    And operation "GetTagAggregationRule" enabled
    And new "GetTagAggregationRule" request
    And request contains "id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Get a tag aggregation rule returns "Not Found" response
    Given a valid "appKeyAuth" key in the system
    And operation "GetTagAggregationRule" enabled
    And new "GetTagAggregationRule" request
    And request contains "id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Get a tag aggregation rule returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And operation "GetTagAggregationRule" enabled
    And new "GetTagAggregationRule" request
    And request contains "id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: List metric tag aggregation estimates returns "Bad Request" response
    Given a valid "appKeyAuth" key in the system
    And operation "ListMetricTagAggregationEstimates" enabled
    And new "ListMetricTagAggregationEstimates" request
    And request contains "filter[metric_name]" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: List metric tag aggregation estimates returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And operation "ListMetricTagAggregationEstimates" enabled
    And new "ListMetricTagAggregationEstimates" request
    And request contains "filter[metric_name]" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: List tag aggregation rules returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And operation "ListTagAggregationRules" enabled
    And new "ListTagAggregationRules" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Update a tag aggregation rule returns "Bad Request" response
    Given a valid "appKeyAuth" key in the system
    And operation "UpdateTagAggregationRule" enabled
    And new "UpdateTagAggregationRule" request
    And request contains "id" parameter from "REPLACE.ME"
    And body with value {"data": {"type": "metric_tag_aggregation_rules", "id": "abc", "attributes": {"rule_name": "my-rule", "metrics_to_add": ["my.metric"], "metrics_to_remove": ["my.other.metric"]}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Update a tag aggregation rule returns "Conflict: the request body `data.id` does not match the `id` path parameter." response
    Given a valid "appKeyAuth" key in the system
    And operation "UpdateTagAggregationRule" enabled
    And new "UpdateTagAggregationRule" request
    And request contains "id" parameter from "REPLACE.ME"
    And body with value {"data": {"type": "metric_tag_aggregation_rules", "id": "abc", "attributes": {"rule_name": "my-rule", "metrics_to_add": ["my.metric"], "metrics_to_remove": ["my.other.metric"]}}}
    When the request is sent
    Then the response status is 409 Conflict: the request body `data.id` does not match the `id` path parameter.

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Update a tag aggregation rule returns "Not Found" response
    Given a valid "appKeyAuth" key in the system
    And operation "UpdateTagAggregationRule" enabled
    And new "UpdateTagAggregationRule" request
    And request contains "id" parameter from "REPLACE.ME"
    And body with value {"data": {"type": "metric_tag_aggregation_rules", "id": "abc", "attributes": {"rule_name": "my-rule", "metrics_to_add": ["my.metric"], "metrics_to_remove": ["my.other.metric"]}}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Update a tag aggregation rule returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And operation "UpdateTagAggregationRule" enabled
    And new "UpdateTagAggregationRule" request
    And request contains "id" parameter from "REPLACE.ME"
    And body with value {"data": {"type": "metric_tag_aggregation_rules", "id": "abc", "attributes": {"rule_name": "my-rule", "metrics_to_add": ["my.metric"], "metrics_to_remove": ["my.other.metric"]}}}
    When the request is sent
    Then the response status is 200 OK
