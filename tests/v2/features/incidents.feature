@endpoint(incidents) @endpoint(incidents-v2)
Feature: Incidents
  Manage incident response, as well as associated attachments, metadata, and
  todos. See the [Incident Management
  page](https://docs.datadoghq.com/service_management/incident_management/)
  for more information.

  Background:
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "Incidents" API

  @team:ddoghq/incident-app
  Scenario: Add commander to an incident returns "OK" response
    Given operation "UpdateIncident" enabled
    And there is a valid "user" in the system
    And there is a valid "incident" in the system
    And new "UpdateIncident" request
    And request contains "incident_id" parameter from "incident.data.id"
    And body with value {"data": {"id": "{{incident.data.id}}", "type": "incidents", "relationships": {"commander_user": {"data": {"id": "{{user.data.id}}", "type": "users"}}}}}
    When the request is sent
    Then the response status is 200 OK

  @skip @team:ddoghq/incident-app
  Scenario: Create an incident impact returns "Bad Request" response
    Given operation "CreateIncidentImpact" enabled
    And new "CreateIncidentImpact" request
    And request contains "incident_id" parameter with value "00000000-0000-0000-0000-000000000000"
    And body with value {"data": {"attributes": {"description": "Service was unavailable for external users", "end_at": "2025-08-29T13:17:00Z", "fields": {"customers_impacted": "all", "products_impacted": ["shopping", "marketing"]}, "start_at": "2025-08-28T13:17:00Z"}, "type": "incident_impacts"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @skip @team:ddoghq/incident-app
  Scenario: Create an incident impact returns "CREATED" response
    Given there is a valid "incident" in the system
    And operation "CreateIncidentImpact" enabled
    And new "CreateIncidentImpact" request
    And request contains "incident_id" parameter from "incident.data.id"
    And body with value {"data": {"type": "incident_impacts", "attributes": {"start_at": "2025-09-12T13:50:00.000Z", "end_at": "2025-09-12T14:50:00.000Z", "description": "Outage in the us-east-1 region"}}}
    When the request is sent
    Then the response status is 201 CREATED
    And the response "data.type" is equal to "incident_impacts"
    And the response "data.relationships.incident.data.id" has the same value as "incident.data.id"

  @skip @team:ddoghq/incident-app
  Scenario: Create an incident impact returns "Not Found" response
    Given operation "CreateIncidentImpact" enabled
    And new "CreateIncidentImpact" request
    And request contains "incident_id" parameter with value "00000000-0000-0000-0000-000000000001"
    And body with value {"data": {"attributes": {"description": "Service was unavailable for external users", "end_at": "2025-08-29T13:17:00Z", "fields": {"customers_impacted": "all", "products_impacted": ["shopping", "marketing"]}, "start_at": "2025-08-28T13:17:00Z"}, "type": "incident_impacts"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: Create an incident integration metadata returns "Bad Request" response
    Given operation "CreateIncidentIntegration" enabled
    And new "CreateIncidentIntegration" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"incident_id": "00000000-aaaa-0000-0000-000000000000", "integration_type": 1, "metadata": {"channels": []}}, "type": "incident_integrations"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/incident-app
  Scenario: Create an incident integration metadata returns "CREATED" response
    Given operation "CreateIncidentIntegration" enabled
    And new "CreateIncidentIntegration" request
    And there is a valid "incident" in the system
    And request contains "incident_id" parameter from "incident.data.id"
    And body with value {"data": {"attributes": {"incident_id": "{{ incident.data.id }}", "integration_type": 1, "metadata": {"channels": [{"channel_id": "C0123456789", "channel_name": "#new-channel", "team_id": "T01234567", "redirect_url": "https://slack.com/app_redirect?channel=C0123456789&team=T01234567"}]}}, "type": "incident_integrations"}}
    When the request is sent
    Then the response status is 201 CREATED
    And the response "data.type" is equal to "incident_integrations"
    And the response "data.attributes.metadata.channels" has length 1
    And the response "data.attributes.metadata.channels[0].channel_name" is equal to "#new-channel"

  @generated @skip @team:ddoghq/incident-app
  Scenario: Create an incident integration metadata returns "Not Found" response
    Given operation "CreateIncidentIntegration" enabled
    And new "CreateIncidentIntegration" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"incident_id": "00000000-aaaa-0000-0000-000000000000", "integration_type": 1, "metadata": {"channels": []}}, "type": "incident_integrations"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: Create an incident notification rule returns "Bad Request" response
    Given operation "CreateIncidentNotificationRule" enabled
    And new "CreateIncidentNotificationRule" request
    And body with value {"data": {"attributes": {"conditions": [{"field": "severity", "values": ["SEV-1", "SEV-2"]}], "enabled": true, "handles": ["@team-email@company.com", "@slack-channel"], "renotify_on": ["status", "severity"], "trigger": "incident_created_trigger", "visibility": "organization"}, "relationships": {"incident_type": {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "incident_types"}}, "notification_template": {"data": {"id": "00000000-0000-0000-0000-000000000001", "type": "notification_templates"}}}, "type": "incident_notification_rules"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Create an incident notification rule returns "Created" response
    Given operation "CreateIncidentNotificationRule" enabled
    And new "CreateIncidentNotificationRule" request
    And body with value {"data": {"attributes": {"conditions": [{"field": "severity", "values": ["SEV-1", "SEV-2"]}], "enabled": true, "handles": ["@team-email@company.com", "@slack-channel"], "renotify_on": ["status", "severity"], "trigger": "incident_created_trigger", "visibility": "organization"}, "relationships": {"incident_type": {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "incident_types"}}, "notification_template": {"data": {"id": "00000000-0000-0000-0000-000000000001", "type": "notification_templates"}}}, "type": "incident_notification_rules"}}
    When the request is sent
    Then the response status is 201 Created

  @generated @skip @team:ddoghq/incident-app
  Scenario: Create an incident notification rule returns "Not Found" response
    Given operation "CreateIncidentNotificationRule" enabled
    And new "CreateIncidentNotificationRule" request
    And body with value {"data": {"attributes": {"conditions": [{"field": "severity", "values": ["SEV-1", "SEV-2"]}], "enabled": true, "handles": ["@team-email@company.com", "@slack-channel"], "renotify_on": ["status", "severity"], "trigger": "incident_created_trigger", "visibility": "organization"}, "relationships": {"incident_type": {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "incident_types"}}, "notification_template": {"data": {"id": "00000000-0000-0000-0000-000000000001", "type": "notification_templates"}}}, "type": "incident_notification_rules"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: Create an incident responder returns "Bad Request" response
    Given operation "CreateIncidentResponder" enabled
    And new "CreateIncidentResponder" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And body with value {"data": {"relationships": {"user": {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "users"}}}, "type": "incident_responders"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Create an incident responder returns "Created" response
    Given operation "CreateIncidentResponder" enabled
    And new "CreateIncidentResponder" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And body with value {"data": {"relationships": {"user": {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "users"}}}, "type": "incident_responders"}}
    When the request is sent
    Then the response status is 201 Created

  @generated @skip @team:ddoghq/incident-app
  Scenario: Create an incident responder returns "Not Found" response
    Given operation "CreateIncidentResponder" enabled
    And new "CreateIncidentResponder" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And body with value {"data": {"relationships": {"user": {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "users"}}}, "type": "incident_responders"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: Create an incident returns "Bad Request" response
    Given operation "CreateIncident" enabled
    And new "CreateIncident" request
    And body with value {"data": {"attributes": {"customer_impact_scope": "Example customer impact scope", "customer_impacted": false, "fields": {"severity": {"type": "dropdown", "value": "SEV-5"}}, "incident_type_uuid": "00000000-0000-0000-0000-000000000000", "initial_cells": [{"cell_type": "markdown", "content": {"content": "An example timeline cell message."}, "important": false}], "is_test": false, "notification_handles": [{"display_name": "Jane Doe", "handle": "@user@email.com"}, {"display_name": "Slack Channel", "handle": "@slack-channel"}, {"display_name": "Incident Workflow", "handle": "@workflow-from-incident"}], "title": "A test incident title"}, "relationships": {"commander_user": {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "users"}}}, "type": "incidents"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/incident-app
  Scenario: Create an incident returns "CREATED" response
    Given there is a valid "user" in the system
    And operation "CreateIncident" enabled
    And new "CreateIncident" request
    And body with value {"data": {"type": "incidents", "attributes": {"title": "{{unique}}", "customer_impacted": false, "fields": {"state": {"type": "dropdown", "value": "resolved"}}}, "relationships": {"commander_user": {"data": {"type": "{{ user.data.type }}", "id": "{{ user.data.id }}"}}}}}
    When the request is sent
    Then the response status is 201 CREATED
    And the response "data.relationships.commander_user.data.id" has the same value as "user.data.id"
    And the response "data.attributes.title" has the same value as "unique"

  @generated @skip @team:ddoghq/incident-app
  Scenario: Create an incident returns "Not Found" response
    Given operation "CreateIncident" enabled
    And new "CreateIncident" request
    And body with value {"data": {"attributes": {"customer_impact_scope": "Example customer impact scope", "customer_impacted": false, "fields": {"severity": {"type": "dropdown", "value": "SEV-5"}}, "incident_type_uuid": "00000000-0000-0000-0000-000000000000", "initial_cells": [{"cell_type": "markdown", "content": {"content": "An example timeline cell message."}, "important": false}], "is_test": false, "notification_handles": [{"display_name": "Jane Doe", "handle": "@user@email.com"}, {"display_name": "Slack Channel", "handle": "@slack-channel"}, {"display_name": "Incident Workflow", "handle": "@workflow-from-incident"}], "title": "A test incident title"}, "relationships": {"commander_user": {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "users"}}}, "type": "incidents"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: Create an incident todo returns "Bad Request" response
    Given operation "CreateIncidentTodo" enabled
    And new "CreateIncidentTodo" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"assignees": ["@test.user@test.com"], "completed": "2023-03-06T22:00:00.000000+00:00", "content": "Restore lost data.", "due_date": "2023-07-10T05:00:00.000000+00:00", "incident_id": "00000000-aaaa-0000-0000-000000000000"}, "type": "incident_todos"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @replay-only @team:ddoghq/incident-app
  Scenario: Create an incident todo returns "CREATED" response
    Given operation "CreateIncidentTodo" enabled
    And new "CreateIncidentTodo" request
    And there is a valid "incident" in the system
    And request contains "incident_id" parameter from "incident.data.id"
    And body with value {"data": {"attributes": {"assignees": ["@test.user@test.com"], "content": "Restore lost data."}, "type": "incident_todos"}}
    When the request is sent
    Then the response status is 201 CREATED
    And the response "data.attributes.assignees" has length 1

  @generated @skip @team:ddoghq/incident-app
  Scenario: Create an incident todo returns "Not Found" response
    Given operation "CreateIncidentTodo" enabled
    And new "CreateIncidentTodo" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"assignees": ["@test.user@test.com"], "completed": "2023-03-06T22:00:00.000000+00:00", "content": "Restore lost data.", "due_date": "2023-07-10T05:00:00.000000+00:00", "incident_id": "00000000-aaaa-0000-0000-000000000000"}, "type": "incident_todos"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: Create an incident todo returns "The organization no longer uses the expected follow-up mode." response
    Given operation "CreateIncidentTodo" enabled
    And new "CreateIncidentTodo" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And body with value {"data": {"type": "incident_todos", "attributes": {"content": "Restore lost data.", "assignees": ["@test.user@test.com"], "completed": "2023-03-06T22:00:00.000000+00:00", "due_date": "2023-07-10T05:00:00.000000+00:00", "incident_id": "00000000-aaaa-0000-0000-000000000000"}}}
    When the request is sent
    Then the response status is 409 The organization no longer uses the expected follow-up mode.

  @generated @skip @team:ddoghq/incident-app
  Scenario: Create an incident type returns "Bad Request" response
    Given operation "CreateIncidentType" enabled
    And new "CreateIncidentType" request
    And body with value {"data": {"attributes": {"configuration": {"allow_incident_deletion": false, "allow_workflows": true, "create_message": "Create an incident here", "editable_timestamps": false, "private_incidents": false, "private_incidents_by_default": false, "slug_source": "default", "test_incidents": true}, "description": "Any incidents that harm (or have the potential to) the confidentiality, integrity, or availability of our data.", "is_default": false, "name": "Security Incident"}, "type": "incident_types"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @skip-terraform-config @skip-validation @team:ddoghq/incident-app
  Scenario: Create an incident type returns "CREATED" response
    Given operation "CreateIncidentType" enabled
    And new "CreateIncidentType" request
    And body with value {"data": {"attributes": {"description": "Any incidents that harm (or have the potential to) the confidentiality, integrity, or availability of our data.", "is_default": false, "name": "Security Incident"}, "type": "incident_types"}}
    When the request is sent
    Then the response status is 201 CREATED

  @generated @skip @team:ddoghq/incident-app
  Scenario: Create an incident type returns "Not Found" response
    Given operation "CreateIncidentType" enabled
    And new "CreateIncidentType" request
    And body with value {"data": {"attributes": {"configuration": {"allow_incident_deletion": false, "allow_workflows": true, "create_message": "Create an incident here", "editable_timestamps": false, "private_incidents": false, "private_incidents_by_default": false, "slug_source": "default", "test_incidents": true}, "description": "Any incidents that harm (or have the potential to) the confidentiality, integrity, or availability of our data.", "is_default": false, "name": "Security Incident"}, "type": "incident_types"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: Create an incident user-defined field returns "Bad Request" response
    Given operation "CreateIncidentUserDefinedField" enabled
    And new "CreateIncidentUserDefinedField" request
    And body with value {"data": {"attributes": {"category": "what_happened", "collected": "active", "default_value": "critical", "display_name": "Root Cause", "name": "root_cause", "ordinal": "1.5", "required": false, "tag_key": "datacenter", "type": 3, "valid_values": [{"description": "A critical severity incident.", "display_name": "Critical", "short_description": "Critical", "value": "critical"}]}, "relationships": {"incident_type": {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "incident_types"}}}, "type": "user_defined_field"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Create an incident user-defined field returns "CREATED" response
    Given operation "CreateIncidentUserDefinedField" enabled
    And new "CreateIncidentUserDefinedField" request
    And body with value {"data": {"attributes": {"category": "what_happened", "collected": "active", "default_value": "critical", "display_name": "Root Cause", "name": "root_cause", "ordinal": "1.5", "required": false, "tag_key": "datacenter", "type": 3, "valid_values": [{"description": "A critical severity incident.", "display_name": "Critical", "short_description": "Critical", "value": "critical"}]}, "relationships": {"incident_type": {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "incident_types"}}}, "type": "user_defined_field"}}
    When the request is sent
    Then the response status is 201 CREATED

  @generated @skip @team:ddoghq/incident-app
  Scenario: Create an incident user-defined field returns "Not Found" response
    Given operation "CreateIncidentUserDefinedField" enabled
    And new "CreateIncidentUserDefinedField" request
    And body with value {"data": {"attributes": {"category": "what_happened", "collected": "active", "default_value": "critical", "display_name": "Root Cause", "name": "root_cause", "ordinal": "1.5", "required": false, "tag_key": "datacenter", "type": 3, "valid_values": [{"description": "A critical severity incident.", "display_name": "Critical", "short_description": "Critical", "value": "critical"}]}, "relationships": {"incident_type": {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "incident_types"}}}, "type": "user_defined_field"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: Create an incident user-defined role returns "Bad Request" response
    Given operation "CreateIncidentUserDefinedRole" enabled
    And new "CreateIncidentUserDefinedRole" request
    And body with value {"data": {"attributes": {"description": "The technical lead for the incident.", "name": "Tech Lead", "policy": {"is_single": true}}, "relationships": {"incident_type": {"data": {"id": "00000000-0000-0000-0000-000000000001", "type": "incident_types"}}}, "type": "incident_user_defined_roles"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Create an incident user-defined role returns "Created" response
    Given operation "CreateIncidentUserDefinedRole" enabled
    And new "CreateIncidentUserDefinedRole" request
    And body with value {"data": {"attributes": {"description": "The technical lead for the incident.", "name": "Tech Lead", "policy": {"is_single": true}}, "relationships": {"incident_type": {"data": {"id": "00000000-0000-0000-0000-000000000001", "type": "incident_types"}}}, "type": "incident_user_defined_roles"}}
    When the request is sent
    Then the response status is 201 Created

  @generated @skip @team:ddoghq/incident-app
  Scenario: Create global incident handle returns "Bad Request" response
    Given operation "CreateGlobalIncidentHandle" enabled
    And new "CreateGlobalIncidentHandle" request
    And body with value {"data": {"attributes": {"fields": {"severity": ["SEV-1"]}, "name": "@incident-sev-1"}, "id": "b2494081-cdf0-4205-b366-4e1dd4fdf0bf", "relationships": {"commander_user": {"data": {"id": "f7b538b1-ed7c-4e84-82de-fdf84a539d40", "type": "incident_types"}}, "incident_type": {"data": {"id": "f7b538b1-ed7c-4e84-82de-fdf84a539d40", "type": "incident_types"}}}, "type": "incidents_handles"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Create global incident handle returns "Created" response
    Given operation "CreateGlobalIncidentHandle" enabled
    And new "CreateGlobalIncidentHandle" request
    And body with value {"data": {"attributes": {"fields": {"severity": ["SEV-1"]}, "name": "@incident-sev-1"}, "id": "b2494081-cdf0-4205-b366-4e1dd4fdf0bf", "relationships": {"commander_user": {"data": {"id": "f7b538b1-ed7c-4e84-82de-fdf84a539d40", "type": "incident_types"}}, "incident_type": {"data": {"id": "f7b538b1-ed7c-4e84-82de-fdf84a539d40", "type": "incident_types"}}}, "type": "incidents_handles"}}
    When the request is sent
    Then the response status is 201 Created

  @skip @team:ddoghq/incident-app
  Scenario: Create incident attachment returns "Bad Request" response
    Given operation "CreateIncidentAttachment" enabled
    And new "CreateIncidentAttachment" request
    And request contains "incident_id" parameter with value "00000000-0000-0000-0000-000000000000"
    And body with value {"data": {"attributes": {"attachment": {"documentUrl": "https://app.datadoghq.com/notebook/123/Postmortem-IR-123", "title": "Postmortem-IR-123"}, "attachment_type": "postmortem"}, "type": "incident_attachments"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/incident-app
  Scenario: Create incident attachment returns "Created" response
    Given operation "CreateIncidentAttachment" enabled
    And there is a valid "incident" in the system
    And new "CreateIncidentAttachment" request
    And request contains "incident_id" parameter from "incident.data.id"
    And body with value {"data": {"attributes": {"attachment": {"documentUrl": "https://app.datadoghq.com/notebook/{{ unique_alnum }}/{{ unique }}", "title": "{{ unique }}"}, "attachment_type": "postmortem"}, "type": "incident_attachments"}}
    When the request is sent
    Then the response status is 201 Created
    And the response "data.type" is equal to "incident_attachments"
    And the response "data.attributes.attachment.title" has the same value as "unique"

  @team:ddoghq/incident-app
  Scenario: Create incident notification rule returns "Bad Request" response
    Given operation "CreateIncidentNotificationRule" enabled
    And new "CreateIncidentNotificationRule" request
    And body with value {"data": {"type": "invalid_type", "attributes": {"conditions": [{"field": "severity", "values": ["SEV-1", "SEV-2"]}], "handles": ["@test-email@company.com"], "visibility": "organization", "trigger": "incident_created_trigger", "enabled": true}, "relationships": {"incident_type": {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "incident_types"}}}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @skip-terraform-config @team:ddoghq/incident-app
  Scenario: Create incident notification rule returns "Created" response
    Given there is a valid "incident_type" in the system
    And operation "CreateIncidentNotificationRule" enabled
    And new "CreateIncidentNotificationRule" request
    And body with value {"data": {"attributes": {"conditions": [{"field": "severity", "values": ["SEV-1", "SEV-2"]}], "handles": ["@test-email@company.com"], "visibility": "organization", "trigger": "incident_created_trigger", "enabled": true}, "relationships": {"incident_type": {"data": {"id": "{{ incident_type.data.id }}", "type": "incident_types"}}}, "type": "incident_notification_rules"}}
    When the request is sent
    Then the response status is 201 Created
    And the response "data.type" is equal to "incident_notification_rules"
    And the response "data.attributes.visibility" is equal to "organization"
    And the response "data.attributes.enabled" is equal to true

  @team:ddoghq/incident-app
  Scenario: Create incident notification template returns "Bad Request" response
    Given operation "CreateIncidentNotificationTemplate" enabled
    And new "CreateIncidentNotificationTemplate" request
    And body with value {"data": {"attributes": {"category": "alert", "content": "An incident has been declared. Please join the incident channel for updates.", "name": "Test Template", "subject": "Incident Alert"}, "type": "invalid_type"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @skip-terraform-config @team:ddoghq/incident-app
  Scenario: Create incident notification template returns "Created" response
    Given there is a valid "incident_type" in the system
    And operation "CreateIncidentNotificationTemplate" enabled
    And new "CreateIncidentNotificationTemplate" request
    And body with value {"data": {"attributes": {"category": "alert", "content": "An incident has been declared.\n\nTitle: Sample Incident Title\nSeverity: SEV-2\nAffected Services: web-service, database-service\nStatus: active\n\nPlease join the incident channel for updates.", "name": "{{ unique }}", "subject": "SEV-2 Incident: Sample Incident Title"}, "relationships": {"incident_type": {"data": {"id": "{{ incident_type.data.id }}", "type": "incident_types"}}}, "type": "notification_templates"}}
    When the request is sent
    Then the response status is 201 Created
    And the response "data.type" is equal to "notification_templates"
    And the response "data.attributes.name" has the same value as "unique"
    And the response "data.attributes.category" is equal to "alert"
    And the response "data.relationships.incident_type.data.id" has the same value as "incident_type.data.id"

  @team:ddoghq/incident-app
  Scenario: Create incident notification template returns "Not Found" response
    Given operation "CreateIncidentNotificationTemplate" enabled
    And new "CreateIncidentNotificationTemplate" request
    And body with value {"data": {"attributes": {"category": "alert", "content": "An incident has been declared. Please join the incident channel for updates.", "name": "Incident Alert Template", "subject": "Incident Alert"}, "relationships": {"incident_type": {"data": {"id": "00000000-1111-2222-3333-444444444444", "type": "incident_types"}}}, "type": "notification_templates"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: Create postmortem template returns "Bad Request" response
    Given operation "CreateIncidentPostmortemTemplate" enabled
    And new "CreateIncidentPostmortemTemplate" request
    And body with value {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "postmortem_templates", "attributes": {"name": "Standard Postmortem Template", "content": "# Overview\n\n# What Happened\n\n# Timeline\n\n# Action Items", "is_default": "2024-01-01T00:00:00+00:00", "location": "datadog_notebooks", "confluence_postmortem_settings": {"account_id": "123456", "space_id": "789012", "parent_id": "345678"}, "google_docs_postmortem_settings": {"account_id": "123456", "parent_folder_id": "789012"}}, "relationships": {"incident_type": {"data": {"id": "00000000-0000-0000-0000-000000000009", "type": "incident_types"}}}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Create postmortem template returns "Created" response
    Given operation "CreateIncidentPostmortemTemplate" enabled
    And new "CreateIncidentPostmortemTemplate" request
    And body with value {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "postmortem_templates", "attributes": {"name": "Standard Postmortem Template", "content": "# Overview\n\n# What Happened\n\n# Timeline\n\n# Action Items", "is_default": "2024-01-01T00:00:00+00:00", "location": "datadog_notebooks", "confluence_postmortem_settings": {"account_id": "123456", "space_id": "789012", "parent_id": "345678"}, "google_docs_postmortem_settings": {"account_id": "123456", "parent_folder_id": "789012"}}, "relationships": {"incident_type": {"data": {"id": "00000000-0000-0000-0000-000000000009", "type": "incident_types"}}}}}
    When the request is sent
    Then the response status is 201 Created

  @generated @skip @team:ddoghq/incident-app
  Scenario: Delete a notification template returns "Bad Request" response
    Given operation "DeleteIncidentNotificationTemplate" enabled
    And new "DeleteIncidentNotificationTemplate" request
    And request contains "id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Delete a notification template returns "No Content" response
    Given operation "DeleteIncidentNotificationTemplate" enabled
    And new "DeleteIncidentNotificationTemplate" request
    And request contains "id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 204 No Content

  @generated @skip @team:ddoghq/incident-app
  Scenario: Delete a notification template returns "Not Found" response
    Given operation "DeleteIncidentNotificationTemplate" enabled
    And new "DeleteIncidentNotificationTemplate" request
    And request contains "id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: Delete an existing incident returns "Bad Request" response
    Given operation "DeleteIncident" enabled
    And new "DeleteIncident" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Delete an existing incident returns "Not Found" response
    Given operation "DeleteIncident" enabled
    And new "DeleteIncident" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/incident-app
  Scenario: Delete an existing incident returns "OK" response
    Given operation "DeleteIncident" enabled
    And there is a valid "incident" in the system
    And new "DeleteIncident" request
    And request contains "incident_id" parameter from "incident.data.id"
    When the request is sent
    Then the response status is 204 OK

  @skip @team:ddoghq/incident-app
  Scenario: Delete an incident impact returns "No Content" response
    Given there is a valid "incident" in the system
    And the "incident" has an "incident_impact"
    And operation "DeleteIncidentImpact" enabled
    And new "DeleteIncidentImpact" request
    And request contains "incident_id" parameter from "incident_impact.data.relationships.incident.data.id"
    And request contains "impact_id" parameter from "incident_impact.data.id"
    When the request is sent
    Then the response status is 204 No Content

  @skip @team:ddoghq/incident-app
  Scenario: Delete an incident impact returns "Not Found" response
    Given operation "DeleteIncidentImpact" enabled
    And new "DeleteIncidentImpact" request
    And request contains "incident_id" parameter with value "00000000-0000-0000-0000-000000000001"
    And request contains "impact_id" parameter with value "00000000-0000-0000-0000-000000000001"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: Delete an incident integration metadata returns "Bad Request" response
    Given operation "DeleteIncidentIntegration" enabled
    And new "DeleteIncidentIntegration" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And request contains "integration_metadata_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Delete an incident integration metadata returns "Not Found" response
    Given operation "DeleteIncidentIntegration" enabled
    And new "DeleteIncidentIntegration" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And request contains "integration_metadata_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/incident-app
  Scenario: Delete an incident integration metadata returns "OK" response
    Given operation "DeleteIncidentIntegration" enabled
    And new "DeleteIncidentIntegration" request
    And there is a valid "incident" in the system
    And request contains "incident_id" parameter from "incident.data.id"
    And the "incident" has an "incident_integration_metadata"
    And request contains "integration_metadata_id" parameter from "incident_integration_metadata.data.id"
    When the request is sent
    Then the response status is 204 OK

  @generated @skip @team:ddoghq/incident-app
  Scenario: Delete an incident notification rule returns "Bad Request" response
    Given operation "DeleteIncidentNotificationRule" enabled
    And new "DeleteIncidentNotificationRule" request
    And request contains "id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Delete an incident notification rule returns "No Content" response
    Given operation "DeleteIncidentNotificationRule" enabled
    And new "DeleteIncidentNotificationRule" request
    And request contains "id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 204 No Content

  @generated @skip @team:ddoghq/incident-app
  Scenario: Delete an incident notification rule returns "Not Found" response
    Given operation "DeleteIncidentNotificationRule" enabled
    And new "DeleteIncidentNotificationRule" request
    And request contains "id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: Delete an incident responder returns "Bad Request" response
    Given operation "DeleteIncidentResponder" enabled
    And new "DeleteIncidentResponder" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And request contains "responder_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Delete an incident responder returns "No Content" response
    Given operation "DeleteIncidentResponder" enabled
    And new "DeleteIncidentResponder" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And request contains "responder_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 204 No Content

  @generated @skip @team:ddoghq/incident-app
  Scenario: Delete an incident responder returns "Not Found" response
    Given operation "DeleteIncidentResponder" enabled
    And new "DeleteIncidentResponder" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And request contains "responder_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: Delete an incident todo returns "Bad Request" response
    Given operation "DeleteIncidentTodo" enabled
    And new "DeleteIncidentTodo" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And request contains "todo_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Delete an incident todo returns "Not Found" response
    Given operation "DeleteIncidentTodo" enabled
    And new "DeleteIncidentTodo" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And request contains "todo_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @replay-only @team:ddoghq/incident-app
  Scenario: Delete an incident todo returns "OK" response
    Given operation "DeleteIncidentTodo" enabled
    And new "DeleteIncidentTodo" request
    And there is a valid "incident" in the system
    And the "incident" has an "incident_todo"
    And request contains "incident_id" parameter from "incident.data.id"
    And request contains "todo_id" parameter from "incident_todo.data.id"
    When the request is sent
    Then the response status is 204 OK

  @generated @skip @team:ddoghq/incident-app
  Scenario: Delete an incident type returns "Bad Request" response
    Given operation "DeleteIncidentType" enabled
    And new "DeleteIncidentType" request
    And request contains "incident_type_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Delete an incident type returns "Not Found" response
    Given operation "DeleteIncidentType" enabled
    And new "DeleteIncidentType" request
    And request contains "incident_type_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @skip-terraform-config @skip-validation @team:ddoghq/incident-app
  Scenario: Delete an incident type returns "OK" response
    Given operation "DeleteIncidentType" enabled
    And new "DeleteIncidentType" request
    And there is a valid "incident_type" in the system
    And request contains "incident_type_id" parameter from "incident_type.data.id"
    When the request is sent
    Then the response status is 204 OK

  @generated @skip @team:ddoghq/incident-app
  Scenario: Delete an incident user-defined field returns "Bad Request" response
    Given operation "DeleteIncidentUserDefinedField" enabled
    And new "DeleteIncidentUserDefinedField" request
    And request contains "field_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Delete an incident user-defined field returns "No Content" response
    Given operation "DeleteIncidentUserDefinedField" enabled
    And new "DeleteIncidentUserDefinedField" request
    And request contains "field_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 204 No Content

  @generated @skip @team:ddoghq/incident-app
  Scenario: Delete an incident user-defined field returns "Not Found" response
    Given operation "DeleteIncidentUserDefinedField" enabled
    And new "DeleteIncidentUserDefinedField" request
    And request contains "field_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: Delete an incident user-defined role returns "Bad Request" response
    Given operation "DeleteIncidentUserDefinedRole" enabled
    And new "DeleteIncidentUserDefinedRole" request
    And request contains "role_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Delete an incident user-defined role returns "No Content" response
    Given operation "DeleteIncidentUserDefinedRole" enabled
    And new "DeleteIncidentUserDefinedRole" request
    And request contains "role_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 204 No Content

  @generated @skip @team:ddoghq/incident-app
  Scenario: Delete an incident user-defined role returns "Not Found" response
    Given operation "DeleteIncidentUserDefinedRole" enabled
    And new "DeleteIncidentUserDefinedRole" request
    And request contains "role_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: Delete global incident handle returns "Bad Request" response
    Given operation "DeleteGlobalIncidentHandle" enabled
    And new "DeleteGlobalIncidentHandle" request
    And request contains "incident_handle_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Delete global incident handle returns "No Content" response
    Given operation "DeleteGlobalIncidentHandle" enabled
    And new "DeleteGlobalIncidentHandle" request
    And request contains "incident_handle_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 204 No Content

  @skip @team:ddoghq/incident-app
  Scenario: Delete incident attachment returns "Bad Request" response
    Given operation "DeleteIncidentAttachment" enabled
    And new "DeleteIncidentAttachment" request
    And request contains "incident_id" parameter with value "00000000-0000-0000-0000-000000000000"
    And request contains "attachment_id" parameter with value "00000000-0000-0000-0000-000000000000"
    When the request is sent
    Then the response status is 400 Bad Request

  @skip @team:ddoghq/incident-app
  Scenario: Delete incident attachment returns "No Content" response
    Given operation "DeleteIncidentAttachment" enabled
    And there is a valid "incident" in the system
    And there is a valid "incident_attachment" in the system
    And new "DeleteIncidentAttachment" request
    And request contains "incident_id" parameter from "incident.data.id"
    And request contains "attachment_id" parameter from "incident_attachment.data.id"
    When the request is sent
    Then the response status is 204 No Content

  @team:ddoghq/incident-app
  Scenario: Delete incident attachment returns "Not Found" response
    Given operation "DeleteIncidentAttachment" enabled
    And new "DeleteIncidentAttachment" request
    And request contains "incident_id" parameter with value "00000000-0000-0000-0000-000000000001"
    And request contains "attachment_id" parameter with value "00000000-0000-0000-0000-000000000001"
    When the request is sent
    Then the response status is 404 Not Found

  @skip-terraform-config @team:ddoghq/incident-app
  Scenario: Delete incident notification rule returns "No Content" response
    Given there is a valid "incident_type" in the system
    And there is a valid "notification_rule" in the system
    And operation "DeleteIncidentNotificationRule" enabled
    And new "DeleteIncidentNotificationRule" request
    And request contains "id" parameter from "notification_rule.data.id"
    When the request is sent
    Then the response status is 204 No Content

  @team:ddoghq/incident-app
  Scenario: Delete incident notification rule returns "Not Found" response
    Given operation "DeleteIncidentNotificationRule" enabled
    And new "DeleteIncidentNotificationRule" request
    And request contains "id" parameter with value "00000000-0000-0000-0000-000000000001"
    When the request is sent
    Then the response status is 404 Not Found

  @skip-terraform-config @team:ddoghq/incident-app
  Scenario: Delete incident notification template returns "No Content" response
    Given there is a valid "incident_type" in the system
    And there is a valid "notification_template" in the system
    And operation "DeleteIncidentNotificationTemplate" enabled
    And new "DeleteIncidentNotificationTemplate" request
    And request contains "id" parameter from "notification_template.data.id"
    When the request is sent
    Then the response status is 204 No Content

  @generated @skip @team:ddoghq/incident-app
  Scenario: Delete postmortem template returns "Bad Request" response
    Given operation "DeleteIncidentPostmortemTemplate" enabled
    And new "DeleteIncidentPostmortemTemplate" request
    And request contains "template_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Delete postmortem template returns "No Content" response
    Given operation "DeleteIncidentPostmortemTemplate" enabled
    And new "DeleteIncidentPostmortemTemplate" request
    And request contains "template_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 204 No Content

  @generated @skip @team:ddoghq/incident-app
  Scenario: Delete postmortem template returns "Not Found" response
    Given operation "DeleteIncidentPostmortemTemplate" enabled
    And new "DeleteIncidentPostmortemTemplate" request
    And request contains "template_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: Get a list of an incident's integration metadata returns "Bad Request" response
    Given operation "ListIncidentIntegrations" enabled
    And new "ListIncidentIntegrations" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Get a list of an incident's integration metadata returns "Not Found" response
    Given operation "ListIncidentIntegrations" enabled
    And new "ListIncidentIntegrations" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/incident-app
  Scenario: Get a list of an incident's integration metadata returns "OK" response
    Given operation "ListIncidentIntegrations" enabled
    And new "ListIncidentIntegrations" request
    And there is a valid "incident" in the system
    And request contains "incident_id" parameter from "incident.data.id"
    And the "incident" has an "incident_integration_metadata"
    When the request is sent
    Then the response status is 200 OK
    And the response "data[0].attributes.metadata.channels[0].channel_name" is equal to "#example-channel-name"

  @generated @skip @team:ddoghq/incident-app
  Scenario: Get a list of an incident's todos returns "Bad Request" response
    Given operation "ListIncidentTodos" enabled
    And new "ListIncidentTodos" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Get a list of an incident's todos returns "Not Found" response
    Given operation "ListIncidentTodos" enabled
    And new "ListIncidentTodos" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @replay-only @team:ddoghq/incident-app
  Scenario: Get a list of an incident's todos returns "OK" response
    Given operation "ListIncidentTodos" enabled
    And new "ListIncidentTodos" request
    And there is a valid "incident" in the system
    And the "incident" has an "incident_todo"
    And request contains "incident_id" parameter from "incident.data.id"
    When the request is sent
    Then the response status is 200 OK
    And the response "data" has length 1
    And the response "data[0].attributes.assignees" has length 2
    And the response "data[0].attributes.content" is equal to "Follow up with customer about the impact they saw."

  @generated @skip @team:ddoghq/incident-app
  Scenario: Get a list of incident types returns "Bad Request" response
    Given operation "ListIncidentTypes" enabled
    And new "ListIncidentTypes" request
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Get a list of incident types returns "OK" response
    Given operation "ListIncidentTypes" enabled
    And new "ListIncidentTypes" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/incident-app
  Scenario: Get a list of incident user-defined fields returns "Bad Request" response
    Given operation "ListIncidentUserDefinedFields" enabled
    And new "ListIncidentUserDefinedFields" request
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Get a list of incident user-defined fields returns "OK" response
    Given operation "ListIncidentUserDefinedFields" enabled
    And new "ListIncidentUserDefinedFields" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/incident-app
  Scenario: Get a list of incidents returns "Bad Request" response
    Given operation "ListIncidents" enabled
    And new "ListIncidents" request
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Get a list of incidents returns "Not Found" response
    Given operation "ListIncidents" enabled
    And new "ListIncidents" request
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/incident-app
  Scenario: Get a list of incidents returns "OK" response
    Given operation "ListIncidents" enabled
    And there is a valid "incident" in the system
    And new "ListIncidents" request
    When the request is sent
    Then the response status is 200 OK
    And the response "data[0].type" is equal to "incidents"

  @replay-only @skip-validation @team:ddoghq/incident-app @with-pagination
  Scenario: Get a list of incidents returns "OK" response with pagination
    Given operation "ListIncidents" enabled
    And new "ListIncidents" request
    And request contains "page[size]" parameter with value 2
    When the request with pagination is sent
    Then the response status is 200 OK
    And the response has 3 items

  @generated @skip @team:ddoghq/incident-app
  Scenario: Get an incident notification rule returns "Bad Request" response
    Given operation "GetIncidentNotificationRule" enabled
    And new "GetIncidentNotificationRule" request
    And request contains "id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Get an incident notification rule returns "Not Found" response
    Given operation "GetIncidentNotificationRule" enabled
    And new "GetIncidentNotificationRule" request
    And request contains "id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: Get an incident notification rule returns "OK" response
    Given operation "GetIncidentNotificationRule" enabled
    And new "GetIncidentNotificationRule" request
    And request contains "id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/incident-app
  Scenario: Get an incident responder returns "Bad Request" response
    Given operation "GetIncidentResponder" enabled
    And new "GetIncidentResponder" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And request contains "responder_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Get an incident responder returns "Not Found" response
    Given operation "GetIncidentResponder" enabled
    And new "GetIncidentResponder" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And request contains "responder_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: Get an incident responder returns "OK" response
    Given operation "GetIncidentResponder" enabled
    And new "GetIncidentResponder" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And request contains "responder_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/incident-app
  Scenario: Get an incident user-defined field returns "Not Found" response
    Given operation "GetIncidentUserDefinedField" enabled
    And new "GetIncidentUserDefinedField" request
    And request contains "field_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: Get an incident user-defined field returns "OK" response
    Given operation "GetIncidentUserDefinedField" enabled
    And new "GetIncidentUserDefinedField" request
    And request contains "field_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/incident-app
  Scenario: Get an incident user-defined role returns "Bad Request" response
    Given operation "GetIncidentUserDefinedRole" enabled
    And new "GetIncidentUserDefinedRole" request
    And request contains "role_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Get an incident user-defined role returns "Not Found" response
    Given operation "GetIncidentUserDefinedRole" enabled
    And new "GetIncidentUserDefinedRole" request
    And request contains "role_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: Get an incident user-defined role returns "OK" response
    Given operation "GetIncidentUserDefinedRole" enabled
    And new "GetIncidentUserDefinedRole" request
    And request contains "role_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/incident-app
  Scenario: Get global incident settings returns "Bad Request" response
    Given operation "GetGlobalIncidentSettings" enabled
    And new "GetGlobalIncidentSettings" request
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Get global incident settings returns "OK" response
    Given operation "GetGlobalIncidentSettings" enabled
    And new "GetGlobalIncidentSettings" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/incident-app
  Scenario: Get incident integration metadata details returns "Bad Request" response
    Given operation "GetIncidentIntegration" enabled
    And new "GetIncidentIntegration" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And request contains "integration_metadata_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Get incident integration metadata details returns "Not Found" response
    Given operation "GetIncidentIntegration" enabled
    And new "GetIncidentIntegration" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And request contains "integration_metadata_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/incident-app
  Scenario: Get incident integration metadata details returns "OK" response
    Given operation "GetIncidentIntegration" enabled
    And new "GetIncidentIntegration" request
    And there is a valid "incident" in the system
    And request contains "incident_id" parameter from "incident.data.id"
    And the "incident" has an "incident_integration_metadata"
    And request contains "integration_metadata_id" parameter from "incident_integration_metadata.data.id"
    When the request is sent
    Then the response status is 200 OK

  @team:ddoghq/incident-app
  Scenario: Get incident notification rule returns "Not Found" response
    Given operation "GetIncidentNotificationRule" enabled
    And new "GetIncidentNotificationRule" request
    And request contains "id" parameter with value "00000000-0000-0000-0000-000000000001"
    When the request is sent
    Then the response status is 404 Not Found

  @skip-terraform-config @team:ddoghq/incident-app
  Scenario: Get incident notification rule returns "OK" response
    Given there is a valid "incident_type" in the system
    And there is a valid "notification_rule" in the system
    And operation "GetIncidentNotificationRule" enabled
    And new "GetIncidentNotificationRule" request
    And request contains "id" parameter from "notification_rule.data.id"
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "incident_notification_rules"
    And the response "data.id" has the same value as "notification_rule.data.id"

  @generated @skip @team:ddoghq/incident-app
  Scenario: Get incident notification template returns "Bad Request" response
    Given operation "GetIncidentNotificationTemplate" enabled
    And new "GetIncidentNotificationTemplate" request
    And request contains "id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Get incident notification template returns "Not Found" response
    Given operation "GetIncidentNotificationTemplate" enabled
    And new "GetIncidentNotificationTemplate" request
    And request contains "id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @skip-terraform-config @team:ddoghq/incident-app
  Scenario: Get incident notification template returns "OK" response
    Given there is a valid "incident_type" in the system
    And there is a valid "notification_template" in the system
    And operation "GetIncidentNotificationTemplate" enabled
    And new "GetIncidentNotificationTemplate" request
    And request contains "id" parameter from "notification_template.data.id"
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "notification_templates"
    And the response "data.id" has the same value as "notification_template.data.id"
    And the response "data" has field "attributes"
    And the response "data" has field "relationships"

  @generated @skip @team:ddoghq/incident-app
  Scenario: Get incident todo details returns "Bad Request" response
    Given operation "GetIncidentTodo" enabled
    And new "GetIncidentTodo" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And request contains "todo_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Get incident todo details returns "Not Found" response
    Given operation "GetIncidentTodo" enabled
    And new "GetIncidentTodo" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And request contains "todo_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @replay-only @team:ddoghq/incident-app
  Scenario: Get incident todo details returns "OK" response
    Given operation "GetIncidentTodo" enabled
    And new "GetIncidentTodo" request
    And there is a valid "incident" in the system
    And the "incident" has an "incident_todo"
    And request contains "incident_id" parameter from "incident.data.id"
    And request contains "todo_id" parameter from "incident_todo.data.id"
    When the request is sent
    Then the response status is 200 OK
    And the response "data.attributes.assignees" has length 2
    And the response "data.attributes.content" is equal to "Follow up with customer about the impact they saw."

  @generated @skip @team:ddoghq/incident-app
  Scenario: Get incident type details returns "Bad Request" response
    Given operation "GetIncidentType" enabled
    And new "GetIncidentType" request
    And request contains "incident_type_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Get incident type details returns "Not Found" response
    Given operation "GetIncidentType" enabled
    And new "GetIncidentType" request
    And request contains "incident_type_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: Get incident type details returns "OK" response
    Given operation "GetIncidentType" enabled
    And new "GetIncidentType" request
    And request contains "incident_type_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/incident-app
  Scenario: Get postmortem template returns "Bad Request" response
    Given operation "GetIncidentPostmortemTemplate" enabled
    And new "GetIncidentPostmortemTemplate" request
    And request contains "template_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Get postmortem template returns "Not Found" response
    Given operation "GetIncidentPostmortemTemplate" enabled
    And new "GetIncidentPostmortemTemplate" request
    And request contains "template_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: Get postmortem template returns "OK" response
    Given operation "GetIncidentPostmortemTemplate" enabled
    And new "GetIncidentPostmortemTemplate" request
    And request contains "template_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/incident-app
  Scenario: Get the details of an incident returns "Bad Request" response
    Given operation "GetIncident" enabled
    And new "GetIncident" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Get the details of an incident returns "Not Found" response
    Given operation "GetIncident" enabled
    And new "GetIncident" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/incident-app
  Scenario: Get the details of an incident returns "OK" response
    Given operation "GetIncident" enabled
    And there is a valid "incident" in the system
    And new "GetIncident" request
    And request contains "incident_id" parameter from "incident.data.id"
    When the request is sent
    Then the response status is 200 OK
    And the response "data.attributes.title" has the same value as "incident.data.attributes.title"

  @generated @skip @team:ddoghq/incident-app
  Scenario: Import an incident returns "Bad Request" response
    Given operation "ImportIncident" enabled
    And new "ImportIncident" request
    And body with value {"data": {"attributes": {"declared": "2025-01-01T00:00:00Z", "detected": "2025-01-01T00:00:00Z", "fields": {"severity": {"value": "SEV-5"}, "state": {"value": "active"}}, "incident_type_uuid": "00000000-0000-0000-0000-000000000000", "resolved": "2025-01-01T01:00:00Z", "title": "Imported incident from external system", "visibility": "organization"}, "relationships": {"commander_user": {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "users"}}, "declared_by_user": {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "users"}}}, "type": "incidents"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/incident-app
  Scenario: Import an incident returns "CREATED" response
    Given operation "ImportIncident" enabled
    And new "ImportIncident" request
    And body with value {"data": {"type": "incidents", "attributes": {"title": "{{unique}}", "visibility": "organization"}}}
    When the request is sent
    Then the response status is 201 CREATED
    And the response "data.type" is equal to "incidents"
    And the response "data.attributes.title" has the same value as "unique"

  @generated @skip @team:ddoghq/incident-app
  Scenario: Import an incident returns "Not Found" response
    Given operation "ImportIncident" enabled
    And new "ImportIncident" request
    And body with value {"data": {"attributes": {"declared": "2025-01-01T00:00:00Z", "detected": "2025-01-01T00:00:00Z", "fields": {"severity": {"value": "SEV-5"}, "state": {"value": "active"}}, "incident_type_uuid": "00000000-0000-0000-0000-000000000000", "resolved": "2025-01-01T01:00:00Z", "title": "Imported incident from external system", "visibility": "organization"}, "relationships": {"commander_user": {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "users"}}, "declared_by_user": {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "users"}}}, "type": "incidents"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: List an incident's impacts returns "Bad Request" response
    Given new "ListIncidentImpacts" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: List an incident's impacts returns "Not Found" response
    Given new "ListIncidentImpacts" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @skip @team:ddoghq/incident-app
  Scenario: List an incident's impacts returns "OK" response
    Given there is a valid "incident" in the system
    And operation "ListIncidentImpacts" enabled
    And new "ListIncidentImpacts" request
    And request contains "incident_id" parameter from "incident.data.id"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/incident-app
  Scenario: List global incident handles returns "Bad Request" response
    Given operation "ListGlobalIncidentHandles" enabled
    And new "ListGlobalIncidentHandles" request
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: List global incident handles returns "OK" response
    Given operation "ListGlobalIncidentHandles" enabled
    And new "ListGlobalIncidentHandles" request
    When the request is sent
    Then the response status is 200 OK

  @skip @team:ddoghq/incident-app
  Scenario: List incident attachments returns "Bad Request" response
    Given operation "ListIncidentAttachments" enabled
    And new "ListIncidentAttachments" request
    And request contains "incident_id" parameter with value "00000000-0000-0000-0000-000000000000"
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/incident-app
  Scenario: List incident attachments returns "OK" response
    Given operation "ListIncidentAttachments" enabled
    And there is a valid "incident" in the system
    And there is a valid "incident_attachment" in the system
    And new "ListIncidentAttachments" request
    And request contains "incident_id" parameter from "incident.data.id"
    When the request is sent
    Then the response status is 200 OK
    And the response "data" has length 1

  @generated @skip @team:ddoghq/incident-app
  Scenario: List incident notification rules returns "Bad Request" response
    Given operation "ListIncidentNotificationRules" enabled
    And new "ListIncidentNotificationRules" request
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: List incident notification rules returns "Not Found" response
    Given operation "ListIncidentNotificationRules" enabled
    And new "ListIncidentNotificationRules" request
    When the request is sent
    Then the response status is 404 Not Found

  @skip-terraform-config @team:ddoghq/incident-app
  Scenario: List incident notification rules returns "OK" response
    Given there is a valid "incident_type" in the system
    And there is a valid "notification_rule" in the system
    And operation "ListIncidentNotificationRules" enabled
    And new "ListIncidentNotificationRules" request
    When the request is sent
    Then the response status is 200 OK
    And the response "data" has length 1
    And the response "data[0].type" is equal to "incident_notification_rules"

  @generated @skip @team:ddoghq/incident-app
  Scenario: List incident notification templates returns "Bad Request" response
    Given operation "ListIncidentNotificationTemplates" enabled
    And new "ListIncidentNotificationTemplates" request
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: List incident notification templates returns "Not Found" response
    Given operation "ListIncidentNotificationTemplates" enabled
    And new "ListIncidentNotificationTemplates" request
    When the request is sent
    Then the response status is 404 Not Found

  @skip-terraform-config @team:ddoghq/incident-app
  Scenario: List incident notification templates returns "OK" response
    Given operation "ListIncidentNotificationTemplates" enabled
    And new "ListIncidentNotificationTemplates" request
    When the request is sent
    Then the response status is 200 OK
    And the response "data" has length 0

  @team:ddoghq/incident-app
  Scenario: List incident responders includes users and role assignments
    Given operation "CreateIncident" enabled
    And operation "ListIncidentResponders" enabled
    And there is a valid "user" in the system
    And there is a valid "incident_with_commander" in the system
    And new "ListIncidentResponders" request
    And request contains "incident_id" parameter from "incident_with_commander.data.id"
    And request contains "include" parameter with value ["users", "role_assignments"]
    When the request is sent
    Then the response status is 200 OK
    And the response "included" has item with field "type" with value "users"
    And the response "included" has item with field "type" with value "incident_role_assignments"
    And the response "included" has item with field "id" with value "{{ user.data.id }}"

  @generated @skip @team:ddoghq/incident-app
  Scenario: List incident responders returns "Bad Request" response
    Given operation "ListIncidentResponders" enabled
    And new "ListIncidentResponders" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: List incident responders returns "Not Found" response
    Given operation "ListIncidentResponders" enabled
    And new "ListIncidentResponders" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: List incident responders returns "OK" response
    Given operation "ListIncidentResponders" enabled
    And new "ListIncidentResponders" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/incident-app
  Scenario: List incident user-defined roles returns "Bad Request" response
    Given operation "ListIncidentUserDefinedRoles" enabled
    And new "ListIncidentUserDefinedRoles" request
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: List incident user-defined roles returns "OK" response
    Given operation "ListIncidentUserDefinedRoles" enabled
    And new "ListIncidentUserDefinedRoles" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/incident-app
  Scenario: List postmortem templates returns "Bad Request" response
    Given operation "ListIncidentPostmortemTemplates" enabled
    And new "ListIncidentPostmortemTemplates" request
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: List postmortem templates returns "OK" response
    Given operation "ListIncidentPostmortemTemplates" enabled
    And new "ListIncidentPostmortemTemplates" request
    When the request is sent
    Then the response status is 200 OK

  @team:ddoghq/incident-app
  Scenario: Remove commander from an incident returns "OK" response
    Given operation "UpdateIncident" enabled
    And there is a valid "incident" in the system
    And new "UpdateIncident" request
    And request contains "incident_id" parameter from "incident.data.id"
    And body with value {"data": {"id": "{{incident.data.id}}", "type": "incidents", "relationships": {"commander_user": {"data": null}}}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.relationships.commander_user.data" is equal to null

  @generated @skip @team:ddoghq/incident-app
  Scenario: Search for incidents returns "Bad Request" response
    Given operation "SearchIncidents" enabled
    And new "SearchIncidents" request
    And request contains "query" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Search for incidents returns "Not Found" response
    Given operation "SearchIncidents" enabled
    And new "SearchIncidents" request
    And request contains "query" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @skip-validation @team:ddoghq/incident-app
  Scenario: Search for incidents returns "OK" response
    Given operation "SearchIncidents" enabled
    And there is a valid "incident" in the system
    And new "SearchIncidents" request
    And request contains "query" parameter with value "state:(active OR stable OR resolved)"
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "incidents_search_results"
    And the response "data.attributes.incidents[0].data.type" is equal to "incidents"

  @replay-only @skip-validation @team:ddoghq/incident-app @with-pagination
  Scenario: Search for incidents returns "OK" response with pagination
    Given operation "SearchIncidents" enabled
    And new "SearchIncidents" request
    And request contains "query" parameter with value "state:(active OR stable OR resolved)"
    And request contains "page[size]" parameter with value 2
    When the request with pagination is sent
    Then the response status is 200 OK
    And the response has 3 items

  @generated @skip @team:ddoghq/incident-app
  Scenario: Update an existing incident integration metadata returns "Bad Request" response
    Given operation "UpdateIncidentIntegration" enabled
    And new "UpdateIncidentIntegration" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And request contains "integration_metadata_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"incident_id": "00000000-aaaa-0000-0000-000000000000", "integration_type": 1, "metadata": {"channels": []}}, "type": "incident_integrations"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Update an existing incident integration metadata returns "Not Found" response
    Given operation "UpdateIncidentIntegration" enabled
    And new "UpdateIncidentIntegration" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And request contains "integration_metadata_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"incident_id": "00000000-aaaa-0000-0000-000000000000", "integration_type": 1, "metadata": {"channels": []}}, "type": "incident_integrations"}}
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/incident-app
  Scenario: Update an existing incident integration metadata returns "OK" response
    Given operation "UpdateIncidentIntegration" enabled
    And new "UpdateIncidentIntegration" request
    And there is a valid "incident" in the system
    And request contains "incident_id" parameter from "incident.data.id"
    And the "incident" has an "incident_integration_metadata"
    And request contains "integration_metadata_id" parameter from "incident_integration_metadata.data.id"
    And body with value {"data": {"attributes": {"incident_id": "{{ incident.data.id }}", "integration_type": 1, "metadata": {"channels": [{"channel_id": "C0123456789", "channel_name": "#updated-channel-name", "team_id": "T01234567", "redirect_url": "https://slack.com/app_redirect?channel=C0123456789&team=T01234567"}]}}, "type": "incident_integrations"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.attributes.metadata.channels[0].channel_name" is equal to "#updated-channel-name"

  @generated @skip @team:ddoghq/incident-app
  Scenario: Update an existing incident returns "Bad Request" response
    Given operation "UpdateIncident" enabled
    And new "UpdateIncident" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"customer_impact_end": null, "customer_impact_scope": "Example customer impact scope", "customer_impact_start": null, "customer_impacted": false, "detected": null, "fields": {"severity": {"type": "dropdown", "value": "SEV-5"}}, "notification_handles": [{"display_name": "Jane Doe", "handle": "@user@email.com"}, {"display_name": "Slack Channel", "handle": "@slack-channel"}, {"display_name": "Incident Workflow", "handle": "@workflow-from-incident"}], "title": "A test incident title"}, "id": "00000000-0000-0000-4567-000000000000", "relationships": {"commander_user": {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "users"}}, "integrations": {"data": [{"id": "00000000-abcd-0005-0000-000000000000", "type": "incident_integrations"}, {"id": "00000000-abcd-0006-0000-000000000000", "type": "incident_integrations"}]}, "postmortem": {"data": {"id": "00000000-0000-abcd-3000-000000000000", "type": "incident_postmortems"}}}, "type": "incidents"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Update an existing incident returns "Not Found" response
    Given operation "UpdateIncident" enabled
    And new "UpdateIncident" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"customer_impact_end": null, "customer_impact_scope": "Example customer impact scope", "customer_impact_start": null, "customer_impacted": false, "detected": null, "fields": {"severity": {"type": "dropdown", "value": "SEV-5"}}, "notification_handles": [{"display_name": "Jane Doe", "handle": "@user@email.com"}, {"display_name": "Slack Channel", "handle": "@slack-channel"}, {"display_name": "Incident Workflow", "handle": "@workflow-from-incident"}], "title": "A test incident title"}, "id": "00000000-0000-0000-4567-000000000000", "relationships": {"commander_user": {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "users"}}, "integrations": {"data": [{"id": "00000000-abcd-0005-0000-000000000000", "type": "incident_integrations"}, {"id": "00000000-abcd-0006-0000-000000000000", "type": "incident_integrations"}]}, "postmortem": {"data": {"id": "00000000-0000-abcd-3000-000000000000", "type": "incident_postmortems"}}}, "type": "incidents"}}
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/incident-app
  Scenario: Update an existing incident returns "OK" response
    Given operation "UpdateIncident" enabled
    And there is a valid "incident" in the system
    And new "UpdateIncident" request
    And request contains "incident_id" parameter from "incident.data.id"
    And body with value {"data": {"id": "{{incident.data.id}}", "type": "incidents", "attributes": {"fields": {"state": {"type": "dropdown", "value":"resolved"}}, "title": "{{ incident.data.attributes.title }}-updated"}}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.attributes.title" is equal to "{{ incident.data.attributes.title }}-updated"

  @generated @skip @team:ddoghq/incident-app
  Scenario: Update an incident impact returns "Bad Request" response
    Given operation "PatchIncidentImpact" enabled
    And new "PatchIncidentImpact" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And request contains "impact_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"description": "Service was unavailable for external users", "end_at": "2025-08-29T13:17:00Z", "fields": {"customers_impacted": "all", "products_impacted": ["shopping", "marketing"]}, "start_at": "2025-08-28T13:17:00Z"}, "type": "incident_impacts"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Update an incident impact returns "Not Found" response
    Given operation "PatchIncidentImpact" enabled
    And new "PatchIncidentImpact" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And request contains "impact_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"description": "Service was unavailable for external users", "end_at": "2025-08-29T13:17:00Z", "fields": {"customers_impacted": "all", "products_impacted": ["shopping", "marketing"]}, "start_at": "2025-08-28T13:17:00Z"}, "type": "incident_impacts"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: Update an incident impact returns "OK" response
    Given operation "PatchIncidentImpact" enabled
    And new "PatchIncidentImpact" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And request contains "impact_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"description": "Service was unavailable for external users", "end_at": "2025-08-29T13:17:00Z", "fields": {"customers_impacted": "all", "products_impacted": ["shopping", "marketing"]}, "start_at": "2025-08-28T13:17:00Z"}, "type": "incident_impacts"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/incident-app
  Scenario: Update an incident notification rule returns "Bad Request" response
    Given operation "UpdateIncidentNotificationRule" enabled
    And new "UpdateIncidentNotificationRule" request
    And request contains "id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"conditions": [{"field": "severity", "values": ["SEV-1", "SEV-2"]}], "enabled": true, "handles": ["@team-email@company.com", "@slack-channel"], "renotify_on": ["status", "severity"], "trigger": "incident_created_trigger", "visibility": "organization"}, "id": "00000000-0000-0000-0000-000000000001", "relationships": {"incident_type": {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "incident_types"}}, "notification_template": {"data": {"id": "00000000-0000-0000-0000-000000000001", "type": "notification_templates"}}}, "type": "incident_notification_rules"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Update an incident notification rule returns "Not Found" response
    Given operation "UpdateIncidentNotificationRule" enabled
    And new "UpdateIncidentNotificationRule" request
    And request contains "id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"conditions": [{"field": "severity", "values": ["SEV-1", "SEV-2"]}], "enabled": true, "handles": ["@team-email@company.com", "@slack-channel"], "renotify_on": ["status", "severity"], "trigger": "incident_created_trigger", "visibility": "organization"}, "id": "00000000-0000-0000-0000-000000000001", "relationships": {"incident_type": {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "incident_types"}}, "notification_template": {"data": {"id": "00000000-0000-0000-0000-000000000001", "type": "notification_templates"}}}, "type": "incident_notification_rules"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: Update an incident notification rule returns "OK" response
    Given operation "UpdateIncidentNotificationRule" enabled
    And new "UpdateIncidentNotificationRule" request
    And request contains "id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"conditions": [{"field": "severity", "values": ["SEV-1", "SEV-2"]}], "enabled": true, "handles": ["@team-email@company.com", "@slack-channel"], "renotify_on": ["status", "severity"], "trigger": "incident_created_trigger", "visibility": "organization"}, "id": "00000000-0000-0000-0000-000000000001", "relationships": {"incident_type": {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "incident_types"}}, "notification_template": {"data": {"id": "00000000-0000-0000-0000-000000000001", "type": "notification_templates"}}}, "type": "incident_notification_rules"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/incident-app
  Scenario: Update an incident todo returns "Bad Request" response
    Given operation "UpdateIncidentTodo" enabled
    And new "UpdateIncidentTodo" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And request contains "todo_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"assignees": ["@test.user@test.com"], "completed": "2023-03-06T22:00:00.000000+00:00", "content": "Restore lost data.", "due_date": "2023-07-10T05:00:00.000000+00:00", "incident_id": "00000000-aaaa-0000-0000-000000000000"}, "type": "incident_todos"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Update an incident todo returns "Not Found" response
    Given operation "UpdateIncidentTodo" enabled
    And new "UpdateIncidentTodo" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And request contains "todo_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"assignees": ["@test.user@test.com"], "completed": "2023-03-06T22:00:00.000000+00:00", "content": "Restore lost data.", "due_date": "2023-07-10T05:00:00.000000+00:00", "incident_id": "00000000-aaaa-0000-0000-000000000000"}, "type": "incident_todos"}}
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/incident-app
  Scenario: Update an incident todo returns "OK" response
    Given operation "UpdateIncidentTodo" enabled
    And new "UpdateIncidentTodo" request
    And there is a valid "incident" in the system
    And the "incident" has an "incident_todo"
    And request contains "incident_id" parameter from "incident.data.id"
    And request contains "todo_id" parameter from "incident_todo.data.id"
    And body with value {"data": {"attributes": {"assignees": ["@test.user@test.com"], "content": "Restore lost data.", "completed": "2023-03-06T22:00:00.000000+00:00", "due_date": "2023-07-10T05:00:00.000000+00:00"}, "type": "incident_todos"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.attributes.assignees" has length 1
    And the response "data.attributes.content" is equal to "Restore lost data."

  @generated @skip @team:ddoghq/incident-app
  Scenario: Update an incident todo returns "The organization no longer uses the expected follow-up mode." response
    Given operation "UpdateIncidentTodo" enabled
    And new "UpdateIncidentTodo" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And request contains "todo_id" parameter from "REPLACE.ME"
    And body with value {"data": {"type": "incident_todos", "attributes": {"content": "Restore lost data.", "assignees": ["@test.user@test.com"], "completed": "2023-03-06T22:00:00.000000+00:00", "due_date": "2023-07-10T05:00:00.000000+00:00", "incident_id": "00000000-aaaa-0000-0000-000000000000"}}}
    When the request is sent
    Then the response status is 409 The organization no longer uses the expected follow-up mode.

  @generated @skip @team:ddoghq/incident-app
  Scenario: Update an incident type returns "Bad Request" response
    Given operation "UpdateIncidentType" enabled
    And new "UpdateIncidentType" request
    And request contains "incident_type_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"configuration": {"allow_incident_deletion": false, "allow_workflows": true, "create_message": "Create an incident here", "editable_timestamps": false, "private_incidents": false, "private_incidents_by_default": false, "slug_source": "default", "test_incidents": true}, "description": "Any incidents that harm (or have the potential to) the confidentiality, integrity, or availability of our data. Note: This will notify the security team.", "is_default": false, "name": "Security Incident"}, "id": "00000000-0000-0000-0000-000000000000", "type": "incident_types"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Update an incident type returns "Not Found" response
    Given operation "UpdateIncidentType" enabled
    And new "UpdateIncidentType" request
    And request contains "incident_type_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"configuration": {"allow_incident_deletion": false, "allow_workflows": true, "create_message": "Create an incident here", "editable_timestamps": false, "private_incidents": false, "private_incidents_by_default": false, "slug_source": "default", "test_incidents": true}, "description": "Any incidents that harm (or have the potential to) the confidentiality, integrity, or availability of our data. Note: This will notify the security team.", "is_default": false, "name": "Security Incident"}, "id": "00000000-0000-0000-0000-000000000000", "type": "incident_types"}}
    When the request is sent
    Then the response status is 404 Not Found

  @skip-terraform-config @skip-validation @team:ddoghq/incident-app
  Scenario: Update an incident type returns "OK" response
    Given operation "UpdateIncidentType" enabled
    And new "UpdateIncidentType" request
    And there is a valid "incident_type" in the system
    And request contains "incident_type_id" parameter from "incident_type.data.id"
    And body with value {"data": {"id": "{{incident_type.data.id}}", "attributes": {"name": "{{incident_type.data.attributes.name}}-updated"}, "type": "incident_types"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/incident-app
  Scenario: Update an incident user-defined field returns "Bad Request" response
    Given operation "UpdateIncidentUserDefinedField" enabled
    And new "UpdateIncidentUserDefinedField" request
    And request contains "field_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"category": "what_happened", "collected": "active", "default_value": "critical", "display_name": "Root Cause", "ordinal": "1.5", "required": false, "valid_values": [{"description": "A critical severity incident.", "display_name": "Critical", "short_description": "Critical", "value": "critical"}]}, "id": "00000000-0000-0000-0000-000000000000", "type": "user_defined_field"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Update an incident user-defined field returns "Not Found" response
    Given operation "UpdateIncidentUserDefinedField" enabled
    And new "UpdateIncidentUserDefinedField" request
    And request contains "field_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"category": "what_happened", "collected": "active", "default_value": "critical", "display_name": "Root Cause", "ordinal": "1.5", "required": false, "valid_values": [{"description": "A critical severity incident.", "display_name": "Critical", "short_description": "Critical", "value": "critical"}]}, "id": "00000000-0000-0000-0000-000000000000", "type": "user_defined_field"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: Update an incident user-defined field returns "OK" response
    Given operation "UpdateIncidentUserDefinedField" enabled
    And new "UpdateIncidentUserDefinedField" request
    And request contains "field_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"category": "what_happened", "collected": "active", "default_value": "critical", "display_name": "Root Cause", "ordinal": "1.5", "required": false, "valid_values": [{"description": "A critical severity incident.", "display_name": "Critical", "short_description": "Critical", "value": "critical"}]}, "id": "00000000-0000-0000-0000-000000000000", "type": "user_defined_field"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/incident-app
  Scenario: Update an incident user-defined role returns "Bad Request" response
    Given operation "UpdateIncidentUserDefinedRole" enabled
    And new "UpdateIncidentUserDefinedRole" request
    And request contains "role_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"description": "The technical lead for the incident.", "name": "Tech Lead", "policy": {"is_single": true}}, "id": "00000000-0000-0000-0000-000000000002", "type": "incident_user_defined_roles"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Update an incident user-defined role returns "Not Found" response
    Given operation "UpdateIncidentUserDefinedRole" enabled
    And new "UpdateIncidentUserDefinedRole" request
    And request contains "role_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"description": "The technical lead for the incident.", "name": "Tech Lead", "policy": {"is_single": true}}, "id": "00000000-0000-0000-0000-000000000002", "type": "incident_user_defined_roles"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: Update an incident user-defined role returns "OK" response
    Given operation "UpdateIncidentUserDefinedRole" enabled
    And new "UpdateIncidentUserDefinedRole" request
    And request contains "role_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"description": "The technical lead for the incident.", "name": "Tech Lead", "policy": {"is_single": true}}, "id": "00000000-0000-0000-0000-000000000002", "type": "incident_user_defined_roles"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/incident-app
  Scenario: Update global incident handle returns "Bad Request" response
    Given operation "UpdateGlobalIncidentHandle" enabled
    And new "UpdateGlobalIncidentHandle" request
    And body with value {"data": {"attributes": {"fields": {"severity": ["SEV-1"]}, "name": "@incident-sev-1"}, "id": "b2494081-cdf0-4205-b366-4e1dd4fdf0bf", "relationships": {"commander_user": {"data": {"id": "f7b538b1-ed7c-4e84-82de-fdf84a539d40", "type": "incident_types"}}, "incident_type": {"data": {"id": "f7b538b1-ed7c-4e84-82de-fdf84a539d40", "type": "incident_types"}}}, "type": "incidents_handles"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Update global incident handle returns "OK" response
    Given operation "UpdateGlobalIncidentHandle" enabled
    And new "UpdateGlobalIncidentHandle" request
    And body with value {"data": {"attributes": {"fields": {"severity": ["SEV-1"]}, "name": "@incident-sev-1"}, "id": "b2494081-cdf0-4205-b366-4e1dd4fdf0bf", "relationships": {"commander_user": {"data": {"id": "f7b538b1-ed7c-4e84-82de-fdf84a539d40", "type": "incident_types"}}, "incident_type": {"data": {"id": "f7b538b1-ed7c-4e84-82de-fdf84a539d40", "type": "incident_types"}}}, "type": "incidents_handles"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/incident-app
  Scenario: Update global incident settings returns "Bad Request" response
    Given operation "UpdateGlobalIncidentSettings" enabled
    And new "UpdateGlobalIncidentSettings" request
    And body with value {"data": {"attributes": {"analytics_dashboard_id": "abc-123-def"}, "type": "incidents_global_settings"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Update global incident settings returns "OK" response
    Given operation "UpdateGlobalIncidentSettings" enabled
    And new "UpdateGlobalIncidentSettings" request
    And body with value {"data": {"attributes": {"analytics_dashboard_id": "abc-123-def"}, "type": "incidents_global_settings"}}
    When the request is sent
    Then the response status is 200 OK

  @skip @team:ddoghq/incident-app
  Scenario: Update incident attachment returns "Bad Request" response
    Given operation "UpdateIncidentAttachment" enabled
    And new "UpdateIncidentAttachment" request
    And request contains "incident_id" parameter with value "00000000-0000-0000-0000-00000000000"
    And request contains "attachment_id" parameter with value "00000000-0000-0000-0000-000000000000"
    And body with value {"data": {"attributes": {"attachment": {"documentUrl": "https://app.datadoghq.com/notebook/124/Postmortem-IR-124", "title": "Postmortem-IR-124"}}, "id": "00000000-abcd-0002-0000-000000000000", "type": "incident_attachments"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/incident-app
  Scenario: Update incident attachment returns "Not Found" response
    Given operation "UpdateIncidentAttachment" enabled
    And new "UpdateIncidentAttachment" request
    And request contains "incident_id" parameter with value "00000000-0000-0000-0000-000000000001"
    And request contains "attachment_id" parameter with value "00000000-0000-0000-0000-000000000001"
    And body with value {"data": {"attributes": {"attachment": {"documentUrl": "https://app.datadoghq.com/notebook/124/Postmortem-IR-124", "title": "Postmortem-IR-124"}}, "id": "00000000-abcd-0002-0000-000000000000", "type": "incident_attachments"}}
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/incident-app
  Scenario: Update incident attachment returns "OK" response
    Given operation "UpdateIncidentAttachment" enabled
    And there is a valid "incident" in the system
    And there is a valid "incident_attachment" in the system
    And new "UpdateIncidentAttachment" request
    And request contains "incident_id" parameter from "incident.data.id"
    And request contains "attachment_id" parameter from "incident_attachment.data.id"
    And body with value {"data": {"attributes": {"attachment": {"documentUrl": "https://app.datadoghq.com/notebook/124/{{ unique }}", "title": "{{ unique }}"}}, "id": "{{ incident_attachment.data.id }}", "type": "incident_attachments"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "incident_attachments"
    And the response "data.attributes.attachment.title" has the same value as "unique"

  @team:ddoghq/incident-app
  Scenario: Update incident notification rule returns "Bad Request" response
    Given operation "UpdateIncidentNotificationRule" enabled
    And new "UpdateIncidentNotificationRule" request
    And request contains "id" parameter with value "00000000-0000-0000-0000-000000000001"
    And body with value {"data": {"type": "invalid_type", "attributes": {"conditions": [{"field": "severity", "values": ["SEV-1", "SEV-2"]}], "handles": ["@test-email@company.com"], "visibility": "organization", "trigger": "incident_created_trigger", "enabled": true}, "relationships": {"incident_type": {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "incident_types"}}}, "id": "00000000-0000-0000-0000-000000000001"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/incident-app
  Scenario: Update incident notification rule returns "Not Found" response
    Given operation "UpdateIncidentNotificationRule" enabled
    And new "UpdateIncidentNotificationRule" request
    And request contains "id" parameter with value "00000000-0000-0000-0000-000000000001"
    And body with value {"data": {"attributes": {"enabled": false, "conditions": [{"field": "severity", "values": ["SEV-1"]}], "handles": ["@test-email@company.com"], "trigger": "incident_created_trigger"}, "relationships": {"incident_type": {"data": {"id": "00000000-0000-0000-0000-000000000001", "type": "incident_types"}}}, "id": "00000000-0000-0000-0000-000000000001", "type": "incident_notification_rules"}}
    When the request is sent
    Then the response status is 404 Not Found

  @skip-terraform-config @team:ddoghq/incident-app
  Scenario: Update incident notification rule returns "OK" response
    Given there is a valid "incident_type" in the system
    And there is a valid "notification_rule" in the system
    And operation "UpdateIncidentNotificationRule" enabled
    And new "UpdateIncidentNotificationRule" request
    And request contains "id" parameter from "notification_rule.data.id"
    And body with value {"data": {"attributes": {"enabled": false, "conditions": [{"field": "severity", "values": ["SEV-1"]}], "handles": ["@updated-team-email@company.com"], "visibility": "private", "trigger": "incident_modified_trigger"}, "relationships": {"incident_type": {"data": {"id": "{{ incident_type.data.id }}", "type": "incident_types"}}}, "id": "{{ notification_rule.data.id }}", "type": "incident_notification_rules"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "incident_notification_rules"
    And the response "data.id" has the same value as "notification_rule.data.id"
    And the response "data.attributes.visibility" is equal to "private"
    And the response "data.attributes.enabled" is equal to false

  @team:ddoghq/incident-app
  Scenario: Update incident notification template returns "Bad Request" response
    Given operation "UpdateIncidentNotificationTemplate" enabled
    And new "UpdateIncidentNotificationTemplate" request
    And request contains "id" parameter with value "00000000-1111-2222-3333-444444444444"
    And body with value {"data": {"attributes": {"category": "update", "content": "Incident Status Update: For more details, visit the incident page.", "name": "Update Template", "subject": "Incident Update"}, "id": "00000000-0000-0000-0000-000000000001", "type": "invalid_type"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/incident-app
  Scenario: Update incident notification template returns "Not Found" response
    Given operation "UpdateIncidentNotificationTemplate" enabled
    And new "UpdateIncidentNotificationTemplate" request
    And request contains "id" parameter with value "00000000-1111-2222-3333-444444444444"
    And body with value {"data": {"attributes": {"category": "update", "content": "Incident Status Update: For more details, visit the incident page.", "name": "Updated Template Name", "subject": "Incident Update"}, "id": "00000000-1111-2222-3333-444444444444", "type": "notification_templates"}}
    When the request is sent
    Then the response status is 404 Not Found

  @skip-terraform-config @team:ddoghq/incident-app
  Scenario: Update incident notification template returns "OK" response
    Given there is a valid "incident_type" in the system
    And there is a valid "notification_template" in the system
    And operation "UpdateIncidentNotificationTemplate" enabled
    And new "UpdateIncidentNotificationTemplate" request
    And request contains "id" parameter from "notification_template.data.id"
    And body with value {"data": {"attributes": {"category": "update", "content": "Incident Status Update:\n\nTitle: Sample Incident Title\nNew Status: resolved\nSeverity: SEV-2\nServices: web-service, database-service\nCommander: John Doe\n\nFor more details, visit the incident page.", "name": "{{ unique }}", "subject": "Incident Update: Sample Incident Title - resolved"}, "id": "{{ notification_template.data.id }}", "type": "notification_templates"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "notification_templates"
    And the response "data.id" has the same value as "notification_template.data.id"
    And the response "data.attributes.name" has the same value as "unique"
    And the response "data.attributes.category" is equal to "update"

  @generated @skip @team:ddoghq/incident-app
  Scenario: Update postmortem template returns "Bad Request" response
    Given operation "UpdateIncidentPostmortemTemplate" enabled
    And new "UpdateIncidentPostmortemTemplate" request
    And request contains "template_id" parameter from "REPLACE.ME"
    And body with value {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "postmortem_templates", "attributes": {"name": "Standard Postmortem Template", "content": "# Overview\n\n# What Happened\n\n# Timeline\n\n# Action Items", "is_default": "2024-01-01T00:00:00+00:00", "location": "datadog_notebooks", "confluence_postmortem_settings": {"account_id": "123456", "space_id": "789012", "parent_id": "345678"}, "google_docs_postmortem_settings": {"account_id": "123456", "parent_folder_id": "789012"}}, "relationships": {"incident_type": {"data": {"id": "00000000-0000-0000-0000-000000000009", "type": "incident_types"}}}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Update postmortem template returns "Not Found" response
    Given operation "UpdateIncidentPostmortemTemplate" enabled
    And new "UpdateIncidentPostmortemTemplate" request
    And request contains "template_id" parameter from "REPLACE.ME"
    And body with value {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "postmortem_templates", "attributes": {"name": "Standard Postmortem Template", "content": "# Overview\n\n# What Happened\n\n# Timeline\n\n# Action Items", "is_default": "2024-01-01T00:00:00+00:00", "location": "datadog_notebooks", "confluence_postmortem_settings": {"account_id": "123456", "space_id": "789012", "parent_id": "345678"}, "google_docs_postmortem_settings": {"account_id": "123456", "parent_folder_id": "789012"}}, "relationships": {"incident_type": {"data": {"id": "00000000-0000-0000-0000-000000000009", "type": "incident_types"}}}}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: Update postmortem template returns "OK" response
    Given operation "UpdateIncidentPostmortemTemplate" enabled
    And new "UpdateIncidentPostmortemTemplate" request
    And request contains "template_id" parameter from "REPLACE.ME"
    And body with value {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "postmortem_templates", "attributes": {"name": "Standard Postmortem Template", "content": "# Overview\n\n# What Happened\n\n# Timeline\n\n# Action Items", "is_default": "2024-01-01T00:00:00+00:00", "location": "datadog_notebooks", "confluence_postmortem_settings": {"account_id": "123456", "space_id": "789012", "parent_id": "345678"}, "google_docs_postmortem_settings": {"account_id": "123456", "parent_folder_id": "789012"}}, "relationships": {"incident_type": {"data": {"id": "00000000-0000-0000-0000-000000000009", "type": "incident_types"}}}}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/incident-app
  Scenario: Create a page from an incident returns "Bad Request" response
    Given operation "CreatePageFromIncident" enabled
    And new "CreatePageFromIncident" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And body with value {"data": {"type": "page", "attributes": {"incident_public_id": "12345", "title": "Production outage - SEV-1", "description": "A critical incident affecting production systems.", "services": ["web-store", "checkout"], "tags": ["env:prod"], "target": {"type": "team_uuid", "identifier": "my-team-handle"}, "role": {"type": "incident_user_defined_roles", "id": "00000000-0000-0000-0000-000000000000"}}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Create a page from an incident returns "Not Found" response
    Given operation "CreatePageFromIncident" enabled
    And new "CreatePageFromIncident" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And body with value {"data": {"type": "page", "attributes": {"incident_public_id": "12345", "title": "Production outage - SEV-1", "description": "A critical incident affecting production systems.", "services": ["web-store", "checkout"], "tags": ["env:prod"], "target": {"type": "team_uuid", "identifier": "my-team-handle"}, "role": {"type": "incident_user_defined_roles", "id": "00000000-0000-0000-0000-000000000000"}}}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: Create a page from an incident returns "OK" response
    Given operation "CreatePageFromIncident" enabled
    And new "CreatePageFromIncident" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And body with value {"data": {"type": "page", "attributes": {"incident_public_id": "12345", "title": "Production outage - SEV-1", "description": "A critical incident affecting production systems.", "services": ["web-store", "checkout"], "tags": ["env:prod"], "target": {"type": "team_uuid", "identifier": "my-team-handle"}, "role": {"type": "incident_user_defined_roles", "id": "00000000-0000-0000-0000-000000000000"}}}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/incident-app
  Scenario: Create an incident ServiceNow record returns "Bad Request" response
    Given operation "CreateIncidentServiceNowRecord" enabled
    And new "CreateIncidentServiceNowRecord" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And body with value {"data": {"type": "incident_servicenow_record_prompt", "attributes": {"instance_name": "my-instance", "assignment_group": "IT Support", "configuration_item_mapping": "my-service", "record_id": "abc123def456"}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Create an incident ServiceNow record returns "Created" response
    Given operation "CreateIncidentServiceNowRecord" enabled
    And new "CreateIncidentServiceNowRecord" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And body with value {"data": {"type": "incident_servicenow_record_prompt", "attributes": {"instance_name": "my-instance", "assignment_group": "IT Support", "configuration_item_mapping": "my-service", "record_id": "abc123def456"}}}
    When the request is sent
    Then the response status is 201 Created

  @generated @skip @team:ddoghq/incident-app
  Scenario: Create an incident ServiceNow record returns "Not Found" response
    Given operation "CreateIncidentServiceNowRecord" enabled
    And new "CreateIncidentServiceNowRecord" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And body with value {"data": {"type": "incident_servicenow_record_prompt", "attributes": {"instance_name": "my-instance", "assignment_group": "IT Support", "configuration_item_mapping": "my-service", "record_id": "abc123def456"}}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: Create an incident configuration returns "Bad Request" response
    Given operation "CreateIncidentConfiguration" enabled
    And new "CreateIncidentConfiguration" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And body with value {"data": {"type": "incidents_configurations", "attributes": {"include_in_search": true, "include_in_analytics": true, "execute_integrations": true, "execute_notification_rules": true}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Create an incident configuration returns "Not Found" response
    Given operation "CreateIncidentConfiguration" enabled
    And new "CreateIncidentConfiguration" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And body with value {"data": {"type": "incidents_configurations", "attributes": {"include_in_search": true, "include_in_analytics": true, "execute_integrations": true, "execute_notification_rules": true}}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: Create an incident configuration returns "OK" response
    Given operation "CreateIncidentConfiguration" enabled
    And new "CreateIncidentConfiguration" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And body with value {"data": {"type": "incidents_configurations", "attributes": {"include_in_search": true, "include_in_analytics": true, "execute_integrations": true, "execute_notification_rules": true}}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/incident-app
  Scenario: Create an incident impact field returns "Bad Request" response
    Given operation "CreateIncidentImpactField" enabled
    And new "CreateIncidentImpactField" request
    And body with value {"data": {"type": "impact_fields", "attributes": {"name": "customer_impact_scope", "display_name": "Customer Impact Scope", "field_type": "dropdown", "tag_key": "env", "field_choices": [{"value": "critical", "display_name": "Critical", "description": "Affects all customers"}]}, "relationships": {"incident_type": {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "incident_types"}}}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Create an incident impact field returns "Created" response
    Given operation "CreateIncidentImpactField" enabled
    And new "CreateIncidentImpactField" request
    And body with value {"data": {"type": "impact_fields", "attributes": {"name": "customer_impact_scope", "display_name": "Customer Impact Scope", "field_type": "dropdown", "tag_key": "env", "field_choices": [{"value": "critical", "display_name": "Critical", "description": "Affects all customers"}]}, "relationships": {"incident_type": {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "incident_types"}}}}}
    When the request is sent
    Then the response status is 201 Created

  @generated @skip @team:ddoghq/incident-app
  Scenario: Create an incident rule returns "Bad Request" response
    Given operation "CreateIncidentRule" enabled
    And new "CreateIncidentRule" request
    And body with value {"data": {"type": "incident_rules", "attributes": {"execution_type": 1, "condition_table_type": 1, "condition": {"raw_query": "severity:SEV-1", "normalized_query": "severity:SEV-1"}, "conditions": [{"field": "severity", "values": ["SEV-1", "SEV-2"]}], "match_any_condition": false, "task_id": "notify-incident-handles-job", "task_payload": "{}", "enabled": true, "incident_type_uuid": "00000000-0000-0000-0000-000000000000", "trigger": "incident_created_trigger"}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Create an incident rule returns "Created" response
    Given operation "CreateIncidentRule" enabled
    And new "CreateIncidentRule" request
    And body with value {"data": {"type": "incident_rules", "attributes": {"execution_type": 1, "condition_table_type": 1, "condition": {"raw_query": "severity:SEV-1", "normalized_query": "severity:SEV-1"}, "conditions": [{"field": "severity", "values": ["SEV-1", "SEV-2"]}], "match_any_condition": false, "task_id": "notify-incident-handles-job", "task_payload": "{}", "enabled": true, "incident_type_uuid": "00000000-0000-0000-0000-000000000000", "trigger": "incident_created_trigger"}}}
    When the request is sent
    Then the response status is 201 Created

  @generated @skip @team:ddoghq/incident-app
  Scenario: Create an incident timestamp override returns "Bad Request" response
    Given operation "CreateTimestampOverride" enabled
    And new "CreateTimestampOverride" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And body with value {"data": {"type": "incidents_timestamp_overrides", "attributes": {"timestamp_type": "detected", "timestamp_value": "2024-01-01T10:00:00.000Z"}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Create an incident timestamp override returns "Created" response
    Given operation "CreateTimestampOverride" enabled
    And new "CreateTimestampOverride" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And body with value {"data": {"type": "incidents_timestamp_overrides", "attributes": {"timestamp_type": "detected", "timestamp_value": "2024-01-01T10:00:00.000Z"}}}
    When the request is sent
    Then the response status is 201 Created

  @generated @skip @team:ddoghq/incident-app
  Scenario: Create an incident timestamp override returns "Not Found" response
    Given operation "CreateTimestampOverride" enabled
    And new "CreateTimestampOverride" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And body with value {"data": {"type": "incidents_timestamp_overrides", "attributes": {"timestamp_type": "detected", "timestamp_value": "2024-01-01T10:00:00.000Z"}}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: Create an on-call page from an incident returns "Bad Request" response
    Given operation "CreateOnCallPageFromIncident" enabled
    And new "CreateOnCallPageFromIncident" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And body with value {"data": {"type": "page", "attributes": {"title": "Production outage - SEV-1", "description": "A critical incident affecting production systems.", "services": ["web-store"], "tags": ["env:prod"], "target": {"type": "team_uuid", "identifier": "my-team-handle"}, "role": {"type": "incident_user_defined_roles", "id": "00000000-0000-0000-0000-000000000000"}}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Create an on-call page from an incident returns "Not Found" response
    Given operation "CreateOnCallPageFromIncident" enabled
    And new "CreateOnCallPageFromIncident" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And body with value {"data": {"type": "page", "attributes": {"title": "Production outage - SEV-1", "description": "A critical incident affecting production systems.", "services": ["web-store"], "tags": ["env:prod"], "target": {"type": "team_uuid", "identifier": "my-team-handle"}, "role": {"type": "incident_user_defined_roles", "id": "00000000-0000-0000-0000-000000000000"}}}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: Create an on-call page from an incident returns "OK" response
    Given operation "CreateOnCallPageFromIncident" enabled
    And new "CreateOnCallPageFromIncident" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And body with value {"data": {"type": "page", "attributes": {"title": "Production outage - SEV-1", "description": "A critical incident affecting production systems.", "services": ["web-store"], "tags": ["env:prod"], "target": {"type": "team_uuid", "identifier": "my-team-handle"}, "role": {"type": "incident_user_defined_roles", "id": "00000000-0000-0000-0000-000000000000"}}}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/incident-app
  Scenario: Delete an incident impact field returns "Bad Request" response
    Given operation "DeleteIncidentImpactField" enabled
    And new "DeleteIncidentImpactField" request
    And request contains "field_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Delete an incident impact field returns "No Content" response
    Given operation "DeleteIncidentImpactField" enabled
    And new "DeleteIncidentImpactField" request
    And request contains "field_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 204 No Content

  @generated @skip @team:ddoghq/incident-app
  Scenario: Delete an incident impact field returns "Not Found" response
    Given operation "DeleteIncidentImpactField" enabled
    And new "DeleteIncidentImpactField" request
    And request contains "field_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: Delete an incident rule returns "Bad Request" response
    Given operation "DeleteIncidentRule" enabled
    And new "DeleteIncidentRule" request
    And request contains "rule_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Delete an incident rule returns "No Content" response
    Given operation "DeleteIncidentRule" enabled
    And new "DeleteIncidentRule" request
    And request contains "rule_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 204 No Content

  @generated @skip @team:ddoghq/incident-app
  Scenario: Delete an incident rule returns "Not Found" response
    Given operation "DeleteIncidentRule" enabled
    And new "DeleteIncidentRule" request
    And request contains "rule_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: Delete an incident timestamp override returns "Bad Request" response
    Given operation "DeleteTimestampOverride" enabled
    And new "DeleteTimestampOverride" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And request contains "id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Delete an incident timestamp override returns "No Content" response
    Given operation "DeleteTimestampOverride" enabled
    And new "DeleteTimestampOverride" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And request contains "id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 204 No Content

  @generated @skip @team:ddoghq/incident-app
  Scenario: Delete an incident timestamp override returns "Not Found" response
    Given operation "DeleteTimestampOverride" enabled
    And new "DeleteTimestampOverride" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And request contains "id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: Get an AI-generated incident postmortem returns "Bad Request" response
    Given operation "GetIncidentAIPostmortem" enabled
    And new "GetIncidentAIPostmortem" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Get an AI-generated incident postmortem returns "Not Found" response
    Given operation "GetIncidentAIPostmortem" enabled
    And new "GetIncidentAIPostmortem" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: Get an AI-generated incident postmortem returns "OK" response
    Given operation "GetIncidentAIPostmortem" enabled
    And new "GetIncidentAIPostmortem" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/incident-app
  Scenario: Get an incident rule returns "Bad Request" response
    Given operation "GetIncidentRule" enabled
    And new "GetIncidentRule" request
    And request contains "rule_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Get an incident rule returns "Not Found" response
    Given operation "GetIncidentRule" enabled
    And new "GetIncidentRule" request
    And request contains "rule_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: Get an incident rule returns "OK" response
    Given operation "GetIncidentRule" enabled
    And new "GetIncidentRule" request
    And request contains "rule_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/incident-app
  Scenario: Get org settings by incident type returns "Bad Request" response
    Given operation "GetOrgSettingsByIncidentType" enabled
    And new "GetOrgSettingsByIncidentType" request
    And request contains "incident_type_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Get org settings by incident type returns "Not Found" response
    Given operation "GetOrgSettingsByIncidentType" enabled
    And new "GetOrgSettingsByIncidentType" request
    And request contains "incident_type_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: Get org settings by incident type returns "OK" response
    Given operation "GetOrgSettingsByIncidentType" enabled
    And new "GetOrgSettingsByIncidentType" request
    And request contains "incident_type_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/incident-app
  Scenario: Link a page to an incident returns "Bad Request" response
    Given operation "LinkPageToIncident" enabled
    And new "LinkPageToIncident" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And body with value {"data": {"id": "PAGE-12345", "type": "page", "attributes": {"key": "PAGE-12345", "team_id": "team-abc-123", "page_target": {"type": "team_handle", "identifier": "my-oncall-team"}}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Link a page to an incident returns "Conflict - page already linked to incident." response
    Given operation "LinkPageToIncident" enabled
    And new "LinkPageToIncident" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And body with value {"data": {"id": "PAGE-12345", "type": "page", "attributes": {"key": "PAGE-12345", "team_id": "team-abc-123", "page_target": {"type": "team_handle", "identifier": "my-oncall-team"}}}}
    When the request is sent
    Then the response status is 409 Conflict - page already linked to incident.

  @generated @skip @team:ddoghq/incident-app
  Scenario: Link a page to an incident returns "Created" response
    Given operation "LinkPageToIncident" enabled
    And new "LinkPageToIncident" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And body with value {"data": {"id": "PAGE-12345", "type": "page", "attributes": {"key": "PAGE-12345", "team_id": "team-abc-123", "page_target": {"type": "team_handle", "identifier": "my-oncall-team"}}}}
    When the request is sent
    Then the response status is 201 Created

  @generated @skip @team:ddoghq/incident-app
  Scenario: Link a page to an incident returns "Not Found" response
    Given operation "LinkPageToIncident" enabled
    And new "LinkPageToIncident" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And body with value {"data": {"id": "PAGE-12345", "type": "page", "attributes": {"key": "PAGE-12345", "team_id": "team-abc-123", "page_target": {"type": "team_handle", "identifier": "my-oncall-team"}}}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: List incident impact fields returns "Bad Request" response
    Given operation "ListIncidentImpactFields" enabled
    And new "ListIncidentImpactFields" request
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: List incident impact fields returns "OK" response
    Given operation "ListIncidentImpactFields" enabled
    And new "ListIncidentImpactFields" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/incident-app
  Scenario: List incident rules returns "Bad Request" response
    Given operation "ListIncidentRules" enabled
    And new "ListIncidentRules" request
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: List incident rules returns "OK" response
    Given operation "ListIncidentRules" enabled
    And new "ListIncidentRules" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/incident-app
  Scenario: List incident timestamp overrides returns "Bad Request" response
    Given operation "ListTimestampOverrides" enabled
    And new "ListTimestampOverrides" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: List incident timestamp overrides returns "Not Found" response
    Given operation "ListTimestampOverrides" enabled
    And new "ListTimestampOverrides" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: List incident timestamp overrides returns "OK" response
    Given operation "ListTimestampOverrides" enabled
    And new "ListTimestampOverrides" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/incident-app
  Scenario: List incident type org settings returns "Bad Request" response
    Given operation "ListOrgSettings" enabled
    And new "ListOrgSettings" request
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: List incident type org settings returns "OK" response
    Given operation "ListOrgSettings" enabled
    And new "ListOrgSettings" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/incident-app
  Scenario: Update an incident Google Chat configuration returns "Bad Request" response
    Given operation "UpdateIncidentGoogleChatConfiguration" enabled
    And new "UpdateIncidentGoogleChatConfiguration" request
    And request contains "id" parameter from "REPLACE.ME"
    And body with value {% raw %}{"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "google_chat_configurations", "attributes": {"domain_id": "my-domain", "space_name_template": "{{incident.title}}", "space_time_zone": "America/New_York", "space_target_audience_id": "123456789"}}}{% endraw %}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Update an incident Google Chat configuration returns "Not Found" response
    Given operation "UpdateIncidentGoogleChatConfiguration" enabled
    And new "UpdateIncidentGoogleChatConfiguration" request
    And request contains "id" parameter from "REPLACE.ME"
    And body with value {% raw %}{"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "google_chat_configurations", "attributes": {"domain_id": "my-domain", "space_name_template": "{{incident.title}}", "space_time_zone": "America/New_York", "space_target_audience_id": "123456789"}}}{% endraw %}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: Update an incident Google Chat configuration returns "OK" response
    Given operation "UpdateIncidentGoogleChatConfiguration" enabled
    And new "UpdateIncidentGoogleChatConfiguration" request
    And request contains "id" parameter from "REPLACE.ME"
    And body with value {% raw %}{"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "google_chat_configurations", "attributes": {"domain_id": "my-domain", "space_name_template": "{{incident.title}}", "space_time_zone": "America/New_York", "space_target_audience_id": "123456789"}}}{% endraw %}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/incident-app
  Scenario: Update an incident Google Meet configuration returns "Bad Request" response
    Given operation "UpdateIncidentGoogleMeetConfiguration" enabled
    And new "UpdateIncidentGoogleMeetConfiguration" request
    And request contains "id" parameter from "REPLACE.ME"
    And body with value {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "google_meet_configurations", "attributes": {"allow_manual_meeting_creation": true, "auto_summarize": false}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Update an incident Google Meet configuration returns "Not Found" response
    Given operation "UpdateIncidentGoogleMeetConfiguration" enabled
    And new "UpdateIncidentGoogleMeetConfiguration" request
    And request contains "id" parameter from "REPLACE.ME"
    And body with value {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "google_meet_configurations", "attributes": {"allow_manual_meeting_creation": true, "auto_summarize": false}}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: Update an incident Google Meet configuration returns "OK" response
    Given operation "UpdateIncidentGoogleMeetConfiguration" enabled
    And new "UpdateIncidentGoogleMeetConfiguration" request
    And request contains "id" parameter from "REPLACE.ME"
    And body with value {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "google_meet_configurations", "attributes": {"allow_manual_meeting_creation": true, "auto_summarize": false}}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/incident-app
  Scenario: Update an incident configuration returns "Bad Request" response
    Given operation "UpdateIncidentConfiguration" enabled
    And new "UpdateIncidentConfiguration" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And body with value {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "incidents_configurations", "attributes": {"include_in_search": true, "include_in_analytics": true, "execute_integrations": true, "execute_notification_rules": true}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Update an incident configuration returns "Not Found" response
    Given operation "UpdateIncidentConfiguration" enabled
    And new "UpdateIncidentConfiguration" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And body with value {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "incidents_configurations", "attributes": {"include_in_search": true, "include_in_analytics": true, "execute_integrations": true, "execute_notification_rules": true}}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: Update an incident configuration returns "OK" response
    Given operation "UpdateIncidentConfiguration" enabled
    And new "UpdateIncidentConfiguration" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And body with value {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "incidents_configurations", "attributes": {"include_in_search": true, "include_in_analytics": true, "execute_integrations": true, "execute_notification_rules": true}}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/incident-app
  Scenario: Update an incident impact field returns "Bad Request" response
    Given operation "UpdateIncidentImpactField" enabled
    And new "UpdateIncidentImpactField" request
    And request contains "field_id" parameter from "REPLACE.ME"
    And body with value {"data": {"type": "impact_fields", "attributes": {"name": "customer_impact_scope", "display_name": "Customer Impact Scope", "field_type": "dropdown", "tag_key": "env", "field_choices": [{"value": "critical", "display_name": "Critical", "description": "Affects all customers"}]}, "relationships": {"incident_type": {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "incident_types"}}}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Update an incident impact field returns "Not Found" response
    Given operation "UpdateIncidentImpactField" enabled
    And new "UpdateIncidentImpactField" request
    And request contains "field_id" parameter from "REPLACE.ME"
    And body with value {"data": {"type": "impact_fields", "attributes": {"name": "customer_impact_scope", "display_name": "Customer Impact Scope", "field_type": "dropdown", "tag_key": "env", "field_choices": [{"value": "critical", "display_name": "Critical", "description": "Affects all customers"}]}, "relationships": {"incident_type": {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "incident_types"}}}}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: Update an incident impact field returns "OK" response
    Given operation "UpdateIncidentImpactField" enabled
    And new "UpdateIncidentImpactField" request
    And request contains "field_id" parameter from "REPLACE.ME"
    And body with value {"data": {"type": "impact_fields", "attributes": {"name": "customer_impact_scope", "display_name": "Customer Impact Scope", "field_type": "dropdown", "tag_key": "env", "field_choices": [{"value": "critical", "display_name": "Critical", "description": "Affects all customers"}]}, "relationships": {"incident_type": {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "incident_types"}}}}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/incident-app
  Scenario: Update an incident rule returns "Bad Request" response
    Given operation "UpdateIncidentRule" enabled
    And new "UpdateIncidentRule" request
    And request contains "rule_id" parameter from "REPLACE.ME"
    And body with value {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "incident_rules", "attributes": {"condition": {"raw_query": "severity:SEV-1", "normalized_query": "severity:SEV-1"}, "conditions": [{"field": "severity", "values": ["SEV-1", "SEV-2"]}], "task_payload": "{}", "enabled": true, "trigger": "incident_created_trigger"}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Update an incident rule returns "Not Found" response
    Given operation "UpdateIncidentRule" enabled
    And new "UpdateIncidentRule" request
    And request contains "rule_id" parameter from "REPLACE.ME"
    And body with value {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "incident_rules", "attributes": {"condition": {"raw_query": "severity:SEV-1", "normalized_query": "severity:SEV-1"}, "conditions": [{"field": "severity", "values": ["SEV-1", "SEV-2"]}], "task_payload": "{}", "enabled": true, "trigger": "incident_created_trigger"}}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: Update an incident rule returns "OK" response
    Given operation "UpdateIncidentRule" enabled
    And new "UpdateIncidentRule" request
    And request contains "rule_id" parameter from "REPLACE.ME"
    And body with value {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "incident_rules", "attributes": {"condition": {"raw_query": "severity:SEV-1", "normalized_query": "severity:SEV-1"}, "conditions": [{"field": "severity", "values": ["SEV-1", "SEV-2"]}], "task_payload": "{}", "enabled": true, "trigger": "incident_created_trigger"}}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/incident-app
  Scenario: Update an incident timestamp override returns "Bad Request" response
    Given operation "UpdateTimestampOverride" enabled
    And new "UpdateTimestampOverride" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And request contains "id" parameter from "REPLACE.ME"
    And body with value {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "incidents_timestamp_overrides", "attributes": {"timestamp_value": "2024-01-01T10:00:00.000Z"}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Update an incident timestamp override returns "Not Found" response
    Given operation "UpdateTimestampOverride" enabled
    And new "UpdateTimestampOverride" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And request contains "id" parameter from "REPLACE.ME"
    And body with value {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "incidents_timestamp_overrides", "attributes": {"timestamp_value": "2024-01-01T10:00:00.000Z"}}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: Update an incident timestamp override returns "OK" response
    Given operation "UpdateTimestampOverride" enabled
    And new "UpdateTimestampOverride" request
    And request contains "incident_id" parameter from "REPLACE.ME"
    And request contains "id" parameter from "REPLACE.ME"
    And body with value {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "incidents_timestamp_overrides", "attributes": {"timestamp_value": "2024-01-01T10:00:00.000Z"}}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/incident-app
  Scenario: Delete global incident handle returns "Not Found" response
    Given operation "DeleteGlobalIncidentHandle" enabled
    And new "DeleteGlobalIncidentHandle" request
    And request contains "incident_handle_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: List incident statuses returns "Bad Request" response
    Given operation "ListIncidentStatuses" enabled
    And new "ListIncidentStatuses" request
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: List incident statuses returns "Not Found" response
    Given operation "ListIncidentStatuses" enabled
    And new "ListIncidentStatuses" request
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: List incident statuses returns "OK" response
    Given operation "ListIncidentStatuses" enabled
    And new "ListIncidentStatuses" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/incident-app
  Scenario: Create an incident status returns "Bad Request" response
    Given operation "CreateIncidentStatus" enabled
    And new "CreateIncidentStatus" request
    And body with value {"data": {"type": "incident_statuses", "attributes": {"name": "Investigating", "description": "The team is investigating the cause of the incident.", "color": "red", "category": "live", "ordinal": "1", "is_default": false, "enabled": true}, "relationships": {"incident_type": {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "incident_types"}}}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @skip @team:ddoghq/incident-app
  Scenario: Create an incident status returns "Conflict" response
    Given operation "CreateIncidentStatus" enabled
    And there is a valid "incident_type" in the system
    And there is a valid "incident_status" in the system
    And new "CreateIncidentStatus" request
    And body with value {"data": {"type": "incident_statuses", "attributes": {"name": "{{ incident_status.data.attributes.name }}", "color": "red", "category": "live", "is_default": false}, "relationships": {"incident_type": {"data": {"id": "{{ incident_type.data.id }}", "type": "incident_types"}}}}}
    When the request is sent
    Then the response status is 409 Conflict

  @skip @team:ddoghq/incident-app
  Scenario: Create an incident status returns "Created" response
    Given operation "CreateIncidentStatus" enabled
    And there is a valid "incident_type" in the system
    And new "CreateIncidentStatus" request
    And body with value {"data": {"type": "incident_statuses", "attributes": {"name": "{{ unique }}", "description": "The team is investigating the cause of the incident.", "color": "red", "category": "live", "is_default": false, "enabled": true}, "relationships": {"incident_type": {"data": {"id": "{{ incident_type.data.id }}", "type": "incident_types"}}}}}
    When the request is sent
    Then the response status is 201 Created

  @generated @skip @team:ddoghq/incident-app
  Scenario: Create an incident status returns "Not Found" response
    Given operation "CreateIncidentStatus" enabled
    And new "CreateIncidentStatus" request
    And body with value {"data": {"type": "incident_statuses", "attributes": {"name": "Investigating", "description": "The team is investigating the cause of the incident.", "color": "red", "category": "live", "ordinal": "1", "is_default": false, "enabled": true}, "relationships": {"incident_type": {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "incident_types"}}}}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: Get an incident status returns "Bad Request" response
    Given operation "GetIncidentStatus" enabled
    And new "GetIncidentStatus" request
    And request contains "status_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Get an incident status returns "Not Found" response
    Given operation "GetIncidentStatus" enabled
    And new "GetIncidentStatus" request
    And request contains "status_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @skip @team:ddoghq/incident-app
  Scenario: Get an incident status returns "OK" response
    Given operation "GetIncidentStatus" enabled
    And there is a valid "incident_type" in the system
    And there is a valid "incident_status" in the system
    And new "GetIncidentStatus" request
    And request contains "status_id" parameter from "incident_status.data.id"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/incident-app
  Scenario: Update an incident status returns "Bad Request" response
    Given operation "UpdateIncidentStatus" enabled
    And new "UpdateIncidentStatus" request
    And request contains "status_id" parameter from "REPLACE.ME"
    And body with value {"data": {"id": "00000000-0000-0000-0000-000000000002", "type": "incident_statuses", "attributes": {"description": "The team is investigating the cause of the incident.", "color": "red", "ordinal": "1.5", "is_default": true, "enabled": true}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Update an incident status returns "Conflict" response
    Given operation "UpdateIncidentStatus" enabled
    And new "UpdateIncidentStatus" request
    And request contains "status_id" parameter from "REPLACE.ME"
    And body with value {"data": {"id": "00000000-0000-0000-0000-000000000002", "type": "incident_statuses", "attributes": {"description": "The team is investigating the cause of the incident.", "color": "red", "ordinal": "1.5", "is_default": true, "enabled": true}}}
    When the request is sent
    Then the response status is 409 Conflict

  @generated @skip @team:ddoghq/incident-app
  Scenario: Update an incident status returns "Not Found" response
    Given operation "UpdateIncidentStatus" enabled
    And new "UpdateIncidentStatus" request
    And request contains "status_id" parameter from "REPLACE.ME"
    And body with value {"data": {"id": "00000000-0000-0000-0000-000000000002", "type": "incident_statuses", "attributes": {"description": "The team is investigating the cause of the incident.", "color": "red", "ordinal": "1.5", "is_default": true, "enabled": true}}}
    When the request is sent
    Then the response status is 404 Not Found

  @skip @team:ddoghq/incident-app
  Scenario: Update an incident status returns "OK" response
    Given operation "UpdateIncidentStatus" enabled
    And there is a valid "incident_type" in the system
    And there is a valid "incident_status" in the system
    And new "UpdateIncidentStatus" request
    And request contains "status_id" parameter from "incident_status.data.id"
    And body with value {"data": {"id": "{{ incident_status.data.id }}", "type": "incident_statuses", "attributes": {"description": "The team is investigating the cause of the incident.", "color": "orange", "ordinal": "1.5", "enabled": true}}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/incident-app
  Scenario: Delete an incident status returns "Bad Request" response
    Given operation "DeleteIncidentStatus" enabled
    And new "DeleteIncidentStatus" request
    And request contains "status_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Delete an incident status returns "Conflict" response
    Given operation "DeleteIncidentStatus" enabled
    And new "DeleteIncidentStatus" request
    And request contains "status_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 409 Conflict

  @skip @team:ddoghq/incident-app
  Scenario: Delete an incident status returns "No Content" response
    Given operation "DeleteIncidentStatus" enabled
    And there is a valid "incident_type" in the system
    And there is a valid "incident_status" in the system
    And new "DeleteIncidentStatus" request
    And request contains "status_id" parameter from "incident_status.data.id"
    When the request is sent
    Then the response status is 204 No Content

  @generated @skip @team:ddoghq/incident-app
  Scenario: Delete an incident status returns "Not Found" response
    Given operation "DeleteIncidentStatus" enabled
    And new "DeleteIncidentStatus" request
    And request contains "status_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/incident-app
  Scenario: List incident transition forms returns "Bad Request" response
    Given operation "ListIncidentTransitionForms" enabled
    And new "ListIncidentTransitionForms" request
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: List incident transition forms returns "OK" response
    Given operation "ListIncidentTransitionForms" enabled
    And new "ListIncidentTransitionForms" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/incident-app
  Scenario: Create an incident transition form returns "Bad Request" response
    Given operation "CreateIncidentTransitionForm" enabled
    And new "CreateIncidentTransitionForm" request
    And body with value {"data": {"type": "transition_forms", "attributes": {"incident_state": "resolved", "elements": [{"element_type": "user_defined_field", "object_id": "00000000-0000-0000-0000-000000000003", "required": true}]}, "relationships": {"incident_type": {"data": {"id": "00000000-0000-0000-0000-000000000001", "type": "incident_types"}}}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Create an incident transition form returns "Conflict" response
    Given operation "CreateIncidentTransitionForm" enabled
    And new "CreateIncidentTransitionForm" request
    And body with value {"data": {"type": "transition_forms", "attributes": {"incident_state": "resolved", "elements": [{"element_type": "user_defined_field", "object_id": "00000000-0000-0000-0000-000000000003", "required": true}]}, "relationships": {"incident_type": {"data": {"id": "00000000-0000-0000-0000-000000000001", "type": "incident_types"}}}}}
    When the request is sent
    Then the response status is 409 Conflict

  @generated @skip @team:ddoghq/incident-app
  Scenario: Create an incident transition form returns "Created" response
    Given operation "CreateIncidentTransitionForm" enabled
    And new "CreateIncidentTransitionForm" request
    And body with value {"data": {"type": "transition_forms", "attributes": {"incident_state": "resolved", "elements": [{"element_type": "user_defined_field", "object_id": "00000000-0000-0000-0000-000000000003", "required": true}]}, "relationships": {"incident_type": {"data": {"id": "00000000-0000-0000-0000-000000000001", "type": "incident_types"}}}}}
    When the request is sent
    Then the response status is 201 Created

  @generated @skip @team:ddoghq/incident-app
  Scenario: Create an incident transition form returns "Not Found" response
    Given operation "CreateIncidentTransitionForm" enabled
    And new "CreateIncidentTransitionForm" request
    And body with value {"data": {"type": "transition_forms", "attributes": {"incident_state": "resolved", "elements": [{"element_type": "user_defined_field", "object_id": "00000000-0000-0000-0000-000000000003", "required": true}]}, "relationships": {"incident_type": {"data": {"id": "00000000-0000-0000-0000-000000000001", "type": "incident_types"}}}}}
    When the request is sent
    Then the response status is 404 Not Found

  @skip @team:ddoghq/incident-app
  Scenario: Update an incident transition form returns "Bad Request" response
    Given there is a valid "incident_type" in the system
    And there is a valid "incident_transition_form" in the system
    And operation "UpdateIncidentTransitionForm" enabled
    And new "UpdateIncidentTransitionForm" request
    And request contains "transition_form_id" parameter from "incident_transition_form.data.id"
    And body with value {"data": {"id": "{{ incident_transition_form.data.id }}", "type": "transition_forms", "attributes": {"elements": [{"element_type": "user_defined_field", "object_id": "00000000-0000-0000-0000-000000000003", "required": true}]}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/incident-app
  Scenario: Update an incident transition form returns "Conflict" response
    Given operation "UpdateIncidentTransitionForm" enabled
    And new "UpdateIncidentTransitionForm" request
    And request contains "transition_form_id" parameter from "REPLACE.ME"
    And body with value {"data": {"id": "00000000-0000-0000-0000-000000000002", "type": "transition_forms", "attributes": {"elements": [{"element_type": "user_defined_field", "object_id": "00000000-0000-0000-0000-000000000003", "required": true}]}}}
    When the request is sent
    Then the response status is 409 Conflict

  @generated @skip @team:ddoghq/incident-app
  Scenario: Update an incident transition form returns "Not Found" response
    Given operation "UpdateIncidentTransitionForm" enabled
    And new "UpdateIncidentTransitionForm" request
    And request contains "transition_form_id" parameter from "REPLACE.ME"
    And body with value {"data": {"id": "00000000-0000-0000-0000-000000000002", "type": "transition_forms", "attributes": {"elements": [{"element_type": "user_defined_field", "object_id": "00000000-0000-0000-0000-000000000003", "required": true}]}}}
    When the request is sent
    Then the response status is 404 Not Found

  @skip @team:ddoghq/incident-app
  Scenario: Update an incident transition form returns "OK" response
    Given there is a valid "incident_type" in the system
    And there is a valid "incident_transition_form" in the system
    And operation "UpdateIncidentTransitionForm" enabled
    And new "UpdateIncidentTransitionForm" request
    And request contains "transition_form_id" parameter from "incident_transition_form.data.id"
    And body with value {"data": {"id": "{{ incident_transition_form.data.id }}", "type": "transition_forms", "attributes": {"elements": []}}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.id" has the same value as "incident_transition_form.data.id"
