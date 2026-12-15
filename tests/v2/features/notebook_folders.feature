@endpoint(notebook-folders) @endpoint(notebook-folders-v2)
Feature: Notebook Folders
  Create and manage notebook folders and organize notebooks and nested
  folders.

  Background:
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "NotebookFolders" API

  @skip @team:ddoghq/notebooks-backend
  Scenario: Add a nested folder returns "OK" response
    Given operation "AddFolderItemParent" enabled
    And operation "ListFolderItems" enabled
    And operation "RemoveFolderItemParent" enabled
    And operation "UpdateFolderItemParent" enabled
    And operation "CreateFolder" enabled
    And operation "DeleteFolder" enabled
    And operation "AddFolderItems" enabled
    And operation "GetFolder" enabled
    And operation "ListFolders" enabled
    And operation "RemoveFolderItems" enabled
    And operation "UpdateFolder" enabled
    And there is a valid "folder" in the system
    And there is a valid "destination_folder" in the system
    And new "AddFolderItems" request
    And request contains "folder_id" parameter from "folder.data.id"
    And body with value {"data": [{"type": "folders", "id": "{{ destination_folder.data.id }}"}]}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.id" has the same value as "folder.data.id"
    And the response "data.relationships.items.data" has item with field "id" with value "{{ destination_folder.data.id }}"

  @skip @team:ddoghq/notebooks-backend
  Scenario: Add a parent to a top-level folder returns "OK" response
    Given operation "AddFolderItemParent" enabled
    And operation "ListFolderItems" enabled
    And operation "RemoveFolderItemParent" enabled
    And operation "UpdateFolderItemParent" enabled
    And operation "CreateFolder" enabled
    And operation "DeleteFolder" enabled
    And operation "AddFolderItems" enabled
    And operation "GetFolder" enabled
    And operation "ListFolders" enabled
    And operation "RemoveFolderItems" enabled
    And operation "UpdateFolder" enabled
    And there is a valid "folder" in the system
    And there is a valid "destination_folder" in the system
    And new "AddFolderItemParent" request
    And request contains "item" parameter with value "folder:{{ destination_folder.data.id }}"
    And body with value {"data": {"type": "folders", "id": "{{ folder.data.id }}"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.id" has the same value as "folder.data.id"

  @generated @skip @team:ddoghq/notebooks-backend
  Scenario: Add items to a notebook folder returns "Bad Request" response
    Given operation "AddFolderItems" enabled
    And new "AddFolderItems" request
    And request contains "folder_id" parameter from "REPLACE.ME"
    And body with value {"data": [{"id": "12345", "type": "notebooks"}]}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/notebooks-backend
  Scenario: Add items to a notebook folder returns "Conflict" response
    Given operation "AddFolderItems" enabled
    And new "AddFolderItems" request
    And request contains "folder_id" parameter from "REPLACE.ME"
    And body with value {"data": [{"id": "12345", "type": "notebooks"}]}
    When the request is sent
    Then the response status is 409 Conflict

  @generated @skip @team:ddoghq/notebooks-backend
  Scenario: Add items to a notebook folder returns "Not Found" response
    Given operation "AddFolderItems" enabled
    And new "AddFolderItems" request
    And request contains "folder_id" parameter from "REPLACE.ME"
    And body with value {"data": [{"id": "12345", "type": "notebooks"}]}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/notebooks-backend
  Scenario: Add items to a notebook folder returns "OK" response
    Given operation "AddFolderItems" enabled
    And new "AddFolderItems" request
    And request contains "folder_id" parameter from "REPLACE.ME"
    And body with value {"data": [{"id": "12345", "type": "notebooks"}]}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/notebooks-backend
  Scenario: Add items to a notebook folder returns "Unprocessable Entity" response
    Given operation "AddFolderItems" enabled
    And new "AddFolderItems" request
    And request contains "folder_id" parameter from "REPLACE.ME"
    And body with value {"data": [{"id": "12345", "type": "notebooks"}]}
    When the request is sent
    Then the response status is 422 Unprocessable Entity

  @generated @skip @team:ddoghq/notebooks-backend
  Scenario: Create a notebook folder returns "Bad Request" response
    Given operation "CreateFolder" enabled
    And new "CreateFolder" request
    And body with value {"data": {"attributes": {"description": null, "name": "L"}, "relationships": {"items": {"data": [{"id": "12345", "type": "notebooks"}]}}, "type": "folders"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/notebooks-backend
  Scenario: Create a notebook folder returns "Conflict" response
    Given operation "CreateFolder" enabled
    And new "CreateFolder" request
    And body with value {"data": {"attributes": {"description": null, "name": "L"}, "relationships": {"items": {"data": [{"id": "12345", "type": "notebooks"}]}}, "type": "folders"}}
    When the request is sent
    Then the response status is 409 Conflict

  @generated @skip @team:ddoghq/notebooks-backend
  Scenario: Create a notebook folder returns "Created" response
    Given operation "CreateFolder" enabled
    And new "CreateFolder" request
    And body with value {"data": {"attributes": {"description": null, "name": "L"}, "relationships": {"items": {"data": [{"id": "12345", "type": "notebooks"}]}}, "type": "folders"}}
    When the request is sent
    Then the response status is 201 Created

  @generated @skip @team:ddoghq/notebooks-backend
  Scenario: Create a notebook folder returns "Not Found" response
    Given operation "CreateFolder" enabled
    And new "CreateFolder" request
    And body with value {"data": {"attributes": {"description": null, "name": "L"}, "relationships": {"items": {"data": [{"id": "12345", "type": "notebooks"}]}}, "type": "folders"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/notebooks-backend
  Scenario: Create a notebook folder returns "Unprocessable Entity" response
    Given operation "CreateFolder" enabled
    And new "CreateFolder" request
    And body with value {"data": {"attributes": {"description": null, "name": "L"}, "relationships": {"items": {"data": [{"id": "12345", "type": "notebooks"}]}}, "type": "folders"}}
    When the request is sent
    Then the response status is 422 Unprocessable Entity

  @generated @skip @team:ddoghq/notebooks-backend
  Scenario: Delete a notebook folder returns "Conflict" response
    Given operation "DeleteFolder" enabled
    And new "DeleteFolder" request
    And request contains "folder_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 409 Conflict

  @skip @team:ddoghq/notebooks-backend
  Scenario: Delete a notebook folder returns "No Content" response
    Given operation "AddFolderItemParent" enabled
    And operation "ListFolderItems" enabled
    And operation "RemoveFolderItemParent" enabled
    And operation "UpdateFolderItemParent" enabled
    And operation "CreateFolder" enabled
    And operation "DeleteFolder" enabled
    And operation "AddFolderItems" enabled
    And operation "GetFolder" enabled
    And operation "ListFolders" enabled
    And operation "RemoveFolderItems" enabled
    And operation "UpdateFolder" enabled
    And there is a valid "folder" in the system
    And new "DeleteFolder" request
    And request contains "folder_id" parameter from "folder.data.id"
    When the request is sent
    Then the response status is 204 No Content

  @generated @skip @team:ddoghq/notebooks-backend
  Scenario: Delete a notebook folder returns "Not Found" response
    Given operation "DeleteFolder" enabled
    And new "DeleteFolder" request
    And request contains "folder_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/notebooks-backend
  Scenario: Delete a notebook folder returns "Unprocessable Entity" response
    Given operation "DeleteFolder" enabled
    And new "DeleteFolder" request
    And request contains "folder_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 422 Unprocessable Entity

  @generated @skip @team:ddoghq/notebooks-backend
  Scenario: Detach an item from its parent folder returns "Bad Request" response
    Given operation "RemoveFolderItemParent" enabled
    And new "RemoveFolderItemParent" request
    And request contains "item" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/notebooks-backend
  Scenario: Detach an item from its parent folder returns "Conflict" response
    Given operation "RemoveFolderItemParent" enabled
    And new "RemoveFolderItemParent" request
    And request contains "item" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 409 Conflict

  @generated @skip @team:ddoghq/notebooks-backend
  Scenario: Detach an item from its parent folder returns "Not Found" response
    Given operation "RemoveFolderItemParent" enabled
    And new "RemoveFolderItemParent" request
    And request contains "item" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/notebooks-backend
  Scenario: Detach an item from its parent folder returns "OK" response
    Given operation "RemoveFolderItemParent" enabled
    And new "RemoveFolderItemParent" request
    And request contains "item" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/notebooks-backend
  Scenario: Detach an item from its parent folder returns "Unprocessable Entity" response
    Given operation "RemoveFolderItemParent" enabled
    And new "RemoveFolderItemParent" request
    And request contains "item" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 422 Unprocessable Entity

  @generated @skip @team:ddoghq/notebooks-backend
  Scenario: Get a notebook folder returns "Bad Request" response
    Given operation "GetFolder" enabled
    And new "GetFolder" request
    And request contains "folder_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/notebooks-backend
  Scenario: Get a notebook folder returns "Not Found" response
    Given operation "GetFolder" enabled
    And new "GetFolder" request
    And request contains "folder_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/notebooks-backend
  Scenario: Get a notebook folder returns "OK" response
    Given operation "GetFolder" enabled
    And new "GetFolder" request
    And request contains "folder_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @skip @team:ddoghq/notebooks-backend
  Scenario: Get a notebook folder with direct contents returns "OK" response
    Given operation "AddFolderItemParent" enabled
    And operation "ListFolderItems" enabled
    And operation "RemoveFolderItemParent" enabled
    And operation "UpdateFolderItemParent" enabled
    And operation "CreateFolder" enabled
    And operation "DeleteFolder" enabled
    And operation "AddFolderItems" enabled
    And operation "GetFolder" enabled
    And operation "ListFolders" enabled
    And operation "RemoveFolderItems" enabled
    And operation "UpdateFolder" enabled
    And there is a valid "folder" in the system
    And there is a valid "destination_folder" in the system
    And the "folder" contains the "destination_folder"
    And new "GetFolder" request
    And request contains "folder_id" parameter from "folder.data.id"
    And request contains "include" parameter with value "items"
    When the request is sent
    Then the response status is 200 OK
    And the response "data.id" has the same value as "folder.data.id"
    And the response "data.relationships.items.data" has item with field "id" with value "{{ destination_folder.data.id }}"
    And the response "included" has item with field "id" with value "{{ destination_folder.data.id }}"

  @generated @skip @team:ddoghq/notebooks-backend
  Scenario: List items in a notebook folder returns "Bad Request" response
    Given operation "ListFolderItems" enabled
    And new "ListFolderItems" request
    And request contains "folder_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/notebooks-backend
  Scenario: List items in a notebook folder returns "Not Found" response
    Given operation "ListFolderItems" enabled
    And new "ListFolderItems" request
    And request contains "folder_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @skip @team:ddoghq/notebooks-backend
  Scenario: List items in a notebook folder returns "OK" response
    Given operation "AddFolderItemParent" enabled
    And operation "ListFolderItems" enabled
    And operation "RemoveFolderItemParent" enabled
    And operation "UpdateFolderItemParent" enabled
    And operation "CreateFolder" enabled
    And operation "DeleteFolder" enabled
    And operation "AddFolderItems" enabled
    And operation "GetFolder" enabled
    And operation "ListFolders" enabled
    And operation "RemoveFolderItems" enabled
    And operation "UpdateFolder" enabled
    And there is a valid "folder" in the system
    And there is a valid "destination_folder" in the system
    And the "folder" contains the "destination_folder"
    And new "ListFolderItems" request
    And request contains "folder_id" parameter from "folder.data.id"
    When the request is sent
    Then the response status is 200 OK
    And the response "data" has item with field "id" with value "{{ destination_folder.data.id }}"

  @generated @skip @team:ddoghq/notebooks-backend
  Scenario: List notebook folders returns "Bad Request" response
    Given operation "ListFolders" enabled
    And new "ListFolders" request
    When the request is sent
    Then the response status is 400 Bad Request

  @skip @team:ddoghq/notebooks-backend
  Scenario: List notebook folders returns "OK" response
    Given operation "AddFolderItemParent" enabled
    And operation "ListFolderItems" enabled
    And operation "RemoveFolderItemParent" enabled
    And operation "UpdateFolderItemParent" enabled
    And operation "CreateFolder" enabled
    And operation "DeleteFolder" enabled
    And operation "AddFolderItems" enabled
    And operation "GetFolder" enabled
    And operation "ListFolders" enabled
    And operation "RemoveFolderItems" enabled
    And operation "UpdateFolder" enabled
    And there is a valid "folder" in the system
    And new "ListFolders" request
    And request contains "filter[q]" parameter from "folder.data.attributes.name"
    When the request is sent
    Then the response status is 200 OK
    And the response "data" has item with field "id" with value "{{ folder.data.id }}"
    And the response "meta.page.total_filtered_count" is equal to 1
    And the response "meta.page.total_count" is equal to 1

  @generated @skip @team:ddoghq/notebooks-backend
  Scenario: Move an item into a notebook folder returns "Bad Request" response
    Given operation "AddFolderItemParent" enabled
    And new "AddFolderItemParent" request
    And request contains "item" parameter from "REPLACE.ME"
    And body with value {"data": {"id": "44444444-4444-4444-8444-444444444444", "type": "folders"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/notebooks-backend
  Scenario: Move an item into a notebook folder returns "Conflict" response
    Given operation "AddFolderItemParent" enabled
    And new "AddFolderItemParent" request
    And request contains "item" parameter from "REPLACE.ME"
    And body with value {"data": {"id": "44444444-4444-4444-8444-444444444444", "type": "folders"}}
    When the request is sent
    Then the response status is 409 Conflict

  @generated @skip @team:ddoghq/notebooks-backend
  Scenario: Move an item into a notebook folder returns "Not Found" response
    Given operation "AddFolderItemParent" enabled
    And new "AddFolderItemParent" request
    And request contains "item" parameter from "REPLACE.ME"
    And body with value {"data": {"id": "44444444-4444-4444-8444-444444444444", "type": "folders"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/notebooks-backend
  Scenario: Move an item into a notebook folder returns "OK" response
    Given operation "AddFolderItemParent" enabled
    And new "AddFolderItemParent" request
    And request contains "item" parameter from "REPLACE.ME"
    And body with value {"data": {"id": "44444444-4444-4444-8444-444444444444", "type": "folders"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/notebooks-backend
  Scenario: Move an item into a notebook folder returns "Unprocessable Entity" response
    Given operation "AddFolderItemParent" enabled
    And new "AddFolderItemParent" request
    And request contains "item" parameter from "REPLACE.ME"
    And body with value {"data": {"id": "44444444-4444-4444-8444-444444444444", "type": "folders"}}
    When the request is sent
    Then the response status is 422 Unprocessable Entity

  @skip @team:ddoghq/notebooks-backend
  Scenario: Remove a nested folder returns "OK" response
    Given operation "AddFolderItemParent" enabled
    And operation "ListFolderItems" enabled
    And operation "RemoveFolderItemParent" enabled
    And operation "UpdateFolderItemParent" enabled
    And operation "CreateFolder" enabled
    And operation "DeleteFolder" enabled
    And operation "AddFolderItems" enabled
    And operation "GetFolder" enabled
    And operation "ListFolders" enabled
    And operation "RemoveFolderItems" enabled
    And operation "UpdateFolder" enabled
    And there is a valid "folder" in the system
    And there is a valid "destination_folder" in the system
    And the "folder" contains the "destination_folder"
    And new "RemoveFolderItems" request
    And request contains "folder_id" parameter from "folder_membership.data.id"
    And body with value {"data": [{"type": "folders", "id": "{{ folder_membership.data.relationships.items.data.0.id }}"}]}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.id" has the same value as "folder.data.id"
    And the response "data.relationships.items.data" has length 0

  @skip @team:ddoghq/notebooks-backend
  Scenario: Remove a nested folder's parent returns "OK" response
    Given operation "AddFolderItemParent" enabled
    And operation "ListFolderItems" enabled
    And operation "RemoveFolderItemParent" enabled
    And operation "UpdateFolderItemParent" enabled
    And operation "CreateFolder" enabled
    And operation "DeleteFolder" enabled
    And operation "AddFolderItems" enabled
    And operation "GetFolder" enabled
    And operation "ListFolders" enabled
    And operation "RemoveFolderItems" enabled
    And operation "UpdateFolder" enabled
    And there is a valid "folder" in the system
    And there is a valid "destination_folder" in the system
    And the "folder" contains the "destination_folder"
    And new "RemoveFolderItemParent" request
    And request contains "item" parameter with value "folder:{{ folder_membership.data.relationships.items.data.0.id }}"
    When the request is sent
    Then the response status is 200 OK
    And the response "data" is equal to null

  @skip @team:ddoghq/notebooks-backend
  Scenario: Remove initial contents from a notebook folder returns empty linkage
    Given operation "AddFolderItemParent" enabled
    And operation "ListFolderItems" enabled
    And operation "RemoveFolderItemParent" enabled
    And operation "UpdateFolderItemParent" enabled
    And operation "CreateFolder" enabled
    And operation "DeleteFolder" enabled
    And operation "AddFolderItems" enabled
    And operation "GetFolder" enabled
    And operation "ListFolders" enabled
    And operation "RemoveFolderItems" enabled
    And operation "UpdateFolder" enabled
    And there is a valid "destination_folder" in the system
    And there is a valid "folder_with_initial_contents" in the system
    And new "RemoveFolderItems" request
    And request contains "folder_id" parameter from "folder_with_initial_contents.data.id"
    And body with value {"data": [{"type": "folders", "id": "{{ destination_folder.data.id }}"}]}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.relationships.items.data" has length 0

  @generated @skip @team:ddoghq/notebooks-backend
  Scenario: Remove items from a notebook folder returns "Bad Request" response
    Given operation "RemoveFolderItems" enabled
    And new "RemoveFolderItems" request
    And request contains "folder_id" parameter from "REPLACE.ME"
    And body with value {"data": [{"id": "12345", "type": "notebooks"}]}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/notebooks-backend
  Scenario: Remove items from a notebook folder returns "Conflict" response
    Given operation "RemoveFolderItems" enabled
    And new "RemoveFolderItems" request
    And request contains "folder_id" parameter from "REPLACE.ME"
    And body with value {"data": [{"id": "12345", "type": "notebooks"}]}
    When the request is sent
    Then the response status is 409 Conflict

  @generated @skip @team:ddoghq/notebooks-backend
  Scenario: Remove items from a notebook folder returns "Not Found" response
    Given operation "RemoveFolderItems" enabled
    And new "RemoveFolderItems" request
    And request contains "folder_id" parameter from "REPLACE.ME"
    And body with value {"data": [{"id": "12345", "type": "notebooks"}]}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/notebooks-backend
  Scenario: Remove items from a notebook folder returns "OK" response
    Given operation "RemoveFolderItems" enabled
    And new "RemoveFolderItems" request
    And request contains "folder_id" parameter from "REPLACE.ME"
    And body with value {"data": [{"id": "12345", "type": "notebooks"}]}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/notebooks-backend
  Scenario: Remove items from a notebook folder returns "Unprocessable Entity" response
    Given operation "RemoveFolderItems" enabled
    And new "RemoveFolderItems" request
    And request contains "folder_id" parameter from "REPLACE.ME"
    And body with value {"data": [{"id": "12345", "type": "notebooks"}]}
    When the request is sent
    Then the response status is 422 Unprocessable Entity

  @skip @team:ddoghq/notebooks-backend
  Scenario: Update a nested folder's parent returns "OK" response
    Given operation "AddFolderItemParent" enabled
    And operation "ListFolderItems" enabled
    And operation "RemoveFolderItemParent" enabled
    And operation "UpdateFolderItemParent" enabled
    And operation "CreateFolder" enabled
    And operation "DeleteFolder" enabled
    And operation "AddFolderItems" enabled
    And operation "GetFolder" enabled
    And operation "ListFolders" enabled
    And operation "RemoveFolderItems" enabled
    And operation "UpdateFolder" enabled
    And there is a valid "folder" in the system
    And there is a valid "destination_folder" in the system
    And there is a valid "target_folder" in the system
    And the "folder" contains the "destination_folder"
    And new "UpdateFolderItemParent" request
    And request contains "item" parameter with value "folder:{{ folder_membership.data.relationships.items.data.0.id }}"
    And body with value {"data": {"type": "folders", "id": "{{ target_folder.data.id }}"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.id" has the same value as "target_folder.data.id"

  @generated @skip @team:ddoghq/notebooks-backend
  Scenario: Update a notebook folder returns "Bad Request" response
    Given operation "UpdateFolder" enabled
    And new "UpdateFolder" request
    And request contains "folder_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"description": null}, "id": "11111111-1111-4111-8111-111111111111", "type": "folders"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/notebooks-backend
  Scenario: Update a notebook folder returns "Not Found" response
    Given operation "UpdateFolder" enabled
    And new "UpdateFolder" request
    And request contains "folder_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"description": null}, "id": "11111111-1111-4111-8111-111111111111", "type": "folders"}}
    When the request is sent
    Then the response status is 404 Not Found

  @skip @team:ddoghq/notebooks-backend
  Scenario: Update a notebook folder returns "OK" response
    Given operation "AddFolderItemParent" enabled
    And operation "ListFolderItems" enabled
    And operation "RemoveFolderItemParent" enabled
    And operation "UpdateFolderItemParent" enabled
    And operation "CreateFolder" enabled
    And operation "DeleteFolder" enabled
    And operation "AddFolderItems" enabled
    And operation "GetFolder" enabled
    And operation "ListFolders" enabled
    And operation "RemoveFolderItems" enabled
    And operation "UpdateFolder" enabled
    And there is a valid "folder" in the system
    And new "UpdateFolder" request
    And request contains "folder_id" parameter from "folder.data.id"
    And body with value {"data": {"type": "folders", "id": "{{ folder.data.id }}", "attributes": {"name": "{{ unique }}", "description": "Updated by the API BDD suite"}}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.id" has the same value as "folder.data.id"
    And the response "data.attributes.description" is equal to "Updated by the API BDD suite"

  @generated @skip @team:ddoghq/notebooks-backend
  Scenario: Update a notebook folder returns "Unprocessable Entity" response
    Given operation "UpdateFolder" enabled
    And new "UpdateFolder" request
    And request contains "folder_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"description": null}, "id": "11111111-1111-4111-8111-111111111111", "type": "folders"}}
    When the request is sent
    Then the response status is 422 Unprocessable Entity

  @skip @team:ddoghq/notebooks-backend
  Scenario: Update a notebook folder with a mismatched ID returns "Unprocessable Entity" response
    Given operation "AddFolderItemParent" enabled
    And operation "ListFolderItems" enabled
    And operation "RemoveFolderItemParent" enabled
    And operation "UpdateFolderItemParent" enabled
    And operation "CreateFolder" enabled
    And operation "DeleteFolder" enabled
    And operation "AddFolderItems" enabled
    And operation "GetFolder" enabled
    And operation "ListFolders" enabled
    And operation "RemoveFolderItems" enabled
    And operation "UpdateFolder" enabled
    And there is a valid "folder" in the system
    And there is a valid "destination_folder" in the system
    And new "UpdateFolder" request
    And request contains "folder_id" parameter from "folder.data.id"
    And body with value {"data": {"type": "folders", "id": "{{ destination_folder.data.id }}", "attributes": {"description": "Mismatched ID"}}}
    When the request is sent
    Then the response status is 422 Unprocessable Entity

  @generated @skip @team:ddoghq/notebooks-backend
  Scenario: Update an item's parent folder returns "Bad Request" response
    Given operation "UpdateFolderItemParent" enabled
    And new "UpdateFolderItemParent" request
    And request contains "item" parameter from "REPLACE.ME"
    And body with value {"data": {"id": "44444444-4444-4444-8444-444444444444", "type": "folders"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/notebooks-backend
  Scenario: Update an item's parent folder returns "Conflict" response
    Given operation "UpdateFolderItemParent" enabled
    And new "UpdateFolderItemParent" request
    And request contains "item" parameter from "REPLACE.ME"
    And body with value {"data": {"id": "44444444-4444-4444-8444-444444444444", "type": "folders"}}
    When the request is sent
    Then the response status is 409 Conflict

  @generated @skip @team:ddoghq/notebooks-backend
  Scenario: Update an item's parent folder returns "Not Found" response
    Given operation "UpdateFolderItemParent" enabled
    And new "UpdateFolderItemParent" request
    And request contains "item" parameter from "REPLACE.ME"
    And body with value {"data": {"id": "44444444-4444-4444-8444-444444444444", "type": "folders"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/notebooks-backend
  Scenario: Update an item's parent folder returns "OK" response
    Given operation "UpdateFolderItemParent" enabled
    And new "UpdateFolderItemParent" request
    And request contains "item" parameter from "REPLACE.ME"
    And body with value {"data": {"id": "44444444-4444-4444-8444-444444444444", "type": "folders"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/notebooks-backend
  Scenario: Update an item's parent folder returns "Unprocessable Entity" response
    Given operation "UpdateFolderItemParent" enabled
    And new "UpdateFolderItemParent" request
    And request contains "item" parameter from "REPLACE.ME"
    And body with value {"data": {"id": "44444444-4444-4444-8444-444444444444", "type": "folders"}}
    When the request is sent
    Then the response status is 422 Unprocessable Entity
