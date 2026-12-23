@endpoint(data-observability) @endpoint(data-observability-v2)
Feature: Data Observability
  Manage and run data observability monitors.

  Background:
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "DataObservability" API

  @generated @skip @team:ddoghq/data-observability
  Scenario: Get data observability monitor run status returns "Not Found" response
    Given operation "GetDataObservabilityMonitorRunStatus" enabled
    And new "GetDataObservabilityMonitorRunStatus" request
    And request contains "run_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/data-observability
  Scenario: Get data observability monitor run status returns "OK" response
    Given operation "GetDataObservabilityMonitorRunStatus" enabled
    And new "GetDataObservabilityMonitorRunStatus" request
    And request contains "run_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/data-observability
  Scenario: Run a data observability monitor returns "Bad Request" response
    Given operation "RunDataObservabilityMonitor" enabled
    And new "RunDataObservabilityMonitor" request
    And request contains "monitor_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/data-observability
  Scenario: Run a data observability monitor returns "Not Found" response
    Given operation "RunDataObservabilityMonitor" enabled
    And new "RunDataObservabilityMonitor" request
    And request contains "monitor_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/data-observability
  Scenario: Run a data observability monitor returns "OK" response
    Given operation "RunDataObservabilityMonitor" enabled
    And new "RunDataObservabilityMonitor" request
    And request contains "monitor_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK
