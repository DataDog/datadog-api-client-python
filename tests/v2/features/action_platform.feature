@endpoint(action-platform) @endpoint(action-platform-v2)
Feature: Action Platform
  Manage action connections, saved actions, and catalogs.

  Background:
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "ActionPlatform" API

  @generated @skip @team:ddoghq/action-platform
  Scenario: Create a saved action returns "Bad Request" response
    Given new "CreateActionPlatformSavedAction" request
    And body with value {"data": {"attributes": {"actionDisplayName": "HTTP request", "actionFqn": "com.datadoghq.http.request", "description": "example", "name": "HTTP request", "snippetData": {"actionInputs": [{"name": "url"}], "connectionId": "example"}, "visibility": "USER"}, "type": "snippets"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/action-platform
  Scenario: Create a saved action returns "Not Found" response
    Given new "CreateActionPlatformSavedAction" request
    And body with value {"data": {"attributes": {"actionDisplayName": "HTTP request", "actionFqn": "com.datadoghq.http.request", "description": "example", "name": "HTTP request", "snippetData": {"actionInputs": [{"name": "url"}], "connectionId": "example"}, "visibility": "USER"}, "type": "snippets"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/action-platform
  Scenario: Create a saved action returns "OK" response
    Given new "CreateActionPlatformSavedAction" request
    And body with value {"data": {"attributes": {"actionDisplayName": "HTTP request", "actionFqn": "com.datadoghq.http.request", "description": "example", "name": "HTTP request", "snippetData": {"actionInputs": [{"name": "url"}], "connectionId": "example"}, "visibility": "USER"}, "type": "snippets"}}
    When the request is sent
    Then the response status is 200 OK

  @skip-python @skip-ruby @team:ddoghq/action-platform
  Scenario: Creating a saved action rejects an empty name
    Given new "CreateActionPlatformSavedAction" request
    And body with value {"data":{"type":"snippets","attributes":{"name":"","visibility":"USER","actionFqn":"com.datadoghq.http.request","actionDisplayName":"HTTP request","snippetData":{"actionInputs":[]}}}}
    When the request is sent
    Then the response status is 400 Bad Request




  @generated @skip @team:ddoghq/action-platform
  Scenario: Delete a saved action returns "Bad Request" response
    Given new "DeleteActionPlatformSavedAction" request
    And request contains "saved_action_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/action-platform
  Scenario: Delete a saved action returns "No Content" response
    Given there is a valid "saved_action" in the system
    And new "DeleteActionPlatformSavedAction" request
    And request contains "saved_action_id" parameter from "saved_action.data.id"
    When the request is sent
    Then the response status is 204 No Content

  @generated @skip @team:ddoghq/action-platform
  Scenario: Delete a saved action returns "Not Found" response
    Given new "DeleteActionPlatformSavedAction" request
    And request contains "saved_action_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/action-platform
  Scenario: Get an action bundle manifest
    Given new "GetActionPlatformBundle" request
    And request contains "bundle_name" parameter with value "com.datadoghq.http"
    And request contains "client" parameter with value "WORKFLOWS"
    When the request is sent
    Then the response status is 200 OK
    And the response "data.id" is equal to "com.datadoghq.http"

  @generated @skip @team:ddoghq/action-platform
  Scenario: Get an action bundle manifest returns "Bad Request" response
    Given new "GetActionPlatformBundle" request
    And request contains "bundle_name" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/action-platform
  Scenario: Get an action bundle manifest returns "Not Found" response
    Given new "GetActionPlatformBundle" request
    And request contains "bundle_name" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/action-platform
  Scenario: Get an action bundle manifest returns "OK" response
    Given new "GetActionPlatformBundle" request
    And request contains "bundle_name" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/action-platform
  Scenario: List action bundles returns "Bad Request" response
    Given new "ListActionPlatformBundles" request
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/action-platform
  Scenario: List action bundles returns "Not Found" response
    Given new "ListActionPlatformBundles" request
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/action-platform
  Scenario: List action bundles returns "OK" response
    Given new "ListActionPlatformBundles" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/action-platform
  Scenario: List action connections returns "Bad Request" response
    Given new "ListActionConnections" request
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/action-platform
  Scenario: List action connections returns "Not Found" response
    Given new "ListActionConnections" request
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/action-platform
  Scenario: List action connections returns "OK" response
    Given new "ListActionConnections" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/action-platform
  Scenario: List saved actions returns "Bad Request" response
    Given new "ListActionPlatformSavedActions" request
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/action-platform
  Scenario: List saved actions returns "Not Found" response
    Given new "ListActionPlatformSavedActions" request
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/action-platform
  Scenario: List saved actions returns "OK" response
    Given new "ListActionPlatformSavedActions" request
    When the request is sent
    Then the response status is 200 OK

  @team:ddoghq/action-platform
  Scenario: ListActionConnections returns a collection
    Given new "ListActionConnections" request
    When the request is sent
    Then the response status is 200 OK

  @team:ddoghq/action-platform
  Scenario: ListActionPlatformBundles returns a collection
    Given new "ListActionPlatformBundles" request
    When the request is sent
    Then the response status is 200 OK

  @team:ddoghq/action-platform
  Scenario: ListActionPlatformSavedActions returns a collection
    Given new "ListActionPlatformSavedActions" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/action-platform
  Scenario: Update a saved action returns "Bad Request" response
    Given new "UpdateActionPlatformSavedAction" request
    And request contains "saved_action_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"actionDisplayName": "HTTP request", "actionFqn": "com.datadoghq.http.request", "description": "example", "name": "HTTP request", "snippetData": {"actionInputs": [{"name": "url"}], "connectionId": "example"}, "visibility": "USER"}, "id": "00000000-0000-0000-0000-000000000001", "type": "saved_actions"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/action-platform
  Scenario: Update a saved action returns "Not Found" response
    Given new "UpdateActionPlatformSavedAction" request
    And request contains "saved_action_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"actionDisplayName": "HTTP request", "actionFqn": "com.datadoghq.http.request", "description": "example", "name": "HTTP request", "snippetData": {"actionInputs": [{"name": "url"}], "connectionId": "example"}, "visibility": "USER"}, "id": "00000000-0000-0000-0000-000000000001", "type": "saved_actions"}}
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/action-platform
  Scenario: Update a saved action returns "OK" response
    Given there is a valid "saved_action" in the system
    And new "UpdateActionPlatformSavedAction" request
    And request contains "saved_action_id" parameter from "saved_action.data.id"
    And body with value {"data":{"type":"saved_actions","attributes":{"name":"Updated saved action {{ unique_lower_alnum }}"}}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.id" has the same value as "saved_action.data.id"

  @skip-python @skip-ruby @team:ddoghq/action-platform
  Scenario: Updating a saved action rejects an empty name
    Given new "UpdateActionPlatformSavedAction" request
    And request contains "saved_action_id" parameter with value "00000000-0000-0000-0000-000000000000"
    And body with value {"data":{"type":"saved_actions","attributes":{"name":""}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/action-platform
  Scenario: Updating a saved action selects the resource by its path identifier
    Given there is a valid "saved_action" in the system
    And new "UpdateActionPlatformSavedAction" request
    And request contains "saved_action_id" parameter from "saved_action.data.id"
    And body with value {"data":{"id":"00000000-0000-0000-0000-000000000000","type":"saved_actions","attributes":{"name":"Updated saved action {{ unique_lower_alnum }}"}}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.id" has the same value as "saved_action.data.id"

  @generated @skip @team:ddoghq/action-platform @with-pagination
  Scenario: List action connections returns "OK" response with pagination
    Given new "ListActionConnections" request
    When the request with pagination is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/action-platform @with-pagination
  Scenario: List saved actions returns "OK" response with pagination
    Given new "ListActionPlatformSavedActions" request
    When the request with pagination is sent
    Then the response status is 200 OK
