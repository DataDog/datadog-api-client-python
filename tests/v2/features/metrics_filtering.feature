@endpoint(metrics-filtering) @endpoint(metrics-filtering-v2)
Feature: Metrics Filtering
  Manage Agent and Server metric filtering rules, which drop unwanted
  metrics at the Datadog Agent or during server-side ingestion, and inspect
  their filtered metric entries.

  Background:
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "MetricsFiltering" API

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Create a Server filtering rule returns "Bad Request" response
    Given operation "CreateServerFilteringRule" enabled
    And new "CreateServerFilteringRule" request
    And body with value {"data": {"type": "metric_server_filtering_rules", "attributes": {"name": "my-rule", "entries": [{"type": "metric_server_filtering_prefixes", "value": "myapp."}]}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Create a Server filtering rule returns "Created" response
    Given operation "CreateServerFilteringRule" enabled
    And new "CreateServerFilteringRule" request
    And body with value {"data": {"type": "metric_server_filtering_rules", "attributes": {"name": "my-rule", "entries": [{"type": "metric_server_filtering_prefixes", "value": "myapp."}]}}}
    When the request is sent
    Then the response status is 201 Created

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Create an Agent filtering rule returns "Bad Request" response
    Given operation "CreateAgentFilteringRule" enabled
    And new "CreateAgentFilteringRule" request
    And body with value {"data": {"type": "metric_agent_filtering_rules", "attributes": {"name": "my-rule", "entries": [{"type": "metric_agent_filtering_prefixes", "value": "myapp."}]}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Create an Agent filtering rule returns "Created" response
    Given operation "CreateAgentFilteringRule" enabled
    And new "CreateAgentFilteringRule" request
    And body with value {"data": {"type": "metric_agent_filtering_rules", "attributes": {"name": "my-rule", "entries": [{"type": "metric_agent_filtering_prefixes", "value": "myapp."}]}}}
    When the request is sent
    Then the response status is 201 Created

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Delete a Server filtering rule returns "No Content" response
    Given operation "DeleteServerFilteringRule" enabled
    And new "DeleteServerFilteringRule" request
    And request contains "id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 204 No Content

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Delete a Server filtering rule returns "Not Found" response
    Given operation "DeleteServerFilteringRule" enabled
    And new "DeleteServerFilteringRule" request
    And request contains "id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Delete an Agent filtering rule returns "No Content" response
    Given operation "DeleteAgentFilteringRule" enabled
    And new "DeleteAgentFilteringRule" request
    And request contains "id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 204 No Content

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Delete an Agent filtering rule returns "Not Found" response
    Given operation "DeleteAgentFilteringRule" enabled
    And new "DeleteAgentFilteringRule" request
    And request contains "id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Get a Server filtering rule returns "Bad Request: invalid `sort`, `page[offset]`, `page[limit]`, or `filter[type]` value." response
    Given operation "GetServerFilteringRule" enabled
    And new "GetServerFilteringRule" request
    And request contains "id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request: invalid `sort`, `page[offset]`, `page[limit]`, or `filter[type]` value.

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Get a Server filtering rule returns "Not Found" response
    Given operation "GetServerFilteringRule" enabled
    And new "GetServerFilteringRule" request
    And request contains "id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Get a Server filtering rule returns "OK" response
    Given operation "GetServerFilteringRule" enabled
    And new "GetServerFilteringRule" request
    And request contains "id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Get an Agent filtering rule returns "Bad Request: invalid `sort`, `page[offset]`, `page[limit]`, or `filter[type]` value." response
    Given operation "GetAgentFilteringRule" enabled
    And new "GetAgentFilteringRule" request
    And request contains "id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request: invalid `sort`, `page[offset]`, `page[limit]`, or `filter[type]` value.

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Get an Agent filtering rule returns "Not Found" response
    Given operation "GetAgentFilteringRule" enabled
    And new "GetAgentFilteringRule" request
    And request contains "id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Get an Agent filtering rule returns "OK" response
    Given operation "GetAgentFilteringRule" enabled
    And new "GetAgentFilteringRule" request
    And request contains "id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: List Agent filtering entries returns "Bad Request: invalid `sort`, `page[offset]`, `page[limit]`, or `filter[type]` value." response
    Given operation "ListAgentFilteringEntries" enabled
    And new "ListAgentFilteringEntries" request
    When the request is sent
    Then the response status is 400 Bad Request: invalid `sort`, `page[offset]`, `page[limit]`, or `filter[type]` value.

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: List Agent filtering entries returns "OK" response
    Given operation "ListAgentFilteringEntries" enabled
    And new "ListAgentFilteringEntries" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: List Agent filtering rules returns "Bad Request: invalid `sort`, `page[offset]`, or `page[limit]` value." response
    Given operation "ListAgentFilteringRules" enabled
    And new "ListAgentFilteringRules" request
    When the request is sent
    Then the response status is 400 Bad Request: invalid `sort`, `page[offset]`, or `page[limit]` value.

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: List Agent filtering rules returns "OK" response
    Given operation "ListAgentFilteringRules" enabled
    And new "ListAgentFilteringRules" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: List Server filtering entries returns "Bad Request: invalid `sort`, `page[offset]`, `page[limit]`, or `filter[type]` value." response
    Given operation "ListServerFilteringEntries" enabled
    And new "ListServerFilteringEntries" request
    When the request is sent
    Then the response status is 400 Bad Request: invalid `sort`, `page[offset]`, `page[limit]`, or `filter[type]` value.

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: List Server filtering entries returns "OK" response
    Given operation "ListServerFilteringEntries" enabled
    And new "ListServerFilteringEntries" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: List Server filtering rules returns "Bad Request: invalid `sort`, `page[offset]`, or `page[limit]` value." response
    Given operation "ListServerFilteringRules" enabled
    And new "ListServerFilteringRules" request
    When the request is sent
    Then the response status is 400 Bad Request: invalid `sort`, `page[offset]`, or `page[limit]` value.

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: List Server filtering rules returns "OK" response
    Given operation "ListServerFilteringRules" enabled
    And new "ListServerFilteringRules" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: List filtering rules returns "Bad Request: invalid `sort`, `page[offset]`, or `page[limit]` value." response
    Given operation "ListFilteringRules" enabled
    And new "ListFilteringRules" request
    When the request is sent
    Then the response status is 400 Bad Request: invalid `sort`, `page[offset]`, or `page[limit]` value.

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: List filtering rules returns "OK" response
    Given operation "ListFilteringRules" enabled
    And new "ListFilteringRules" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Replace a Server filtering rule returns "Bad Request" response
    Given operation "UpdateServerFilteringRuleEntries" enabled
    And new "UpdateServerFilteringRuleEntries" request
    And request contains "id" parameter from "REPLACE.ME"
    And body with value {"data": {"type": "metric_server_filtering_rules", "id": "550e8400-e29b-41d4-a716-446655440000", "attributes": {"name": "my-rule", "entries": [{"type": "metric_server_filtering_prefixes", "value": "myapp."}]}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Replace a Server filtering rule returns "Conflict: the request body `data.id` does not match the `id` path parameter, or the rule was modified concurrently." response
    Given operation "UpdateServerFilteringRuleEntries" enabled
    And new "UpdateServerFilteringRuleEntries" request
    And request contains "id" parameter from "REPLACE.ME"
    And body with value {"data": {"type": "metric_server_filtering_rules", "id": "550e8400-e29b-41d4-a716-446655440000", "attributes": {"name": "my-rule", "entries": [{"type": "metric_server_filtering_prefixes", "value": "myapp."}]}}}
    When the request is sent
    Then the response status is 409 Conflict: the request body `data.id` does not match the `id` path parameter, or the rule was modified concurrently.

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Replace a Server filtering rule returns "Not Found" response
    Given operation "UpdateServerFilteringRuleEntries" enabled
    And new "UpdateServerFilteringRuleEntries" request
    And request contains "id" parameter from "REPLACE.ME"
    And body with value {"data": {"type": "metric_server_filtering_rules", "id": "550e8400-e29b-41d4-a716-446655440000", "attributes": {"name": "my-rule", "entries": [{"type": "metric_server_filtering_prefixes", "value": "myapp."}]}}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Replace a Server filtering rule returns "OK" response
    Given operation "UpdateServerFilteringRuleEntries" enabled
    And new "UpdateServerFilteringRuleEntries" request
    And request contains "id" parameter from "REPLACE.ME"
    And body with value {"data": {"type": "metric_server_filtering_rules", "id": "550e8400-e29b-41d4-a716-446655440000", "attributes": {"name": "my-rule", "entries": [{"type": "metric_server_filtering_prefixes", "value": "myapp."}]}}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Replace an Agent filtering rule returns "Bad Request" response
    Given operation "UpdateAgentFilteringRuleEntries" enabled
    And new "UpdateAgentFilteringRuleEntries" request
    And request contains "id" parameter from "REPLACE.ME"
    And body with value {"data": {"type": "metric_agent_filtering_rules", "id": "abc", "attributes": {"name": "my-rule", "entries": [{"type": "metric_agent_filtering_prefixes", "value": "myapp."}]}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Replace an Agent filtering rule returns "Conflict: the request body `data.id` does not match the `id` path parameter, or the rule was modified concurrently." response
    Given operation "UpdateAgentFilteringRuleEntries" enabled
    And new "UpdateAgentFilteringRuleEntries" request
    And request contains "id" parameter from "REPLACE.ME"
    And body with value {"data": {"type": "metric_agent_filtering_rules", "id": "abc", "attributes": {"name": "my-rule", "entries": [{"type": "metric_agent_filtering_prefixes", "value": "myapp."}]}}}
    When the request is sent
    Then the response status is 409 Conflict: the request body `data.id` does not match the `id` path parameter, or the rule was modified concurrently.

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Replace an Agent filtering rule returns "Not Found" response
    Given operation "UpdateAgentFilteringRuleEntries" enabled
    And new "UpdateAgentFilteringRuleEntries" request
    And request contains "id" parameter from "REPLACE.ME"
    And body with value {"data": {"type": "metric_agent_filtering_rules", "id": "abc", "attributes": {"name": "my-rule", "entries": [{"type": "metric_agent_filtering_prefixes", "value": "myapp."}]}}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Replace an Agent filtering rule returns "OK" response
    Given operation "UpdateAgentFilteringRuleEntries" enabled
    And new "UpdateAgentFilteringRuleEntries" request
    And request contains "id" parameter from "REPLACE.ME"
    And body with value {"data": {"type": "metric_agent_filtering_rules", "id": "abc", "attributes": {"name": "my-rule", "entries": [{"type": "metric_agent_filtering_prefixes", "value": "myapp."}]}}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Update a Server filtering rule returns "Bad Request" response
    Given operation "UpdateServerFilteringRule" enabled
    And new "UpdateServerFilteringRule" request
    And request contains "id" parameter from "REPLACE.ME"
    And body with value {"data": {"type": "metric_server_filtering_rules", "id": "550e8400-e29b-41d4-a716-446655440000", "attributes": {"name": "my-rule", "entries_to_add": [{"type": "metric_server_filtering_prefixes", "value": "myapp."}], "entries_to_remove": [{"type": "metric_server_filtering_prefixes", "value": "myapp."}]}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Update a Server filtering rule returns "Conflict: the request body `data.id` does not match the `id` path parameter, or the rule was modified concurrently." response
    Given operation "UpdateServerFilteringRule" enabled
    And new "UpdateServerFilteringRule" request
    And request contains "id" parameter from "REPLACE.ME"
    And body with value {"data": {"type": "metric_server_filtering_rules", "id": "550e8400-e29b-41d4-a716-446655440000", "attributes": {"name": "my-rule", "entries_to_add": [{"type": "metric_server_filtering_prefixes", "value": "myapp."}], "entries_to_remove": [{"type": "metric_server_filtering_prefixes", "value": "myapp."}]}}}
    When the request is sent
    Then the response status is 409 Conflict: the request body `data.id` does not match the `id` path parameter, or the rule was modified concurrently.

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Update a Server filtering rule returns "Not Found" response
    Given operation "UpdateServerFilteringRule" enabled
    And new "UpdateServerFilteringRule" request
    And request contains "id" parameter from "REPLACE.ME"
    And body with value {"data": {"type": "metric_server_filtering_rules", "id": "550e8400-e29b-41d4-a716-446655440000", "attributes": {"name": "my-rule", "entries_to_add": [{"type": "metric_server_filtering_prefixes", "value": "myapp."}], "entries_to_remove": [{"type": "metric_server_filtering_prefixes", "value": "myapp."}]}}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Update a Server filtering rule returns "OK" response
    Given operation "UpdateServerFilteringRule" enabled
    And new "UpdateServerFilteringRule" request
    And request contains "id" parameter from "REPLACE.ME"
    And body with value {"data": {"type": "metric_server_filtering_rules", "id": "550e8400-e29b-41d4-a716-446655440000", "attributes": {"name": "my-rule", "entries_to_add": [{"type": "metric_server_filtering_prefixes", "value": "myapp."}], "entries_to_remove": [{"type": "metric_server_filtering_prefixes", "value": "myapp."}]}}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Update an Agent filtering rule returns "Bad Request" response
    Given operation "UpdateAgentFilteringRule" enabled
    And new "UpdateAgentFilteringRule" request
    And request contains "id" parameter from "REPLACE.ME"
    And body with value {"data": {"type": "metric_agent_filtering_rules", "id": "abc", "attributes": {"name": "my-rule", "entries_to_add": [{"type": "metric_agent_filtering_prefixes", "value": "myapp."}], "entries_to_remove": [{"type": "metric_agent_filtering_prefixes", "value": "myapp."}]}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Update an Agent filtering rule returns "Conflict: the request body `data.id` does not match the `id` path parameter, or the rule was modified concurrently." response
    Given operation "UpdateAgentFilteringRule" enabled
    And new "UpdateAgentFilteringRule" request
    And request contains "id" parameter from "REPLACE.ME"
    And body with value {"data": {"type": "metric_agent_filtering_rules", "id": "abc", "attributes": {"name": "my-rule", "entries_to_add": [{"type": "metric_agent_filtering_prefixes", "value": "myapp."}], "entries_to_remove": [{"type": "metric_agent_filtering_prefixes", "value": "myapp."}]}}}
    When the request is sent
    Then the response status is 409 Conflict: the request body `data.id` does not match the `id` path parameter, or the rule was modified concurrently.

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Update an Agent filtering rule returns "Not Found" response
    Given operation "UpdateAgentFilteringRule" enabled
    And new "UpdateAgentFilteringRule" request
    And request contains "id" parameter from "REPLACE.ME"
    And body with value {"data": {"type": "metric_agent_filtering_rules", "id": "abc", "attributes": {"name": "my-rule", "entries_to_add": [{"type": "metric_agent_filtering_prefixes", "value": "myapp."}], "entries_to_remove": [{"type": "metric_agent_filtering_prefixes", "value": "myapp."}]}}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/metrics-experience
  Scenario: Update an Agent filtering rule returns "OK" response
    Given operation "UpdateAgentFilteringRule" enabled
    And new "UpdateAgentFilteringRule" request
    And request contains "id" parameter from "REPLACE.ME"
    And body with value {"data": {"type": "metric_agent_filtering_rules", "id": "abc", "attributes": {"name": "my-rule", "entries_to_add": [{"type": "metric_agent_filtering_prefixes", "value": "myapp."}], "entries_to_remove": [{"type": "metric_agent_filtering_prefixes", "value": "myapp."}]}}}
    When the request is sent
    Then the response status is 200 OK
