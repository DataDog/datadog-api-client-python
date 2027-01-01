@endpoint(rum-replay-viewership) @endpoint(rum-replay-viewership-v2)
Feature: RUM Replay Viewership
  Track and manage RUM replay session viewership. Monitor who watches replay
  sessions and maintain watch history for audit and analytics purposes.

  Background:
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "RUMReplayViewership" API

  @generated @skip @team:ddoghq/session-replay
  Scenario: Create RUM replay session watch returns "Created" response
    Given new "CreateRUMReplaySessionWatch" request
    And request contains "session_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"application_id": "abcd1234-0000-0000-abcd-1234abcd5678", "data_source": "replay", "event_id": "11111111-2222-3333-4444-555555555555", "timestamp": "2026-01-13T17:15:53.208340Z"}, "type": "rum_replay_watch"}}
    When the request is sent
    Then the response status is 201 Created

  @generated @skip @team:ddoghq/session-replay
  Scenario: Delete RUM replay session watch returns "No Content" response
    Given new "DeleteRUMReplaySessionWatch" request
    And request contains "session_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 204 No Content

  @generated @skip @team:ddoghq/session-replay
  Scenario: List RUM replay session watchers returns "OK" response
    Given new "ListRUMReplaySessionWatchers" request
    And request contains "session_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/session-replay
  Scenario: List RUM replay viewership history sessions returns "OK" response
    Given new "ListRUMReplayViewershipHistorySessions" request
    When the request is sent
    Then the response status is 200 OK
