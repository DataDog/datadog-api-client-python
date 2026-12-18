@endpoint(rum-insights) @endpoint(rum-insights-v2)
Feature: RUM Insights
  Get insights into the performance of your Real User Monitoring (RUM)
  applications over HTTP. See the [RUM & Session Replay
  page](https://docs.datadoghq.com/real_user_monitoring/) for more
  information.

  Background:
    # 15941ba1-e256-4701-9443-96c824b13e88 is a fixed RUM application of the test org: see tests/README.md#fixed-test-resources.
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "RUMInsights" API

  @team:ddoghq/rum-backend
  Scenario: Query aggregated long tasks returns "Bad Request" response
    Given operation "QueryAggregatedLongTasks" enabled
    And new "QueryAggregatedLongTasks" request
    And body with value {"data": {"attributes": {"application_id": "15941ba1-e256-4701-9443-96c824b13e88", "criteria": {"max": 5.0, "metric": "largest_contentful_paint", "min": 2.5}, "filter": "@session.type:user", "from": {{ timestamp('now') }}, "sample_size": 20, "to": {{ timestamp('now') }}, "view_name": "/account/login(/:type)"}, "type": "aggregated_long_tasks"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/rum-backend
  Scenario: Query aggregated long tasks returns "Successful response" response
    Given operation "QueryAggregatedLongTasks" enabled
    And new "QueryAggregatedLongTasks" request
    And body with value {"data": {"attributes": {"application_id": "15941ba1-e256-4701-9443-96c824b13e88", "criteria": {"max": 5.0, "metric": "largest_contentful_paint", "min": 2.5}, "filter": "@session.type:user", "from": {{ timestamp('now - 1h') }}, "sample_size": 20, "to": {{ timestamp('now') }}, "view_name": "/account/login(/:type)"}, "type": "aggregated_long_tasks"}}
    When the request is sent
    Then the response status is 201 Successful response
    And the response "data.attributes.application_id" is equal to "15941ba1-e256-4701-9443-96c824b13e88"

  @team:ddoghq/rum-backend
  Scenario: Query aggregated waterfall returns "Bad Request" response
    Given operation "QueryAggregatedWaterfall" enabled
    And new "QueryAggregatedWaterfall" request
    And body with value {"data": {"attributes": {"application_id": "15941ba1-e256-4701-9443-96c824b13e88", "criteria": {"max": 5.0, "metric": "largest_contentful_paint", "min": 2.5}, "filter": "@session.type:user", "from": {{ timestamp('now') }}, "include_global_appearance": false, "sample_size": 20, "to": {{ timestamp('now') }}, "view_name": "/account/login(/:type)"}, "type": "aggregated_waterfall"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/rum-backend
  Scenario: Query aggregated waterfall returns "Successful response" response
    Given operation "QueryAggregatedWaterfall" enabled
    And new "QueryAggregatedWaterfall" request
    And body with value {"data": {"attributes": {"application_id": "15941ba1-e256-4701-9443-96c824b13e88", "criteria": {"max": 5.0, "metric": "largest_contentful_paint", "min": 2.5}, "filter": "@session.type:user", "from": {{ timestamp('now - 1h') }}, "include_global_appearance": false, "sample_size": 20, "to": {{ timestamp('now') }}, "view_name": "/account/login(/:type)"}, "type": "aggregated_waterfall"}}
    When the request is sent
    Then the response status is 201 Successful response
    And the response "data.attributes.application_id" is equal to "15941ba1-e256-4701-9443-96c824b13e88"
