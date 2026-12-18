@endpoint(error-tracking) @endpoint(error-tracking-v2)
Feature: Error Tracking
  View and manage issues within Error Tracking. See the [Error Tracking
  page](https://docs.datadoghq.com/error_tracking/) for more information.

  Background:
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "ErrorTracking" API

  @skip @team:ddoghq/error-tracking
  Scenario: Get the Error Tracking ingestion summary returns "Bad Request" response
    Given operation "GetErrorTrackingIngestionSummary" enabled
    And new "GetErrorTrackingIngestionSummary" request
    And request contains "filter[from]" parameter with value {{ timestamp("now") }}000
    And request contains "filter[to]" parameter with value {{ timestamp("now - 1h") }}000
    When the request is sent
    Then the response status is 400 Bad Request

  @skip @team:ddoghq/error-tracking
  Scenario: Get the Error Tracking ingestion summary returns "OK" response
    Given operation "GetErrorTrackingIngestionSummary" enabled
    And new "GetErrorTrackingIngestionSummary" request
    And request contains "filter[from]" parameter with value {{ timestamp("now - 1h") }}000
    And request contains "filter[to]" parameter with value {{ timestamp("now") }}000
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "error_tracking_ingestion_summary"
    And the response "data.attributes" has field "tracked_errors"
    And the response "data.attributes" has field "skipped_errors"

  @skip @team:ddoghq/error-tracking
  Scenario: Get the accounts affected by an issue returns "Bad Request" response
    Given operation "GetErrorTrackingIssueImpactedAccounts" enabled
    And new "GetErrorTrackingIssueImpactedAccounts" request
    And there is a valid "issue" in the system
    And request contains "issue_id" parameter from "issue.id"
    And request contains "filter[from]" parameter with value {{ timestamp("now") }}000
    And request contains "filter[to]" parameter with value {{ timestamp("now - 15d") }}000
    When the request is sent
    Then the response status is 400 Bad Request

  @skip @team:ddoghq/error-tracking
  Scenario: Get the accounts affected by an issue returns "Not Found" response
    Given operation "GetErrorTrackingIssueImpactedAccounts" enabled
    And new "GetErrorTrackingIssueImpactedAccounts" request
    And request contains "issue_id" parameter with value "67d80aa3-36ff-44b9-a694-c501a7591737"
    And request contains "filter[from]" parameter with value {{ timestamp("now - 15d") }}000
    And request contains "filter[to]" parameter with value {{ timestamp("now") }}000
    When the request is sent
    Then the response status is 404 Not Found

  @replay-only @skip @team:ddoghq/error-tracking
  Scenario: Get the accounts affected by an issue returns "OK" response
    Given operation "GetErrorTrackingIssueImpactedAccounts" enabled
    And new "GetErrorTrackingIssueImpactedAccounts" request
    And there is a valid "issue" in the system
    And request contains "issue_id" parameter from "issue.id"
    And request contains "filter[from]" parameter with value {{ timestamp("now - 15d") }}000
    And request contains "filter[to]" parameter with value {{ timestamp("now") }}000
    And request contains "filter[segment_names]" parameter with value ["VIP Customers"]
    When the request is sent
    Then the response status is 200 OK
    And the response "data.id" is equal to "{{ issue.id }}"
    And the response "data.type" is equal to "error_tracking_issue_impacted_accounts"
    And the response "data.attributes" has field "accounts"
    And the response "data.attributes" has field "segments"

  @team:ddoghq/error-tracking
  Scenario: Get the details of an error tracking issue returns "Bad Request" response
    Given new "GetIssue" request
    And request contains "issue_id" parameter with value "invalid-issue-id"
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/error-tracking
  Scenario: Get the details of an error tracking issue returns "Not Found" response
    Given new "GetIssue" request
    And there is a valid "issue" in the system
    And request contains "issue_id" parameter with value "67d80aa3-36ff-44b9-a694-c501a7591737"
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/error-tracking
  Scenario: Get the details of an error tracking issue returns "OK" response
    Given new "GetIssue" request
    And there is a valid "issue" in the system
    And request contains "issue_id" parameter from "issue.id"
    When the request is sent
    Then the response status is 200 OK
    And the response "data.id" is equal to "{{ issue.id }}"

  @team:ddoghq/error-tracking
  Scenario: Get the details of an error tracking issue with a samples bias filter but no samples include returns "Bad Request" response
    Given new "GetIssue" request
    And there is a valid "issue" in the system
    And request contains "issue_id" parameter from "issue.id"
    And request contains "filter[samples.biases]" parameter with value ["latest"]
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/error-tracking
  Scenario: Get the details of an error tracking issue with lifecycle returns "OK" response
    Given new "GetIssue" request
    And there is a valid "issue" in the system
    And request contains "issue_id" parameter from "issue.id"
    And request contains "include" parameter with value ["lifecycle"]
    When the request is sent
    Then the response status is 200 OK
    And the response "data.id" is equal to "{{ issue.id }}"
    And the response "data.relationships" has field "lifecycle"

  @replay-only @team:ddoghq/error-tracking
  Scenario: Get the details of an error tracking issue with samples returns "OK" response
    Given new "GetIssue" request
    And there is a valid "issue" in the system
    And request contains "issue_id" parameter from "issue.id"
    And request contains "include" parameter with value ["samples"]
    And request contains "filter[samples.biases]" parameter with value ["latest"]
    When the request is sent
    Then the response status is 200 OK
    And the response "data.id" is equal to "{{ issue.id }}"
    And the response "data.relationships" has field "samples"

  @skip @team:ddoghq/error-tracking
  Scenario: Get the impact of an error tracking issue returns "Bad Request" response
    Given operation "GetIssueImpact" enabled
    And new "GetIssueImpact" request
    And there is a valid "issue" in the system
    And request contains "issue_id" parameter from "issue.id"
    And request contains "filter[from]" parameter with value {{ timestamp("now") }}000
    And request contains "filter[to]" parameter with value {{ timestamp("now - 15d") }}000
    When the request is sent
    Then the response status is 400 Bad Request

  @skip @team:ddoghq/error-tracking
  Scenario: Get the impact of an error tracking issue returns "Not Found" response
    Given operation "GetIssueImpact" enabled
    And new "GetIssueImpact" request
    And request contains "issue_id" parameter with value "67d80aa3-36ff-44b9-a694-c501a7591737"
    And request contains "filter[from]" parameter with value {{ timestamp("now - 15d") }}000
    And request contains "filter[to]" parameter with value {{ timestamp("now") }}000
    When the request is sent
    Then the response status is 404 Not Found

  @replay-only @skip @team:ddoghq/error-tracking
  Scenario: Get the impact of an error tracking issue returns "OK" response
    Given operation "GetIssueImpact" enabled
    And new "GetIssueImpact" request
    And there is a valid "issue" in the system
    And request contains "issue_id" parameter from "issue.id"
    And request contains "filter[from]" parameter with value {{ timestamp("now - 15d") }}000
    And request contains "filter[to]" parameter with value {{ timestamp("now") }}000
    When the request is sent
    Then the response status is 200 OK
    And the response "data.id" is equal to "{{ issue.id }}"
    And the response "data.type" is equal to "error_tracking_issue_impact"
    And the response "data.attributes" has field "error_counts"

  @skip @team:ddoghq/error-tracking
  Scenario: Get the users affected by an issue returns "Bad Request" response
    Given operation "GetErrorTrackingIssueImpactedUsers" enabled
    And new "GetErrorTrackingIssueImpactedUsers" request
    And there is a valid "issue" in the system
    And request contains "issue_id" parameter from "issue.id"
    And request contains "filter[from]" parameter with value {{ timestamp("now") }}000
    And request contains "filter[to]" parameter with value {{ timestamp("now - 15d") }}000
    When the request is sent
    Then the response status is 400 Bad Request

  @skip @team:ddoghq/error-tracking
  Scenario: Get the users affected by an issue returns "Not Found" response
    Given operation "GetErrorTrackingIssueImpactedUsers" enabled
    And new "GetErrorTrackingIssueImpactedUsers" request
    And request contains "issue_id" parameter with value "67d80aa3-36ff-44b9-a694-c501a7591737"
    And request contains "filter[from]" parameter with value {{ timestamp("now - 15d") }}000
    And request contains "filter[to]" parameter with value {{ timestamp("now") }}000
    When the request is sent
    Then the response status is 404 Not Found

  @replay-only @skip @team:ddoghq/error-tracking
  Scenario: Get the users affected by an issue returns "OK" response
    Given operation "GetErrorTrackingIssueImpactedUsers" enabled
    And new "GetErrorTrackingIssueImpactedUsers" request
    And there is a valid "issue" in the system
    And request contains "issue_id" parameter from "issue.id"
    And request contains "filter[from]" parameter with value {{ timestamp("now - 15d") }}000
    And request contains "filter[to]" parameter with value {{ timestamp("now") }}000
    And request contains "filter[segment_names]" parameter with value ["Power Users"]
    And request contains "filter[segment_only]" parameter with value true
    When the request is sent
    Then the response status is 200 OK
    And the response "data.id" is equal to "{{ issue.id }}"
    And the response "data.type" is equal to "error_tracking_issue_impacted_users"
    And the response "data.attributes" has field "users"
    And the response "data.attributes" has field "segments"

  @skip @team:ddoghq/error-tracking
  Scenario: List Error Tracking skip reasons returns "Bad Request" response
    Given operation "ListErrorTrackingSkipReasons" enabled
    And new "ListErrorTrackingSkipReasons" request
    And request contains "filter[source]" parameter with value ["invalid-source"]
    When the request is sent
    Then the response status is 400 Bad Request

  @skip @team:ddoghq/error-tracking
  Scenario: List Error Tracking skip reasons returns "OK" response
    Given operation "ListErrorTrackingSkipReasons" enabled
    And new "ListErrorTrackingSkipReasons" request
    When the request is sent
    Then the response status is 200 OK
    And the response "data[0].type" is equal to "error_tracking_skip_reason"

  @generated @skip @team:ddoghq/error-tracking
  Scenario: Remove the assignee of an issue returns "Bad Request" response
    Given new "DeleteIssueAssignee" request
    And request contains "issue_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/error-tracking
  Scenario: Remove the assignee of an issue returns "No Content" response
    Given new "DeleteIssueAssignee" request
    And there is a valid "issue" in the system
    And request contains "issue_id" parameter from "issue.id"
    When the request is sent
    Then the response status is 204 No Content

  @team:ddoghq/error-tracking
  Scenario: Remove the assignee of an issue returns "Not Found" response
    Given new "DeleteIssueAssignee" request
    And request contains "issue_id" parameter with value "67d80aa3-36ff-44b9-a694-c501a7591737"
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/error-tracking
  Scenario: Search error tracking issues returns "Bad Request" response
    Given new "SearchIssues" request
    And body with value {"data": {"attributes": {"query": "service:orders-* AND @language:go", "from": 1671612804000, "to": 1671620004000, "track": "invalid-track"}, "type": "search_request"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/error-tracking
  Scenario: Search error tracking issues returns "OK" response
    Given new "SearchIssues" request
    And body with value {"data": {"attributes": {"query": "service:orders-* AND @language:go", "from": 1671612804000, "to": 1671620004000, "track": "trace"}, "type": "search_request"}}
    When the request is sent
    Then the response status is 200 OK

  @skip @team:ddoghq/error-tracking
  Scenario: Snooze an issue returns "Bad Request" response
    Given operation "SnoozeIssue" enabled
    And new "SnoozeIssue" request
    And there is a valid "issue" in the system
    And request contains "issue_id" parameter from "issue.id"
    And body with value {"data": {"attributes": {"condition": {"kind": "OCCURRENCES"}}, "id": "{{ issue.id }}", "type": "error_tracking_issue"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @skip @team:ddoghq/error-tracking
  Scenario: Snooze an issue returns "Not Found" response
    Given operation "SnoozeIssue" enabled
    And new "SnoozeIssue" request
    And request contains "issue_id" parameter with value "67d80aa3-36ff-44b9-a694-c501a7591737"
    And body with value {"data": {"attributes": {"condition": {"kind": "ELAPSED_TIME", "duration": "168h"}}, "id": "67d80aa3-36ff-44b9-a694-c501a7591737", "type": "error_tracking_issue"}}
    When the request is sent
    Then the response status is 404 Not Found

  @skip @team:ddoghq/error-tracking
  Scenario: Snooze an issue returns "OK" response
    Given operation "SnoozeIssue" enabled
    And new "SnoozeIssue" request
    And there is a valid "issue" in the system
    And request contains "issue_id" parameter from "issue.id"
    And body with value {"data": {"attributes": {"condition": {"kind": "ELAPSED_TIME", "duration": "168h"}}, "id": "{{ issue.id }}", "type": "error_tracking_issue"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.id" is equal to "{{ issue.id }}"
    And the response "data.attributes.state" is equal to "IGNORED"
    And the response "data.relationships" has field "watches"

  @team:ddoghq/error-tracking
  Scenario: Update the assignee of an issue returns "Bad Request" response
    Given new "UpdateIssueAssignee" request
    And there is a valid "issue" in the system
    And request contains "issue_id" parameter from "issue.id"
    And body with value {"data": {"id": "invalid-id", "type": "assignee"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/error-tracking
  Scenario: Update the assignee of an issue returns "Not Found" response
    Given new "UpdateIssueAssignee" request
    And request contains "issue_id" parameter with value "67d80aa3-36ff-44b9-a694-c501a7591737"
    And body with value {"data": {"id": "87cb11a0-278c-440a-99fe-701223c80296", "type": "assignee"}}
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/error-tracking
  Scenario: Update the assignee of an issue returns "OK" response
    Given new "UpdateIssueAssignee" request
    And there is a valid "issue" in the system
    And request contains "issue_id" parameter from "issue.id"
    And body with value {"data": {"id": "87cb11a0-278c-440a-99fe-701223c80296", "type": "assignee"}}
    When the request is sent
    Then the response status is 200 OK

  @team:ddoghq/error-tracking
  Scenario: Update the state of an issue returns "Bad Request" response
    Given new "UpdateIssueState" request
    And there is a valid "issue" in the system
    And request contains "issue_id" parameter from "issue.id"
    And body with value {"data": {"attributes": {"state": "invalid-state"}, "id": "{{ issue.id }}", "type": "error_tracking_issue"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/error-tracking
  Scenario: Update the state of an issue returns "Not Found" response
    Given new "UpdateIssueState" request
    And request contains "issue_id" parameter with value "67d80aa3-36ff-44b9-a694-c501a7591737"
    And body with value {"data": {"attributes": {"state": "resolved"}, "id": "67d80aa3-36ff-44b9-a694-c501a7591737", "type": "error_tracking_issue"}}
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/error-tracking
  Scenario: Update the state of an issue returns "OK" response
    Given new "UpdateIssueState" request
    And there is a valid "issue" in the system
    And request contains "issue_id" parameter from "issue.id"
    And body with value {"data": {"attributes": {"state": "RESOLVED"}, "id": "{{ issue.id }}", "type": "error_tracking_issue"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.attributes.state" is equal to "RESOLVED"

  @skip @team:ddoghq/error-tracking
  Scenario: Add a team owner to an issue returns "Bad Request" response
    Given operation "AddErrorTrackingIssueTeamOwner" enabled
    And new "AddErrorTrackingIssueTeamOwner" request
    And there is a valid "issue" in the system
    And request contains "issue_id" parameter from "issue.id"
    And body with value {"data": {"id": "67d80aa3-36ff-44b9-a694-c501a7591737", "type": "team"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @skip @team:ddoghq/error-tracking
  Scenario: Add a team owner to an issue returns "Not Found" response
    Given operation "AddErrorTrackingIssueTeamOwner" enabled
    And new "AddErrorTrackingIssueTeamOwner" request
    And there is a valid "dd_team" in the system
    And request contains "issue_id" parameter with value "67d80aa3-36ff-44b9-a694-c501a7591737"
    And body with value {"data": {"id": "{{ dd_team.data.id }}", "type": "team"}}
    When the request is sent
    Then the response status is 404 Not Found

  @skip @team:ddoghq/error-tracking
  Scenario: Add a team owner to an issue returns "OK" response
    Given operation "AddErrorTrackingIssueTeamOwner" enabled
    And new "AddErrorTrackingIssueTeamOwner" request
    And there is a valid "issue" in the system
    And there is a valid "dd_team" in the system
    And request contains "issue_id" parameter from "issue.id"
    And body with value {"data": {"id": "{{ dd_team.data.id }}", "type": "team"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.id" is equal to "{{ issue.id }}"
    And the response "data.relationships.team_owners.data" has item with field "id" with value "{{ dd_team.data.id }}"

  @skip @team:ddoghq/error-tracking
  Scenario: Remove a team owner from an issue returns "Bad Request" response
    Given operation "RemoveErrorTrackingIssueTeamOwner" enabled
    And new "RemoveErrorTrackingIssueTeamOwner" request
    And there is a valid "issue" in the system
    And request contains "issue_id" parameter from "issue.id"
    And request contains "team_id" parameter with value "invalid-id"
    When the request is sent
    Then the response status is 400 Bad Request

  @skip @team:ddoghq/error-tracking
  Scenario: Remove a team owner from an issue returns "No Content" response
    Given operation "RemoveErrorTrackingIssueTeamOwner" enabled
    And operation "AddErrorTrackingIssueTeamOwner" enabled
    And new "RemoveErrorTrackingIssueTeamOwner" request
    And there is a valid "issue" in the system
    And there is a valid "dd_team" in the system
    And there is a valid "issue_team_owner" in the system
    And request contains "issue_id" parameter from "issue.id"
    And request contains "team_id" parameter from "dd_team.data.id"
    When the request is sent
    Then the response status is 204 No Content

  @skip @team:ddoghq/error-tracking
  Scenario: Remove a team owner from an issue returns "Not Found" response
    Given operation "RemoveErrorTrackingIssueTeamOwner" enabled
    And new "RemoveErrorTrackingIssueTeamOwner" request
    And there is a valid "dd_team" in the system
    And request contains "issue_id" parameter with value "67d80aa3-36ff-44b9-a694-c501a7591737"
    And request contains "team_id" parameter from "dd_team.data.id"
    When the request is sent
    Then the response status is 404 Not Found
