@endpoint(openai-compliance-integration) @endpoint(openai-compliance-integration-v2)
Feature: OpenAI Compliance Integration
  Manage your Datadog OpenAI Compliance integration accounts and account
  resources directly through the Datadog API. See the [OpenAI Compliance
  integration page](https://docs.datadoghq.com/integrations/openai-
  compliance/) for more information.

  @generated @skip @team:ddoghq/saas-integrations
  Scenario: List OpenAI Compliance integration accounts returns "Bad Request" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "OpenAIComplianceIntegration" API
    And operation "ListOpenAIComplianceIntegrationAccounts" enabled
    And new "ListOpenAIComplianceIntegrationAccounts" request
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/saas-integrations
  Scenario: List OpenAI Compliance integration accounts returns "Not Found" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "OpenAIComplianceIntegration" API
    And operation "ListOpenAIComplianceIntegrationAccounts" enabled
    And new "ListOpenAIComplianceIntegrationAccounts" request
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/saas-integrations
  Scenario: List OpenAI Compliance integration accounts returns "OK" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "OpenAIComplianceIntegration" API
    And operation "ListOpenAIComplianceIntegrationAccounts" enabled
    And new "ListOpenAIComplianceIntegrationAccounts" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/saas-integrations
  Scenario: Create an OpenAI Compliance integration account returns "Bad Request" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "OpenAIComplianceIntegration" API
    And operation "CreateOpenAIComplianceIntegrationAccount" enabled
    And new "CreateOpenAIComplianceIntegrationAccount" request
    And body with value {"data": {"attributes": {"name": "openai-compliance-acme", "authentication": {"auth_type": "bearer_token", "token": "your-token"}, "settings": {"openai_compliance_workspace_id": "11111111-aaaa-bbbb-cccc-dddddddddddd"}, "dataflows": {"openai-compliance-audit-logs": {"enabled": true}, "openai-compliance-auth-logs": {"enabled": true}, "openai-compliance-app-auth-logs": {"enabled": true}, "openai-compliance-codex-security-logs": {"enabled": true}, "openai-compliance-app-logs": {"enabled": true}, "openai-compliance-codex-logs": {"enabled": true}, "openai-compliance-conversation-messages": {"enabled": true}, "openai-compliance-agent-console": {"enabled": true}}}, "type": "integration-account"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/saas-integrations
  Scenario: Create an OpenAI Compliance integration account returns "Created" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "OpenAIComplianceIntegration" API
    And operation "CreateOpenAIComplianceIntegrationAccount" enabled
    And new "CreateOpenAIComplianceIntegrationAccount" request
    And body with value {"data": {"attributes": {"name": "openai-compliance-acme", "authentication": {"auth_type": "bearer_token", "token": "your-token"}, "settings": {"openai_compliance_workspace_id": "11111111-aaaa-bbbb-cccc-dddddddddddd"}, "dataflows": {"openai-compliance-audit-logs": {"enabled": true}, "openai-compliance-auth-logs": {"enabled": true}, "openai-compliance-app-auth-logs": {"enabled": true}, "openai-compliance-codex-security-logs": {"enabled": true}, "openai-compliance-app-logs": {"enabled": true}, "openai-compliance-codex-logs": {"enabled": true}, "openai-compliance-conversation-messages": {"enabled": true}, "openai-compliance-agent-console": {"enabled": true}}}, "type": "integration-account"}}
    When the request is sent
    Then the response status is 201 Created

  @generated @skip @team:ddoghq/saas-integrations
  Scenario: Create an OpenAI Compliance integration account returns "Not Found" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "OpenAIComplianceIntegration" API
    And operation "CreateOpenAIComplianceIntegrationAccount" enabled
    And new "CreateOpenAIComplianceIntegrationAccount" request
    And body with value {"data": {"attributes": {"name": "openai-compliance-acme", "authentication": {"auth_type": "bearer_token", "token": "your-token"}, "settings": {"openai_compliance_workspace_id": "11111111-aaaa-bbbb-cccc-dddddddddddd"}, "dataflows": {"openai-compliance-audit-logs": {"enabled": true}, "openai-compliance-auth-logs": {"enabled": true}, "openai-compliance-app-auth-logs": {"enabled": true}, "openai-compliance-codex-security-logs": {"enabled": true}, "openai-compliance-app-logs": {"enabled": true}, "openai-compliance-codex-logs": {"enabled": true}, "openai-compliance-conversation-messages": {"enabled": true}, "openai-compliance-agent-console": {"enabled": true}}}, "type": "integration-account"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/saas-integrations
  Scenario: Create an OpenAI Compliance integration account returns "The server cannot process the request because it contains invalid data." response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "OpenAIComplianceIntegration" API
    And operation "CreateOpenAIComplianceIntegrationAccount" enabled
    And new "CreateOpenAIComplianceIntegrationAccount" request
    And body with value {"data": {"attributes": {"name": "openai-compliance-acme", "authentication": {"auth_type": "bearer_token", "token": "your-token"}, "settings": {"openai_compliance_workspace_id": "11111111-aaaa-bbbb-cccc-dddddddddddd"}, "dataflows": {"openai-compliance-audit-logs": {"enabled": true}, "openai-compliance-auth-logs": {"enabled": true}, "openai-compliance-app-auth-logs": {"enabled": true}, "openai-compliance-codex-security-logs": {"enabled": true}, "openai-compliance-app-logs": {"enabled": true}, "openai-compliance-codex-logs": {"enabled": true}, "openai-compliance-conversation-messages": {"enabled": true}, "openai-compliance-agent-console": {"enabled": true}}}, "type": "integration-account"}}
    When the request is sent
    Then the response status is 422 The server cannot process the request because it contains invalid data.

  @generated @skip @team:ddoghq/saas-integrations
  Scenario: Get an OpenAI Compliance integration account returns "Bad Request" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "OpenAIComplianceIntegration" API
    And operation "GetOpenAIComplianceIntegrationAccount" enabled
    And new "GetOpenAIComplianceIntegrationAccount" request
    And request contains "account_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/saas-integrations
  Scenario: Get an OpenAI Compliance integration account returns "Not Found" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "OpenAIComplianceIntegration" API
    And operation "GetOpenAIComplianceIntegrationAccount" enabled
    And new "GetOpenAIComplianceIntegrationAccount" request
    And request contains "account_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/saas-integrations
  Scenario: Get an OpenAI Compliance integration account returns "OK" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "OpenAIComplianceIntegration" API
    And operation "GetOpenAIComplianceIntegrationAccount" enabled
    And new "GetOpenAIComplianceIntegrationAccount" request
    And request contains "account_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/saas-integrations
  Scenario: Update an OpenAI Compliance integration account returns "Bad Request" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "OpenAIComplianceIntegration" API
    And operation "UpdateOpenAIComplianceIntegrationAccount" enabled
    And new "UpdateOpenAIComplianceIntegrationAccount" request
    And request contains "account_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"name": "openai-compliance-acme", "authentication": {"auth_type": "bearer_token", "token": "your-token"}, "settings": {"openai_compliance_workspace_id": "11111111-aaaa-bbbb-cccc-dddddddddddd"}, "dataflows": {"openai-compliance-audit-logs": {"enabled": true}, "openai-compliance-auth-logs": {"enabled": true}, "openai-compliance-app-auth-logs": {"enabled": true}, "openai-compliance-codex-security-logs": {"enabled": true}, "openai-compliance-app-logs": {"enabled": true}, "openai-compliance-codex-logs": {"enabled": true}, "openai-compliance-conversation-messages": {"enabled": true}, "openai-compliance-agent-console": {"enabled": true}}}, "id": "6d4a9e13-2b7c-4f85-a1e9-3c0b8d5f7a26", "type": "integration-account"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/saas-integrations
  Scenario: Update an OpenAI Compliance integration account returns "Not Found" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "OpenAIComplianceIntegration" API
    And operation "UpdateOpenAIComplianceIntegrationAccount" enabled
    And new "UpdateOpenAIComplianceIntegrationAccount" request
    And request contains "account_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"name": "openai-compliance-acme", "authentication": {"auth_type": "bearer_token", "token": "your-token"}, "settings": {"openai_compliance_workspace_id": "11111111-aaaa-bbbb-cccc-dddddddddddd"}, "dataflows": {"openai-compliance-audit-logs": {"enabled": true}, "openai-compliance-auth-logs": {"enabled": true}, "openai-compliance-app-auth-logs": {"enabled": true}, "openai-compliance-codex-security-logs": {"enabled": true}, "openai-compliance-app-logs": {"enabled": true}, "openai-compliance-codex-logs": {"enabled": true}, "openai-compliance-conversation-messages": {"enabled": true}, "openai-compliance-agent-console": {"enabled": true}}}, "id": "6d4a9e13-2b7c-4f85-a1e9-3c0b8d5f7a26", "type": "integration-account"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/saas-integrations
  Scenario: Update an OpenAI Compliance integration account returns "OK" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "OpenAIComplianceIntegration" API
    And operation "UpdateOpenAIComplianceIntegrationAccount" enabled
    And new "UpdateOpenAIComplianceIntegrationAccount" request
    And request contains "account_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"name": "openai-compliance-acme", "authentication": {"auth_type": "bearer_token", "token": "your-token"}, "settings": {"openai_compliance_workspace_id": "11111111-aaaa-bbbb-cccc-dddddddddddd"}, "dataflows": {"openai-compliance-audit-logs": {"enabled": true}, "openai-compliance-auth-logs": {"enabled": true}, "openai-compliance-app-auth-logs": {"enabled": true}, "openai-compliance-codex-security-logs": {"enabled": true}, "openai-compliance-app-logs": {"enabled": true}, "openai-compliance-codex-logs": {"enabled": true}, "openai-compliance-conversation-messages": {"enabled": true}, "openai-compliance-agent-console": {"enabled": true}}}, "id": "6d4a9e13-2b7c-4f85-a1e9-3c0b8d5f7a26", "type": "integration-account"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/saas-integrations
  Scenario: Update an OpenAI Compliance integration account returns "The server cannot process the request because it contains invalid data." response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "OpenAIComplianceIntegration" API
    And operation "UpdateOpenAIComplianceIntegrationAccount" enabled
    And new "UpdateOpenAIComplianceIntegrationAccount" request
    And request contains "account_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"name": "openai-compliance-acme", "authentication": {"auth_type": "bearer_token", "token": "your-token"}, "settings": {"openai_compliance_workspace_id": "11111111-aaaa-bbbb-cccc-dddddddddddd"}, "dataflows": {"openai-compliance-audit-logs": {"enabled": true}, "openai-compliance-auth-logs": {"enabled": true}, "openai-compliance-app-auth-logs": {"enabled": true}, "openai-compliance-codex-security-logs": {"enabled": true}, "openai-compliance-app-logs": {"enabled": true}, "openai-compliance-codex-logs": {"enabled": true}, "openai-compliance-conversation-messages": {"enabled": true}, "openai-compliance-agent-console": {"enabled": true}}}, "id": "6d4a9e13-2b7c-4f85-a1e9-3c0b8d5f7a26", "type": "integration-account"}}
    When the request is sent
    Then the response status is 422 The server cannot process the request because it contains invalid data.

  @generated @skip @team:ddoghq/saas-integrations
  Scenario: Delete an OpenAI Compliance integration account returns "Bad Request" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "OpenAIComplianceIntegration" API
    And operation "DeleteOpenAIComplianceIntegrationAccount" enabled
    And new "DeleteOpenAIComplianceIntegrationAccount" request
    And request contains "account_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/saas-integrations
  Scenario: Delete an OpenAI Compliance integration account returns "Not Found" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "OpenAIComplianceIntegration" API
    And operation "DeleteOpenAIComplianceIntegrationAccount" enabled
    And new "DeleteOpenAIComplianceIntegrationAccount" request
    And request contains "account_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/saas-integrations
  Scenario: Delete an OpenAI Compliance integration account returns "OK" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "OpenAIComplianceIntegration" API
    And operation "DeleteOpenAIComplianceIntegrationAccount" enabled
    And new "DeleteOpenAIComplianceIntegrationAccount" request
    And request contains "account_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK
