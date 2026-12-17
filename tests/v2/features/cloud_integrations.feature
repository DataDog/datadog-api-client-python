@endpoint(cloud-integrations) @endpoint(cloud-integrations-v2)
Feature: Cloud Integrations
  Manage your Datadog cloud integration accounts and their configuration
  schemas. Read about cloud integrations at
  https://docs.datadoghq.com/integrations/.

  @generated @skip @team:ddoghq/emerging-cloud-integrations
  Scenario: Create a cloud integration account returns "Bad Request" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "CloudIntegrations" API
    And operation "CreateCloudIntegrationAccount" enabled
    And new "CreateCloudIntegrationAccount" request
    And request contains "integration" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"name": "nebius-prod", "settings": {"region": "us-1"}, "secrets": {"access_token": "my-access-token"}}, "type": "account"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/emerging-cloud-integrations
  Scenario: Create a cloud integration account returns "Conflict" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "CloudIntegrations" API
    And operation "CreateCloudIntegrationAccount" enabled
    And new "CreateCloudIntegrationAccount" request
    And request contains "integration" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"name": "nebius-prod", "settings": {"region": "us-1"}, "secrets": {"access_token": "my-access-token"}}, "type": "account"}}
    When the request is sent
    Then the response status is 409 Conflict

  @generated @skip @team:ddoghq/emerging-cloud-integrations
  Scenario: Create a cloud integration account returns "Created" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "CloudIntegrations" API
    And operation "CreateCloudIntegrationAccount" enabled
    And new "CreateCloudIntegrationAccount" request
    And request contains "integration" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"name": "nebius-prod", "settings": {"region": "us-1"}, "secrets": {"access_token": "my-access-token"}}, "type": "account"}}
    When the request is sent
    Then the response status is 201 Created

  @generated @skip @team:ddoghq/emerging-cloud-integrations
  Scenario: Create a cloud integration account returns "Not Found" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "CloudIntegrations" API
    And operation "CreateCloudIntegrationAccount" enabled
    And new "CreateCloudIntegrationAccount" request
    And request contains "integration" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"name": "nebius-prod", "settings": {"region": "us-1"}, "secrets": {"access_token": "my-access-token"}}, "type": "account"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/emerging-cloud-integrations
  Scenario: List cloud integration accounts returns "Bad Request" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "CloudIntegrations" API
    And operation "ListCloudIntegrationAccounts" enabled
    And new "ListCloudIntegrationAccounts" request
    And request contains "integration" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/emerging-cloud-integrations
  Scenario: List cloud integration accounts returns "Not Found" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "CloudIntegrations" API
    And operation "ListCloudIntegrationAccounts" enabled
    And new "ListCloudIntegrationAccounts" request
    And request contains "integration" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/emerging-cloud-integrations
  Scenario: List cloud integration accounts returns "OK" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "CloudIntegrations" API
    And operation "ListCloudIntegrationAccounts" enabled
    And new "ListCloudIntegrationAccounts" request
    And request contains "integration" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/emerging-cloud-integrations
  Scenario: Get a cloud integration account returns "Bad Request" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "CloudIntegrations" API
    And operation "GetCloudIntegrationAccount" enabled
    And new "GetCloudIntegrationAccount" request
    And request contains "integration" parameter from "REPLACE.ME"
    And request contains "account_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/emerging-cloud-integrations
  Scenario: Get a cloud integration account returns "Not Found" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "CloudIntegrations" API
    And operation "GetCloudIntegrationAccount" enabled
    And new "GetCloudIntegrationAccount" request
    And request contains "integration" parameter from "REPLACE.ME"
    And request contains "account_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/emerging-cloud-integrations
  Scenario: Get a cloud integration account returns "OK" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "CloudIntegrations" API
    And operation "GetCloudIntegrationAccount" enabled
    And new "GetCloudIntegrationAccount" request
    And request contains "integration" parameter from "REPLACE.ME"
    And request contains "account_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/emerging-cloud-integrations
  Scenario: Update a cloud integration account returns "Bad Request" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "CloudIntegrations" API
    And operation "UpdateCloudIntegrationAccount" enabled
    And new "UpdateCloudIntegrationAccount" request
    And request contains "integration" parameter from "REPLACE.ME"
    And request contains "account_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"name": "nebius-prod-renamed", "settings": {"region": "us-1"}, "secrets": {"access_token": "my-access-token"}}, "id": "1af25599-a5ca-4885-9aca-f4b7ee3f7e01", "type": "account"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/emerging-cloud-integrations
  Scenario: Update a cloud integration account returns "Not Found" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "CloudIntegrations" API
    And operation "UpdateCloudIntegrationAccount" enabled
    And new "UpdateCloudIntegrationAccount" request
    And request contains "integration" parameter from "REPLACE.ME"
    And request contains "account_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"name": "nebius-prod-renamed", "settings": {"region": "us-1"}, "secrets": {"access_token": "my-access-token"}}, "id": "1af25599-a5ca-4885-9aca-f4b7ee3f7e01", "type": "account"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/emerging-cloud-integrations
  Scenario: Update a cloud integration account returns "OK" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "CloudIntegrations" API
    And operation "UpdateCloudIntegrationAccount" enabled
    And new "UpdateCloudIntegrationAccount" request
    And request contains "integration" parameter from "REPLACE.ME"
    And request contains "account_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"name": "nebius-prod-renamed", "settings": {"region": "us-1"}, "secrets": {"access_token": "my-access-token"}}, "id": "1af25599-a5ca-4885-9aca-f4b7ee3f7e01", "type": "account"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/emerging-cloud-integrations
  Scenario: Delete a cloud integration account returns "Bad Request" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "CloudIntegrations" API
    And operation "DeleteCloudIntegrationAccount" enabled
    And new "DeleteCloudIntegrationAccount" request
    And request contains "integration" parameter from "REPLACE.ME"
    And request contains "account_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/emerging-cloud-integrations
  Scenario: Delete a cloud integration account returns "Not Found" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "CloudIntegrations" API
    And operation "DeleteCloudIntegrationAccount" enabled
    And new "DeleteCloudIntegrationAccount" request
    And request contains "integration" parameter from "REPLACE.ME"
    And request contains "account_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/emerging-cloud-integrations
  Scenario: Delete a cloud integration account returns "OK" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "CloudIntegrations" API
    And operation "DeleteCloudIntegrationAccount" enabled
    And new "DeleteCloudIntegrationAccount" request
    And request contains "integration" parameter from "REPLACE.ME"
    And request contains "account_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/emerging-cloud-integrations
  Scenario: Get a cloud integration account schema returns "Bad Request" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "CloudIntegrations" API
    And operation "GetCloudIntegrationAccountSchema" enabled
    And new "GetCloudIntegrationAccountSchema" request
    And request contains "integration" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/emerging-cloud-integrations
  Scenario: Get a cloud integration account schema returns "Not Found" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "CloudIntegrations" API
    And operation "GetCloudIntegrationAccountSchema" enabled
    And new "GetCloudIntegrationAccountSchema" request
    And request contains "integration" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/emerging-cloud-integrations
  Scenario: Get a cloud integration account schema returns "OK" response
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "CloudIntegrations" API
    And operation "GetCloudIntegrationAccountSchema" enabled
    And new "GetCloudIntegrationAccountSchema" request
    And request contains "integration" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK
