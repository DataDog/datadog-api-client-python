@endpoint(azure-openai-integration) @endpoint(azure-openai-integration-v2)
Feature: Azure OpenAI Integration
  Manage your Datadog Azure OpenAI integration accounts and account
  resources directly through the Datadog API. See the [Azure OpenAI
  integration page](https://docs.datadoghq.com/integrations/azure-openai/)
  for more information.

  @generated @skip @team:ddoghq/saas-integrations
  Scenario: List Azure OpenAI integration accounts returns "Bad Request" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "AzureOpenAIIntegration" API
    And operation "ListAzureOpenAIIntegrationAccounts" enabled
    And new "ListAzureOpenAIIntegrationAccounts" request
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/saas-integrations
  Scenario: List Azure OpenAI integration accounts returns "Not Found" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "AzureOpenAIIntegration" API
    And operation "ListAzureOpenAIIntegrationAccounts" enabled
    And new "ListAzureOpenAIIntegrationAccounts" request
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/saas-integrations
  Scenario: List Azure OpenAI integration accounts returns "OK" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "AzureOpenAIIntegration" API
    And operation "ListAzureOpenAIIntegrationAccounts" enabled
    And new "ListAzureOpenAIIntegrationAccounts" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/saas-integrations
  Scenario: Create an Azure OpenAI integration account returns "Bad Request" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "AzureOpenAIIntegration" API
    And operation "CreateAzureOpenAIIntegrationAccount" enabled
    And new "CreateAzureOpenAIIntegrationAccount" request
    And body with value {"data": {"attributes": {"name": "azure-openai-acme", "authentication": {"auth_type": "bearer_token", "token": "your-token"}, "settings": {"resource_id": "my-openai-resource", "deployment_id": "gpt-4o-evaluations", "model_version": "2024-08-01-preview"}}, "type": "integration-account"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/saas-integrations
  Scenario: Create an Azure OpenAI integration account returns "Created" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "AzureOpenAIIntegration" API
    And operation "CreateAzureOpenAIIntegrationAccount" enabled
    And new "CreateAzureOpenAIIntegrationAccount" request
    And body with value {"data": {"attributes": {"name": "azure-openai-acme", "authentication": {"auth_type": "bearer_token", "token": "your-token"}, "settings": {"resource_id": "my-openai-resource", "deployment_id": "gpt-4o-evaluations", "model_version": "2024-08-01-preview"}}, "type": "integration-account"}}
    When the request is sent
    Then the response status is 201 Created

  @generated @skip @team:ddoghq/saas-integrations
  Scenario: Create an Azure OpenAI integration account returns "Not Found" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "AzureOpenAIIntegration" API
    And operation "CreateAzureOpenAIIntegrationAccount" enabled
    And new "CreateAzureOpenAIIntegrationAccount" request
    And body with value {"data": {"attributes": {"name": "azure-openai-acme", "authentication": {"auth_type": "bearer_token", "token": "your-token"}, "settings": {"resource_id": "my-openai-resource", "deployment_id": "gpt-4o-evaluations", "model_version": "2024-08-01-preview"}}, "type": "integration-account"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/saas-integrations
  Scenario: Create an Azure OpenAI integration account returns "The server cannot process the request because it contains invalid data." response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "AzureOpenAIIntegration" API
    And operation "CreateAzureOpenAIIntegrationAccount" enabled
    And new "CreateAzureOpenAIIntegrationAccount" request
    And body with value {"data": {"attributes": {"name": "azure-openai-acme", "authentication": {"auth_type": "bearer_token", "token": "your-token"}, "settings": {"resource_id": "my-openai-resource", "deployment_id": "gpt-4o-evaluations", "model_version": "2024-08-01-preview"}}, "type": "integration-account"}}
    When the request is sent
    Then the response status is 422 The server cannot process the request because it contains invalid data.

  @generated @skip @team:ddoghq/saas-integrations
  Scenario: Get an Azure OpenAI integration account returns "Bad Request" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "AzureOpenAIIntegration" API
    And operation "GetAzureOpenAIIntegrationAccount" enabled
    And new "GetAzureOpenAIIntegrationAccount" request
    And request contains "account_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/saas-integrations
  Scenario: Get an Azure OpenAI integration account returns "Not Found" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "AzureOpenAIIntegration" API
    And operation "GetAzureOpenAIIntegrationAccount" enabled
    And new "GetAzureOpenAIIntegrationAccount" request
    And request contains "account_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/saas-integrations
  Scenario: Get an Azure OpenAI integration account returns "OK" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "AzureOpenAIIntegration" API
    And operation "GetAzureOpenAIIntegrationAccount" enabled
    And new "GetAzureOpenAIIntegrationAccount" request
    And request contains "account_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/saas-integrations
  Scenario: Update an Azure OpenAI integration account returns "Bad Request" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "AzureOpenAIIntegration" API
    And operation "UpdateAzureOpenAIIntegrationAccount" enabled
    And new "UpdateAzureOpenAIIntegrationAccount" request
    And request contains "account_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"name": "azure-openai-acme", "authentication": {"auth_type": "bearer_token", "token": "your-token"}, "settings": {"resource_id": "my-openai-resource", "deployment_id": "gpt-4o-evaluations", "model_version": "2024-08-01-preview"}}, "id": "9e2b5d71-3c8a-4f16-b7d4-0a6e1c9f2d58", "type": "integration-account"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/saas-integrations
  Scenario: Update an Azure OpenAI integration account returns "Not Found" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "AzureOpenAIIntegration" API
    And operation "UpdateAzureOpenAIIntegrationAccount" enabled
    And new "UpdateAzureOpenAIIntegrationAccount" request
    And request contains "account_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"name": "azure-openai-acme", "authentication": {"auth_type": "bearer_token", "token": "your-token"}, "settings": {"resource_id": "my-openai-resource", "deployment_id": "gpt-4o-evaluations", "model_version": "2024-08-01-preview"}}, "id": "9e2b5d71-3c8a-4f16-b7d4-0a6e1c9f2d58", "type": "integration-account"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/saas-integrations
  Scenario: Update an Azure OpenAI integration account returns "OK" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "AzureOpenAIIntegration" API
    And operation "UpdateAzureOpenAIIntegrationAccount" enabled
    And new "UpdateAzureOpenAIIntegrationAccount" request
    And request contains "account_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"name": "azure-openai-acme", "authentication": {"auth_type": "bearer_token", "token": "your-token"}, "settings": {"resource_id": "my-openai-resource", "deployment_id": "gpt-4o-evaluations", "model_version": "2024-08-01-preview"}}, "id": "9e2b5d71-3c8a-4f16-b7d4-0a6e1c9f2d58", "type": "integration-account"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/saas-integrations
  Scenario: Update an Azure OpenAI integration account returns "The server cannot process the request because it contains invalid data." response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "AzureOpenAIIntegration" API
    And operation "UpdateAzureOpenAIIntegrationAccount" enabled
    And new "UpdateAzureOpenAIIntegrationAccount" request
    And request contains "account_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"name": "azure-openai-acme", "authentication": {"auth_type": "bearer_token", "token": "your-token"}, "settings": {"resource_id": "my-openai-resource", "deployment_id": "gpt-4o-evaluations", "model_version": "2024-08-01-preview"}}, "id": "9e2b5d71-3c8a-4f16-b7d4-0a6e1c9f2d58", "type": "integration-account"}}
    When the request is sent
    Then the response status is 422 The server cannot process the request because it contains invalid data.

  @generated @skip @team:ddoghq/saas-integrations
  Scenario: Delete an Azure OpenAI integration account returns "Bad Request" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "AzureOpenAIIntegration" API
    And operation "DeleteAzureOpenAIIntegrationAccount" enabled
    And new "DeleteAzureOpenAIIntegrationAccount" request
    And request contains "account_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/saas-integrations
  Scenario: Delete an Azure OpenAI integration account returns "Not Found" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "AzureOpenAIIntegration" API
    And operation "DeleteAzureOpenAIIntegrationAccount" enabled
    And new "DeleteAzureOpenAIIntegrationAccount" request
    And request contains "account_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/saas-integrations
  Scenario: Delete an Azure OpenAI integration account returns "OK" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "AzureOpenAIIntegration" API
    And operation "DeleteAzureOpenAIIntegrationAccount" enabled
    And new "DeleteAzureOpenAIIntegrationAccount" request
    And request contains "account_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK
