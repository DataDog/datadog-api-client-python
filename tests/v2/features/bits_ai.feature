@endpoint(bits-ai) @endpoint(bits-ai-v2)
Feature: Bits AI
  Use the Bits AI endpoints to retrieve AI-powered investigations.

  Background:
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "BitsAI" API

  @generated @skip @team:ddoghq/bits-ai
  Scenario: Get a Bits AI investigation returns "Bad Request" response
    Given new "GetInvestigation" request
    And request contains "id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/bits-ai
  Scenario: Get a Bits AI investigation returns "Not Found" response
    Given new "GetInvestigation" request
    And request contains "id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/bits-ai
  Scenario: Get a Bits AI investigation returns "OK" response
    Given new "GetInvestigation" request
    And request contains "id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/bits-ai
  Scenario: List Bits AI investigations returns "Bad Request" response
    Given new "ListInvestigations" request
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/bits-ai
  Scenario: List Bits AI investigations returns "OK" response
    Given new "ListInvestigations" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/bits-ai @with-pagination
  Scenario: List Bits AI investigations returns "OK" response with pagination
    Given new "ListInvestigations" request
    When the request with pagination is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/bits-ai
  Scenario: Resume a Bits AI investigation returns "Bad Request" response
    Given operation "ResumeInvestigation" enabled
    And new "ResumeInvestigation" request
    And request contains "id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"message": "Check the deployment timeline."}, "type": "resume_investigation_request"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/bits-ai
  Scenario: Resume a Bits AI investigation returns "Conflict" response
    Given operation "ResumeInvestigation" enabled
    And new "ResumeInvestigation" request
    And request contains "id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"message": "Check the deployment timeline."}, "type": "resume_investigation_request"}}
    When the request is sent
    Then the response status is 409 Conflict

  @generated @skip @team:ddoghq/bits-ai
  Scenario: Resume a Bits AI investigation returns "Not Found" response
    Given operation "ResumeInvestigation" enabled
    And new "ResumeInvestigation" request
    And request contains "id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"message": "Check the deployment timeline."}, "type": "resume_investigation_request"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/bits-ai
  Scenario: Resume a Bits AI investigation returns "OK" response
    Given operation "ResumeInvestigation" enabled
    And new "ResumeInvestigation" request
    And request contains "id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"message": "Check the deployment timeline."}, "type": "resume_investigation_request"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/bits-ai
  Scenario: Steer a Bits AI investigation returns "Bad Request" response
    Given operation "SteerInvestigation" enabled
    And new "SteerInvestigation" request
    And request contains "id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"message": "Focus on the checkout service."}, "type": "steer_investigation_request"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/bits-ai
  Scenario: Steer a Bits AI investigation returns "Not Found" response
    Given operation "SteerInvestigation" enabled
    And new "SteerInvestigation" request
    And request contains "id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"message": "Focus on the checkout service."}, "type": "steer_investigation_request"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/bits-ai
  Scenario: Steer a Bits AI investigation returns "OK" response
    Given operation "SteerInvestigation" enabled
    And new "SteerInvestigation" request
    And request contains "id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"message": "Focus on the checkout service."}, "type": "steer_investigation_request"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/bits-ai
  Scenario: Trigger a Bits AI investigation returns "Bad Request" response
    Given new "TriggerInvestigation" request
    And body with value {"data": {"attributes": {"trigger": {"monitor_alert_trigger": {"event_id": "1234567890123456789", "event_ts": 1700000000000, "monitor_id": 12345678}, "type": "monitor_alert_trigger"}}, "type": "trigger_investigation_request"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/bits-ai
  Scenario: Trigger a Bits AI investigation returns "OK" response
    Given new "TriggerInvestigation" request
    And body with value {"data": {"attributes": {"trigger": {"monitor_alert_trigger": {"event_id": "1234567890123456789", "event_ts": 1700000000000, "monitor_id": 12345678}, "type": "monitor_alert_trigger"}}, "type": "trigger_investigation_request"}}
    When the request is sent
    Then the response status is 200 OK
