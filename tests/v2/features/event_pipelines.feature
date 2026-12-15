@endpoint(event-pipelines) @endpoint(event-pipelines-v2)
Feature: Event Pipelines
  Event pipelines parse, enrich and normalize events after intake and before
  they are stored. Each pipeline applies an ordered list of processors to
  the events that match its filter, and pipelines run in the organization's
  pipeline order.  Processors are managed inline as part of their pipeline:
  create, update, remove or reorder them by updating the pipeline.

  Background:
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "EventPipelines" API

  @team:ddoghq/event-management
  Scenario: Create an event pipeline returns "Bad Request" response
    Given operation "CreateEventPipeline" enabled
    And new "CreateEventPipeline" request
    And body with value {"data": {"type": "event_pipeline", "attributes": {"name": "{{ unique }}", "is_enabled": false, "filter": {"query": "source:datadog-api-client-test"}, "unknown_attribute": true}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/event-management
  Scenario: Create an event pipeline returns "Conflict" response
    Given operation "CreateEventPipeline" enabled
    And new "CreateEventPipeline" request
    And body with value {"data": {"attributes": {"description": "Normalize Nagios alerts and group them by host and service.", "filter": {"query": "source:nagios"}, "is_enabled": true, "name": "Nagios alerts", "processors": [{"is_enabled": false, "overwrite_existing": false, "sources": ["host", "service", "@check.name"], "type": "aggregation-key-processor"}], "tags": ["team:sre", "source:nagios"]}, "type": "event_pipeline"}}
    When the request is sent
    Then the response status is 409 Conflict

  @team:ddoghq/event-management
  Scenario: Create an event pipeline returns "Created" response
    Given operation "CreateEventPipeline" enabled
    And new "CreateEventPipeline" request
    And body with value {"data": {"type": "event_pipeline", "attributes": {"name": "{{ unique }}", "is_enabled": false, "filter": {"query": "source:datadog-api-client-test"}, "processors": [{"type": "status-remapper", "name": "Remap status", "is_enabled": true, "sources": ["state"]}]}}}
    When the request is sent
    Then the response status is 201 Created
    And the response "data.type" is equal to "event_pipeline"
    And the response "data.attributes.name" is equal to "{{ unique }}"
    And the response "data.attributes.processors[0].type" is equal to "status-remapper"

  @team:ddoghq/event-management
  Scenario: Create an event pipeline with an unknown processor type returns "Bad Request" response
    Given operation "CreateEventPipeline" enabled
    And new "CreateEventPipeline" request
    And body with value {"data": {"type": "event_pipeline", "attributes": {"name": "{{ unique }}", "is_enabled": false, "filter": {"query": "source:datadog-api-client-test"}, "processors": [{"type": "unknown-processor", "name": "Unknown processor", "is_enabled": false}]}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/event-management
  Scenario: Delete an event pipeline returns "Conflict" response
    Given operation "DeleteEventPipeline" enabled
    And new "DeleteEventPipeline" request
    And request contains "pipeline_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 409 Conflict

  @team:ddoghq/event-management
  Scenario: Delete an event pipeline returns "No Content" response
    Given operation "DeleteEventPipeline" enabled
    And there is a valid "event_pipeline" in the system
    And new "DeleteEventPipeline" request
    And request contains "pipeline_id" parameter from "event_pipeline.data.id"
    When the request is sent
    Then the response status is 204 No Content

  @team:ddoghq/event-management
  Scenario: Delete an event pipeline returns "Not Found" response
    Given operation "DeleteEventPipeline" enabled
    And new "DeleteEventPipeline" request
    And request contains "pipeline_id" parameter with value "AAAAAAAAAAAAAAAAAAAAAA"
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/event-management
  Scenario: Get an event pipeline returns "Not Found" response
    Given operation "GetEventPipeline" enabled
    And new "GetEventPipeline" request
    And request contains "pipeline_id" parameter with value "AAAAAAAAAAAAAAAAAAAAAA"
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/event-management
  Scenario: Get an event pipeline returns "OK" response
    Given operation "GetEventPipeline" enabled
    And there is a valid "event_pipeline" in the system
    And new "GetEventPipeline" request
    And request contains "pipeline_id" parameter from "event_pipeline.data.id"
    When the request is sent
    Then the response status is 200 OK
    And the response "data.id" has the same value as "event_pipeline.data.id"
    And the response "data.attributes.name" has the same value as "event_pipeline.data.attributes.name"

  @team:ddoghq/event-management
  Scenario: Get the event pipeline order returns "OK" response
    Given operation "GetEventPipelineOrder" enabled
    And new "GetEventPipelineOrder" request
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "event_pipeline_order"

  @team:ddoghq/event-management
  Scenario: List event pipelines returns "OK" response
    Given operation "ListEventPipelines" enabled
    And new "ListEventPipelines" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/event-management
  Scenario: Update an event pipeline returns "Bad Request" response
    Given operation "UpdateEventPipeline" enabled
    And new "UpdateEventPipeline" request
    And request contains "pipeline_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"description": "Normalize Nagios alerts and group them by host and service.", "filter": {"query": "source:nagios"}, "is_enabled": true, "name": "Nagios alerts", "processors": [{"is_enabled": false, "overwrite_existing": false, "sources": ["host", "service", "@check.name"], "type": "aggregation-key-processor"}], "tags": ["team:sre", "source:nagios"]}, "id": "Pt1fhF71dcYQo9kGyhGPnw", "type": "event_pipeline"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/event-management
  Scenario: Update an event pipeline returns "Conflict" response
    Given operation "UpdateEventPipeline" enabled
    And new "UpdateEventPipeline" request
    And request contains "pipeline_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"description": "Normalize Nagios alerts and group them by host and service.", "filter": {"query": "source:nagios"}, "is_enabled": true, "name": "Nagios alerts", "processors": [{"is_enabled": false, "overwrite_existing": false, "sources": ["host", "service", "@check.name"], "type": "aggregation-key-processor"}], "tags": ["team:sre", "source:nagios"]}, "id": "Pt1fhF71dcYQo9kGyhGPnw", "type": "event_pipeline"}}
    When the request is sent
    Then the response status is 409 Conflict

  @team:ddoghq/event-management
  Scenario: Update an event pipeline returns "Not Found" response
    Given operation "UpdateEventPipeline" enabled
    And new "UpdateEventPipeline" request
    And request contains "pipeline_id" parameter with value "AAAAAAAAAAAAAAAAAAAAAA"
    And body with value {"data": {"id": "AAAAAAAAAAAAAAAAAAAAAA", "type": "event_pipeline", "attributes": {"name": "{{ unique }}", "is_enabled": false, "filter": {"query": "source:datadog-api-client-test"}}}}
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/event-management
  Scenario: Update an event pipeline returns "OK" response
    Given operation "UpdateEventPipeline" enabled
    And there is a valid "event_pipeline" in the system
    And new "UpdateEventPipeline" request
    And request contains "pipeline_id" parameter from "event_pipeline.data.id"
    And body with value {"data": {"id": "{{ event_pipeline.data.id }}", "type": "event_pipeline", "attributes": {"name": "{{ unique }}-updated", "is_enabled": false, "filter": {"query": "source:datadog-api-client-test"}, "processors": [{"type": "status-remapper", "name": "Remap status", "is_enabled": true, "sources": ["state"]}]}}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.id" has the same value as "event_pipeline.data.id"
    And the response "data.attributes.name" is equal to "{{ unique }}-updated"

  @generated @skip @team:ddoghq/event-management
  Scenario: Update an event pipeline returns "Unprocessable Entity" response
    Given operation "UpdateEventPipeline" enabled
    And new "UpdateEventPipeline" request
    And request contains "pipeline_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"description": "Normalize Nagios alerts and group them by host and service.", "filter": {"query": "source:nagios"}, "is_enabled": true, "name": "Nagios alerts", "processors": [{"is_enabled": false, "overwrite_existing": false, "sources": ["host", "service", "@check.name"], "type": "aggregation-key-processor"}], "tags": ["team:sre", "source:nagios"]}, "id": "Pt1fhF71dcYQo9kGyhGPnw", "type": "event_pipeline"}}
    When the request is sent
    Then the response status is 422 Unprocessable Entity

  @team:ddoghq/event-management
  Scenario: Update the event pipeline order returns "Bad Request" response
    Given operation "UpdateEventPipelineOrder" enabled
    And new "UpdateEventPipelineOrder" request
    And body with value {"data": {"type": "event_pipeline_order", "attributes": {"pipeline_ids": ["not a valid pipeline ID!"]}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/event-management
  Scenario: Update the event pipeline order returns "Conflict" response
    Given operation "UpdateEventPipelineOrder" enabled
    And new "UpdateEventPipelineOrder" request
    And body with value {"data": {"attributes": {"pipeline_ids": ["Pt1fhF71dcYQo9kGyhGPnw", "J6wlsYaeebwmHE6nvljhUw"]}, "type": "event_pipeline_order"}}
    When the request is sent
    Then the response status is 409 Conflict

  @replay-only @team:ddoghq/event-management
  Scenario: Update the event pipeline order returns "OK" response
    Given operation "UpdateEventPipelineOrder" enabled
    And there is a valid "event_pipeline" in the system
    And there is a valid "event_pipeline_order" in the system
    And new "UpdateEventPipelineOrder" request
    And body with value {"data": {"type": "event_pipeline_order", "attributes": {"pipeline_ids": ["{{ event_pipeline_order.attributes.pipeline_ids[0] }}"]}}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.attributes.pipeline_ids[0]" has the same value as "event_pipeline_order.attributes.pipeline_ids[0]"

  @generated @skip @team:ddoghq/event-management
  Scenario: Update the event pipeline order returns "Unprocessable Entity" response
    Given operation "UpdateEventPipelineOrder" enabled
    And new "UpdateEventPipelineOrder" request
    And body with value {"data": {"attributes": {"pipeline_ids": ["Pt1fhF71dcYQo9kGyhGPnw", "J6wlsYaeebwmHE6nvljhUw"]}, "type": "event_pipeline_order"}}
    When the request is sent
    Then the response status is 422 Unprocessable Entity
