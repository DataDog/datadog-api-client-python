@endpoint(on-call-paging) @endpoint(on-call-paging-v2)
Feature: On-Call Paging
  Trigger and manage [Datadog On-
  Call](https://docs.datadoghq.com/service_management/on-call/) pages
  directly through the Datadog API.  **Note**: On-Call Paging endpoints use
  a dedicated On-Call host for each Datadog site, not your organization's
  custom subdomain or the `api.` domain. Send all On-Call Paging requests,
  including requests to create a page, to the On-Call host for your site,
  such as `navy.oncall.datadoghq.com` for US1. The endpoint URLs on this
  page show the host for the site you select.  The host only determines
  which Datadog site receives the request. Your access token determines
  which organization the request applies to.

  Background:
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "On-CallPaging" API

  @generated @skip @team:ddoghq/on-call
  Scenario: Acknowledge On-Call Page returns "No Content." response
    Given new "AcknowledgeOnCallPage" request
    And request contains "page_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 204 No Content.

  @generated @skip @team:ddoghq/on-call
  Scenario: Create On-Call Page returns "Created." response
    Given new "CreateOnCallPage" request
    And body with value {"data": {"attributes": {"description": "Page details.", "tags": ["service:test"], "target": {"identifier": "my-team", "type": "team_handle"}, "title": "Page title", "urgency": "low"}, "type": "pages"}}
    When the request is sent
    Then the response status is 201 Created.

  @generated @skip @team:ddoghq/on-call
  Scenario: Escalate On-Call Page returns "No Content." response
    Given new "EscalateOnCallPage" request
    And request contains "page_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 204 No Content.

  @generated @skip @team:ddoghq/on-call
  Scenario: Reroute On-Call Page returns "Bad Request" response
    Given new "RerouteOnCallPage" request
    And request contains "page_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"comment": "Rerouting to the database team.", "target": {"identifier": "my-team", "type": "team_handle"}}, "type": "reroute"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/on-call
  Scenario: Reroute On-Call Page returns "No Content." response
    Given new "RerouteOnCallPage" request
    And request contains "page_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"comment": "Rerouting to the database team.", "target": {"identifier": "my-team", "type": "team_handle"}}, "type": "reroute"}}
    When the request is sent
    Then the response status is 204 No Content.

  @generated @skip @team:ddoghq/on-call
  Scenario: Resolve On-Call Page returns "No Content." response
    Given new "ResolveOnCallPage" request
    And request contains "page_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 204 No Content.
