@endpoint(openai-audit-logs-integration) @endpoint(openai-audit-logs-integration-v2)
Feature: OpenAI Audit Logs Integration
  Manage your Datadog OpenAI Audit Logs integration accounts and account
  resources directly through the Datadog API. See the [OpenAI Audit Logs
  integration page](https://docs.datadoghq.com/integrations/openai-audit-
  logs/) for more information.

  @generated @skip @team:ddoghq/saas-integrations
  Scenario: List OpenAI Audit Logs integration accounts returns "Bad Request" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "OpenAIAuditLogsIntegration" API
    And operation "ListOpenAIAuditLogsIntegrationAccounts" enabled
    And new "ListOpenAIAuditLogsIntegrationAccounts" request
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/saas-integrations
  Scenario: List OpenAI Audit Logs integration accounts returns "Not Found" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "OpenAIAuditLogsIntegration" API
    And operation "ListOpenAIAuditLogsIntegrationAccounts" enabled
    And new "ListOpenAIAuditLogsIntegrationAccounts" request
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/saas-integrations
  Scenario: List OpenAI Audit Logs integration accounts returns "OK" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "OpenAIAuditLogsIntegration" API
    And operation "ListOpenAIAuditLogsIntegrationAccounts" enabled
    And new "ListOpenAIAuditLogsIntegrationAccounts" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/saas-integrations
  Scenario: Create an OpenAI Audit Logs integration account returns "Bad Request" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "OpenAIAuditLogsIntegration" API
    And operation "CreateOpenAIAuditLogsIntegrationAccount" enabled
    And new "CreateOpenAIAuditLogsIntegrationAccount" request
    And body with value {"data": {"attributes": {"name": "openai-audit-logs-acme", "authentication": {"auth_type": "bearer_token", "token": "your-token"}, "dataflows": {"openai-audit-logs": {"enabled": true}}}, "type": "integration-account"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/saas-integrations
  Scenario: Create an OpenAI Audit Logs integration account returns "Created" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "OpenAIAuditLogsIntegration" API
    And operation "CreateOpenAIAuditLogsIntegrationAccount" enabled
    And new "CreateOpenAIAuditLogsIntegrationAccount" request
    And body with value {"data": {"attributes": {"name": "openai-audit-logs-acme", "authentication": {"auth_type": "bearer_token", "token": "your-token"}, "dataflows": {"openai-audit-logs": {"enabled": true}}}, "type": "integration-account"}}
    When the request is sent
    Then the response status is 201 Created

  @generated @skip @team:ddoghq/saas-integrations
  Scenario: Create an OpenAI Audit Logs integration account returns "Not Found" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "OpenAIAuditLogsIntegration" API
    And operation "CreateOpenAIAuditLogsIntegrationAccount" enabled
    And new "CreateOpenAIAuditLogsIntegrationAccount" request
    And body with value {"data": {"attributes": {"name": "openai-audit-logs-acme", "authentication": {"auth_type": "bearer_token", "token": "your-token"}, "dataflows": {"openai-audit-logs": {"enabled": true}}}, "type": "integration-account"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/saas-integrations
  Scenario: Create an OpenAI Audit Logs integration account returns "The server cannot process the request because it contains invalid data." response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "OpenAIAuditLogsIntegration" API
    And operation "CreateOpenAIAuditLogsIntegrationAccount" enabled
    And new "CreateOpenAIAuditLogsIntegrationAccount" request
    And body with value {"data": {"attributes": {"name": "openai-audit-logs-acme", "authentication": {"auth_type": "bearer_token", "token": "your-token"}, "dataflows": {"openai-audit-logs": {"enabled": true}}}, "type": "integration-account"}}
    When the request is sent
    Then the response status is 422 The server cannot process the request because it contains invalid data.

  @generated @skip @team:ddoghq/saas-integrations
  Scenario: Get an OpenAI Audit Logs integration account returns "Bad Request" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "OpenAIAuditLogsIntegration" API
    And operation "GetOpenAIAuditLogsIntegrationAccount" enabled
    And new "GetOpenAIAuditLogsIntegrationAccount" request
    And request contains "account_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/saas-integrations
  Scenario: Get an OpenAI Audit Logs integration account returns "Not Found" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "OpenAIAuditLogsIntegration" API
    And operation "GetOpenAIAuditLogsIntegrationAccount" enabled
    And new "GetOpenAIAuditLogsIntegrationAccount" request
    And request contains "account_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/saas-integrations
  Scenario: Get an OpenAI Audit Logs integration account returns "OK" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "OpenAIAuditLogsIntegration" API
    And operation "GetOpenAIAuditLogsIntegrationAccount" enabled
    And new "GetOpenAIAuditLogsIntegrationAccount" request
    And request contains "account_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/saas-integrations
  Scenario: Update an OpenAI Audit Logs integration account returns "Bad Request" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "OpenAIAuditLogsIntegration" API
    And operation "UpdateOpenAIAuditLogsIntegrationAccount" enabled
    And new "UpdateOpenAIAuditLogsIntegrationAccount" request
    And request contains "account_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"name": "openai-audit-logs-acme", "authentication": {"auth_type": "bearer_token", "token": "your-token"}, "dataflows": {"openai-audit-logs": {"enabled": true}}}, "id": "4c7e9a21-6f3d-4b8e-a5c2-9d1e7f0b3a64", "type": "integration-account"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/saas-integrations
  Scenario: Update an OpenAI Audit Logs integration account returns "Not Found" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "OpenAIAuditLogsIntegration" API
    And operation "UpdateOpenAIAuditLogsIntegrationAccount" enabled
    And new "UpdateOpenAIAuditLogsIntegrationAccount" request
    And request contains "account_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"name": "openai-audit-logs-acme", "authentication": {"auth_type": "bearer_token", "token": "your-token"}, "dataflows": {"openai-audit-logs": {"enabled": true}}}, "id": "4c7e9a21-6f3d-4b8e-a5c2-9d1e7f0b3a64", "type": "integration-account"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/saas-integrations
  Scenario: Update an OpenAI Audit Logs integration account returns "OK" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "OpenAIAuditLogsIntegration" API
    And operation "UpdateOpenAIAuditLogsIntegrationAccount" enabled
    And new "UpdateOpenAIAuditLogsIntegrationAccount" request
    And request contains "account_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"name": "openai-audit-logs-acme", "authentication": {"auth_type": "bearer_token", "token": "your-token"}, "dataflows": {"openai-audit-logs": {"enabled": true}}}, "id": "4c7e9a21-6f3d-4b8e-a5c2-9d1e7f0b3a64", "type": "integration-account"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/saas-integrations
  Scenario: Update an OpenAI Audit Logs integration account returns "The server cannot process the request because it contains invalid data." response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "OpenAIAuditLogsIntegration" API
    And operation "UpdateOpenAIAuditLogsIntegrationAccount" enabled
    And new "UpdateOpenAIAuditLogsIntegrationAccount" request
    And request contains "account_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"name": "openai-audit-logs-acme", "authentication": {"auth_type": "bearer_token", "token": "your-token"}, "dataflows": {"openai-audit-logs": {"enabled": true}}}, "id": "4c7e9a21-6f3d-4b8e-a5c2-9d1e7f0b3a64", "type": "integration-account"}}
    When the request is sent
    Then the response status is 422 The server cannot process the request because it contains invalid data.

  @generated @skip @team:ddoghq/saas-integrations
  Scenario: Delete an OpenAI Audit Logs integration account returns "Bad Request" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "OpenAIAuditLogsIntegration" API
    And operation "DeleteOpenAIAuditLogsIntegrationAccount" enabled
    And new "DeleteOpenAIAuditLogsIntegrationAccount" request
    And request contains "account_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/saas-integrations
  Scenario: Delete an OpenAI Audit Logs integration account returns "Not Found" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "OpenAIAuditLogsIntegration" API
    And operation "DeleteOpenAIAuditLogsIntegrationAccount" enabled
    And new "DeleteOpenAIAuditLogsIntegrationAccount" request
    And request contains "account_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/saas-integrations
  Scenario: Delete an OpenAI Audit Logs integration account returns "OK" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "OpenAIAuditLogsIntegration" API
    And operation "DeleteOpenAIAuditLogsIntegrationAccount" enabled
    And new "DeleteOpenAIAuditLogsIntegrationAccount" request
    And request contains "account_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK
