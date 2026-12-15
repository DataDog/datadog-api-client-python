@endpoint(usage-metering) @endpoint(usage-metering-v1)
Feature: Usage Metering
  The usage metering API allows you to get hourly, daily, and monthly usage
  across multiple facets of Datadog. This API is available to all Pro and
  Enterprise customers.  **Note**: Usage data is delayed by up to 72 hours
  from when it was incurred. It is retained for 15 months.  You can retrieve
  up to 24 hours of hourly usage data for multiple organizations, and up to
  two months of hourly usage data for a single organization in one request.
  Learn more on the [usage details documentation](https://docs.datadoghq.com
  /account_management/billing/usage_details/).

  Background:
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "UsageMetering" API

  @team:ddoghq/billing-hub
  Scenario: Get all custom metrics by hourly average returns "Bad Request" response
    Given new "GetUsageTopAvgMetrics" request
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/billing-hub
  Scenario: Get all custom metrics by hourly average returns "OK" response
    Given new "GetUsageTopAvgMetrics" request
    And request contains "day" parameter with value "{{ timeISO('now - 3d') }}"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/billing-hub
  Scenario: Get billable usage across your account returns "Bad Request" response
    Given new "GetUsageBillableSummary" request
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/billing-hub
  Scenario: Get billable usage across your account returns "OK" response
    Given new "GetUsageBillableSummary" request
    When the request is sent
    Then the response status is 200 OK

  @skip @team:ddoghq/billing-hub
  Scenario: Get hourly usage attribution returns "Bad Request" response
    Given new "GetHourlyUsageAttribution" request
    And request contains "start_hr" parameter with value "{{ timeISO('now - 3d') }}"
    And request contains "usage_type" parameter with value "not_a_product"
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/billing-hub
  Scenario: Get hourly usage attribution returns "OK" response
    Given new "GetHourlyUsageAttribution" request
    And request contains "start_hr" parameter with value "{{ timeISO('now - 3d') }}"
    And request contains "usage_type" parameter with value "infra_host_usage"
    When the request is sent
    Then the response status is 200 OK

  @team:ddoghq/billing-hub
  Scenario: Get hourly usage for Logs by Index returns "Bad Request" response
    Given new "GetUsageLogsByIndex" request
    And request contains "start_hr" parameter with value "{{ timeISO('now - 3d') }}"
    And request contains "end_hr" parameter with value "{{ timeISO('now - 5d') }}"
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/billing-hub
  Scenario: Get hourly usage for Logs by Index returns "OK" response
    Given new "GetUsageLogsByIndex" request
    And request contains "start_hr" parameter with value "{{ timeISO('now - 5d') }}"
    And request contains "end_hr" parameter with value "{{ timeISO('now - 3d') }}"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/billing-hub
  Scenario: Get hourly usage for logs by index returns "Bad Request" response
    Given new "GetUsageLogsByIndex" request
    And request contains "start_hr" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/billing-hub
  Scenario: Get hourly usage for logs by index returns "OK" response
    Given new "GetUsageLogsByIndex" request
    And request contains "start_hr" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @skip @team:ddoghq/billing-hub
  Scenario: Get monthly usage attribution returns "Bad Request" response
    Given new "GetMonthlyUsageAttribution" request
    And request contains "start_month" parameter with value "{{ timeISO('now - 3d') }}"
    And request contains "fields" parameter with value "not_a_product"
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/billing-hub
  Scenario: Get monthly usage attribution returns "OK" response
    Given new "GetMonthlyUsageAttribution" request
    And request contains "start_month" parameter with value "{{ timeISO('now - 3d') }}"
    And request contains "fields" parameter with value "infra_host_usage"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/billing-hub
  Scenario: Get usage across your account returns "Bad Request" response
    Given new "GetUsageSummary" request
    And request contains "start_month" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/billing-hub
  Scenario: Get usage across your account returns "OK" response
    Given new "GetUsageSummary" request
    And request contains "start_month" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @skip @team:ddoghq/billing-hub
  Scenario: Paginate monthly usage attribution
    Given there is a valid "monthly_usage_attribution" response
    And new "GetMonthlyUsageAttribution" request
    And request contains "next_record_id" parameter from "monthly_usage_attribution.metadata.pagination.next_record_id"
    And request contains "start_month" parameter with value "{{ timeISO('now - 3d') }}"
    And request contains "fields" parameter with value "infra_host_usage"
    When the request is sent
    Then the response status is 200 OK
