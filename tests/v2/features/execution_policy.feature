@endpoint(execution-policy) @endpoint(execution-policy-v2)
Feature: Execution Policy
  Execution policies control which actions Datadog Action Platform is
  allowed to run and where. Each policy pairs an effect (allow or deny) with
  a pattern of actions, and can scope that decision to specific resources.

  Background:
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "ExecutionPolicy" API

  @team:ddoghq/action-platform
  Scenario: Create a Slack execution policy returns "Created" response
    Given operation "CreateExecutionPolicy" enabled
    And new "CreateExecutionPolicy" request
    And body with value {"data": {"type": "execution_policy", "attributes": {"name": "Cassette Execution Policy {{ unique_lower_alnum }}", "effect": "allow", "action_pattern": {"integration": "INTEGRATION_SLACK", "action_fqns": ["com.datadoghq.slack.*"]}}}}
    When the request is sent
    Then the response status is 201 Created
    And the response "data.attributes.action_pattern.integration" is equal to "INTEGRATION_SLACK"
    And the response "data.attributes.targets" is equal to []

  @skip-python @skip-ruby @team:ddoghq/action-platform
  Scenario: Create a Slack execution policy with empty channel selectors returns "Bad Request" response
    Given operation "CreateExecutionPolicy" enabled
    And new "CreateExecutionPolicy" request
    And body with value {"data": {"type": "execution_policy", "attributes": {"name": "Cassette Execution Policy {{ unique_lower_alnum }}", "effect": "allow", "action_pattern": {"integration": "INTEGRATION_SLACK", "action_fqns": ["com.datadoghq.slack.*"]}, "scope": {"slack": {"rules": [{"channel_name_selectors": []}]}}}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/action-platform
  Scenario: Create a Slack execution policy with mismatched scope returns "Bad Request" response
    Given operation "CreateExecutionPolicy" enabled
    And new "CreateExecutionPolicy" request
    And body with value {"data": {"type": "execution_policy", "attributes": {"name": "Cassette Execution Policy {{ unique_lower_alnum }}", "effect": "allow", "action_pattern": {"integration": "INTEGRATION_SLACK", "action_fqns": ["com.datadoghq.slack.*"]}, "scope": {"scripts": {"rules": [{"target_script_names": ["restart_service.sh"]}]}}}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/action-platform
  Scenario: Create a Slack execution policy with scope and targets returns "Created" response
    Given operation "CreateExecutionPolicy" enabled
    And new "CreateExecutionPolicy" request
    And body with value {"data": {"type": "execution_policy", "attributes": {"name": "Cassette Execution Policy {{ unique_lower_alnum }}", "effect": "allow", "action_pattern": {"integration": "INTEGRATION_SLACK", "action_fqns": ["com.datadoghq.slack.*"]}, "scope": {"slack": {"rules": [{"channel_name_selectors": ["incident-*"]}]}}, "targets": [{"name": "Incident workspace", "agent_tags": ["slack_workspace_id:T01234567"]}]}}}
    When the request is sent
    Then the response status is 201 Created
    And the response "data.attributes.action_pattern.integration" is equal to "INTEGRATION_SLACK"
    And the response "data.attributes.scope.slack.rules" is equal to [{"channel_name_selectors": ["incident-*"]}]
    And the response "data.attributes.targets" is equal to [{"name": "Incident workspace", "agent_tags": ["slack_workspace_id:T01234567"]}]

  @team:ddoghq/action-platform
  Scenario: Create an AWS execution policy with scope and account target returns "Created" response
    Given operation "CreateExecutionPolicy" enabled
    And new "CreateExecutionPolicy" request
    And body with value {"data": {"type": "execution_policy", "attributes": {"name": "Cassette AWS Execution Policy {{ unique_lower_alnum }}", "effect": "deny", "action_pattern": {"integration": "INTEGRATION_AWS", "action_fqns": ["com.datadoghq.aws.s3.listS3Buckets"]}, "scope": {"aws": {"rules": [{"target_regions": ["us-east-1"]}]}}, "targets": [{"name": "Test AWS account", "agent_tags": ["aws_integration_id:34d69378-e778-4bfc-a513-4c8b49ca2676"]}]}}}
    When the request is sent
    Then the response status is 201 Created
    And the response "data.attributes.action_pattern.integration" is equal to "INTEGRATION_AWS"
    And the response "data.attributes.scope.aws.rules" is equal to [{"target_regions": ["us-east-1"]}]
    And the response "data.attributes.targets" is equal to [{"name": "Test AWS account", "agent_tags": ["aws_integration_id:34d69378-e778-4bfc-a513-4c8b49ca2676"]}]

  @team:ddoghq/action-platform
  Scenario: Create an Azure execution policy with scope and account target returns "Created" response
    Given operation "CreateExecutionPolicy" enabled
    And new "CreateExecutionPolicy" request
    And body with value {"data": {"type": "execution_policy", "attributes": {"name": "Cassette Azure Execution Policy {{ unique_lower_alnum }}", "effect": "deny", "action_pattern": {"integration": "INTEGRATION_AZURE", "action_fqns": ["com.datadoghq.azure.*"]}, "scope": {"azure": {"rules": [{"target_subscriptions": ["11111111-1111-1111-1111-111111111111"]}]}}, "targets": [{"name": "Test Azure account", "agent_tags": ["azure_client_id:33333333-3333-3333-3333-333333333333", "azure_tenant_id:22222222-2222-2222-2222-222222222222"]}]}}}
    When the request is sent
    Then the response status is 201 Created
    And the response "data.attributes.action_pattern.integration" is equal to "INTEGRATION_AZURE"
    And the response "data.attributes.scope.azure.rules" is equal to [{"target_subscriptions": ["11111111-1111-1111-1111-111111111111"]}]
    And the response "data.attributes.targets" is equal to [{"name": "Test Azure account", "agent_tags": ["azure_client_id:33333333-3333-3333-3333-333333333333", "azure_tenant_id:22222222-2222-2222-2222-222222222222"]}]

  @team:ddoghq/action-platform
  Scenario: Create an execution policy returns "Bad Request" response
    Given operation "CreateExecutionPolicy" enabled
    And new "CreateExecutionPolicy" request
    And body with value {"data": {"type": "execution_policy", "attributes": {"name": "Cassette Execution Policy", "effect": "invalid_effect", "action_pattern": {"integration": "INTEGRATION_SCRIPT", "action_fqns": ["com.datadoghq.script.*"]}}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/action-platform
  Scenario: Create an execution policy returns "Created" response
    Given operation "CreateExecutionPolicy" enabled
    And new "CreateExecutionPolicy" request
    And body with value {"data": {"type": "execution_policy", "attributes": {"name": "Cassette Execution Policy {{ unique_lower_alnum }}", "effect": "allow", "action_pattern": {"integration": "INTEGRATION_SCRIPT", "action_fqns": ["com.datadoghq.script.*"]}}}}
    When the request is sent
    Then the response status is 201 Created

  @team:ddoghq/action-platform
  Scenario: Create an execution policy with scope and targets returns "Created" response
    Given operation "CreateExecutionPolicy" enabled
    And new "CreateExecutionPolicy" request
    And body with value {"data": {"type": "execution_policy", "attributes": {"name": "Cassette Execution Policy {{ unique_lower_alnum }}", "effect": "allow", "action_pattern": {"integration": "INTEGRATION_SCRIPT", "action_fqns": ["com.datadoghq.script.*"]}, "scope": {"scripts": {"rules": [{"target_script_names": ["restart_service.sh"]}]}}, "targets": [{"name": "Production hosts", "agent_tags": ["env:prod"]}]}}}
    When the request is sent
    Then the response status is 201 Created

  @team:ddoghq/action-platform
  Scenario: Delete an execution policy returns "No Content" response
    Given there is a valid "execution_policy" in the system
    And operation "DeleteExecutionPolicy" enabled
    And new "DeleteExecutionPolicy" request
    And request contains "policy_id" parameter from "execution_policy.data.id"
    When the request is sent
    Then the response status is 204 No Content

  @team:ddoghq/action-platform
  Scenario: Delete an execution policy returns "Not Found" response
    Given operation "DeleteExecutionPolicy" enabled
    And new "DeleteExecutionPolicy" request
    And request contains "policy_id" parameter with value "aaa11111-aa11-aa11-aaaa-aaaaaa111111"
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/action-platform
  Scenario: Get an execution policy returns "Not Found" response
    Given operation "GetExecutionPolicy" enabled
    And new "GetExecutionPolicy" request
    And request contains "policy_id" parameter with value "aaa11111-aa11-aa11-aaaa-aaaaaa111111"
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/action-platform
  Scenario: Get an execution policy returns "OK" response
    Given there is a valid "execution_policy" in the system
    And operation "GetExecutionPolicy" enabled
    And new "GetExecutionPolicy" request
    And request contains "policy_id" parameter from "execution_policy.data.id"
    When the request is sent
    Then the response status is 200 OK

  @team:ddoghq/action-platform
  Scenario: List execution policies filtered by Slack returns "OK" response
    Given operation "ListExecutionPolicies" enabled
    And new "ListExecutionPolicies" request
    And request contains "filter[integration]" parameter with value ["INTEGRATION_SLACK"]
    When the request is sent
    Then the response status is 200 OK

  @team:ddoghq/action-platform
  Scenario: List execution policies returns "Bad Request" response
    Given operation "ListExecutionPolicies" enabled
    And new "ListExecutionPolicies" request
    And request contains "page[size]" parameter with value 0
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/action-platform
  Scenario: List execution policies returns "OK" response
    Given there is a valid "execution_policy" in the system
    And operation "ListExecutionPolicies" enabled
    And new "ListExecutionPolicies" request
    When the request is sent
    Then the response status is 200 OK

  @team:ddoghq/action-platform
  Scenario: List execution policies with query parameters returns "OK" response
    Given there is a valid "execution_policy" in the system
    And operation "ListExecutionPolicies" enabled
    And new "ListExecutionPolicies" request
    And request contains "page[size]" parameter with value 10
    And request contains "page[number]" parameter with value 0
    And request contains "filter[name]" parameter from "execution_policy.data.attributes.name"
    And request contains "filter[ids]" parameter with value ["{{ execution_policy.data.id }}"]
    And request contains "filter[integration]" parameter with value ["INTEGRATION_SCRIPT"]
    And request contains "filter[effects]" parameter with value ["allow"]
    And request contains "filter[creator_ids]" parameter with value ["{{ execution_policy.data.attributes.created_by }}"]
    And request contains "sort" parameter with value ["-created_at"]
    When the request is sent
    Then the response status is 200 OK

  @team:ddoghq/action-platform
  Scenario: Update an execution policy returns "Bad Request" response
    Given there is a valid "execution_policy" in the system
    And operation "UpdateExecutionPolicy" enabled
    And new "UpdateExecutionPolicy" request
    And request contains "policy_id" parameter from "execution_policy.data.id"
    And body with value {"data": {"id": "{{ execution_policy.data.id }}", "type": "execution_policy", "attributes": {"name": "Cassette Execution Policy Updated", "effect": "invalid_effect", "action_pattern": {"integration": "INTEGRATION_SCRIPT", "action_fqns": ["com.datadoghq.script.*"]}}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/action-platform
  Scenario: Update an execution policy returns "Not Found" response
    Given operation "UpdateExecutionPolicy" enabled
    And new "UpdateExecutionPolicy" request
    And request contains "policy_id" parameter with value "aaa11111-aa11-aa11-aaaa-aaaaaa111111"
    And body with value {"data": {"id": "aaa11111-aa11-aa11-aaaa-aaaaaa111111", "type": "execution_policy", "attributes": {"name": "Cassette Execution Policy Updated", "effect": "allow", "action_pattern": {"integration": "INTEGRATION_SCRIPT", "action_fqns": ["com.datadoghq.script.*"]}}}}
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/action-platform
  Scenario: Update an execution policy returns "OK" response
    Given there is a valid "execution_policy" in the system
    And operation "UpdateExecutionPolicy" enabled
    And new "UpdateExecutionPolicy" request
    And request contains "policy_id" parameter from "execution_policy.data.id"
    And body with value {"data": {"id": "{{ execution_policy.data.id }}", "type": "execution_policy", "attributes": {"name": "Cassette Execution Policy Updated", "effect": "allow", "action_pattern": {"integration": "INTEGRATION_SCRIPT", "action_fqns": ["com.datadoghq.script.*"]}}}}
    When the request is sent
    Then the response status is 200 OK

  @team:ddoghq/action-platform
  Scenario: Update an execution policy to Slack with scope and targets returns "OK" response
    Given there is a valid "execution_policy" in the system
    And operation "UpdateExecutionPolicy" enabled
    And new "UpdateExecutionPolicy" request
    And request contains "policy_id" parameter from "execution_policy.data.id"
    And body with value {"data": {"id": "{{ execution_policy.data.id }}", "type": "execution_policy", "attributes": {"name": "Cassette Execution Policy Updated", "effect": "deny", "action_pattern": {"integration": "INTEGRATION_SLACK", "action_fqns": ["*"]}, "scope": {"slack": {"rules": [{"channel_name_selectors": ["incident-denied"]}]}}, "targets": [{"name": "Incident workspace", "agent_tags": ["slack_workspace_id:T01234567"]}]}}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.attributes.effect" is equal to "deny"
    And the response "data.attributes.action_pattern.integration" is equal to "INTEGRATION_SLACK"
    And the response "data.attributes.scope.slack.rules" is equal to [{"channel_name_selectors": ["incident-denied"]}]
    And the response "data.attributes.targets" is equal to [{"name": "Incident workspace", "agent_tags": ["slack_workspace_id:T01234567"]}]
