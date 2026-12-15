@endpoint(logs-archive-searches) @endpoint(logs-archive-searches-v2)
Feature: Logs Archive Searches
  Archive Search queries logs directly from long-term storage archives
  without prior rehydration and charges only for the data scanned.  A search
  runs in one of two modes. By default, it scans the archive and retains up
  to 100,000 matching logs for 24 hours on a dedicated results page. Include
  a `rehydration` object to run a Search & Rehydration instead, which
  retains the matches for a longer custom retention period and makes them
  available beyond Log Explorer, such as in Dashboards and Notebooks.  A
  search requires the `logs_write_historical_view` or
  `logs_write_archive_search` permission. Rehydration requires
  `logs_write_historical_view`.  The public API does not provide a scan-size
  estimate before creating an Archive Search. After the search completes,
  use the [Get an Archive Search][1] endpoint to retrieve the final
  `bytes_scanned` and `events_scanned` totals, which report the actual data
  scanned.  [1]: https://docs.datadoghq.com/api/latest/logs-archive-
  searches/get-an-archive-search/

  Background:
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "LogsArchiveSearches" API

  @generated @skip @team:ddoghq/logs-backend @team:ddoghq/logs-federated-search @team:ddoghq/logs-routing
  Scenario: Cancel an Archive Search returns "Bad Request" response
    Given new "CancelArchiveSearch" request
    And request contains "archive_search_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/logs-backend @team:ddoghq/logs-federated-search @team:ddoghq/logs-routing
  Scenario: Cancel an Archive Search returns "Not Found" response
    Given new "CancelArchiveSearch" request
    And request contains "archive_search_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/logs-backend @team:ddoghq/logs-federated-search @team:ddoghq/logs-routing
  Scenario: Cancel an Archive Search returns "OK" response
    Given new "CancelArchiveSearch" request
    And request contains "archive_search_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/logs-backend @team:ddoghq/logs-federated-search @team:ddoghq/logs-routing
  Scenario: Create an Archive Search returns "Bad Request" response
    Given new "CreateArchiveSearch" request
    And body with value {"data": {"attributes": {"archive_id": "mhmyYmyLTOaFYKvhNadu1w", "description": "Investigating the checkout latency spike.", "from": "2026-01-01T00:00:00Z", "name": "checkout-latency-investigation", "query": "service:checkout status:error", "rehydration": {"max_rehydrated_events": 1000000, "retention_days": 15, "tier": "standard"}, "to": "2026-01-02T00:00:00Z"}, "type": "archive_search"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/logs-backend @team:ddoghq/logs-federated-search @team:ddoghq/logs-routing
  Scenario: Create an Archive Search returns "Not Found" response
    Given new "CreateArchiveSearch" request
    And body with value {"data": {"attributes": {"archive_id": "mhmyYmyLTOaFYKvhNadu1w", "description": "Investigating the checkout latency spike.", "from": "2026-01-01T00:00:00Z", "name": "checkout-latency-investigation", "query": "service:checkout status:error", "rehydration": {"max_rehydrated_events": 1000000, "retention_days": 15, "tier": "standard"}, "to": "2026-01-02T00:00:00Z"}, "type": "archive_search"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/logs-backend @team:ddoghq/logs-federated-search @team:ddoghq/logs-routing
  Scenario: Create an Archive Search returns "OK" response
    Given new "CreateArchiveSearch" request
    And body with value {"data": {"attributes": {"archive_id": "mhmyYmyLTOaFYKvhNadu1w", "description": "Investigating the checkout latency spike.", "from": "2026-01-01T00:00:00Z", "name": "checkout-latency-investigation", "query": "service:checkout status:error", "rehydration": {"max_rehydrated_events": 1000000, "retention_days": 15, "tier": "standard"}, "to": "2026-01-02T00:00:00Z"}, "type": "archive_search"}}
    When the request is sent
    Then the response status is 200 OK


  @generated @skip @team:ddoghq/logs-backend @team:ddoghq/logs-federated-search @team:ddoghq/logs-routing
  Scenario: Get an Archive Search returns "Bad Request" response
    Given new "GetArchiveSearch" request
    And request contains "archive_search_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/logs-backend @team:ddoghq/logs-federated-search @team:ddoghq/logs-routing
  Scenario: Get an Archive Search returns "Not Found" response
    Given new "GetArchiveSearch" request
    And request contains "archive_search_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/logs-backend @team:ddoghq/logs-federated-search @team:ddoghq/logs-routing
  Scenario: Get an Archive Search returns "OK" response
    Given new "GetArchiveSearch" request
    And request contains "archive_search_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/logs-backend @team:ddoghq/logs-federated-search @team:ddoghq/logs-routing
  Scenario: List Archive Searches returns "OK" response
    Given new "ListArchiveSearches" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/logs-backend @team:ddoghq/logs-federated-search @team:ddoghq/logs-routing
  Scenario: Rehydrate an Archive Search returns "Bad Request" response
    Given new "RehydrateArchiveSearch" request
    And request contains "archive_search_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"rehydration": {"retention_days": 15, "tier": "standard"}}, "type": "archive_search"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/logs-backend @team:ddoghq/logs-federated-search @team:ddoghq/logs-routing
  Scenario: Rehydrate an Archive Search returns "Not Found" response
    Given new "RehydrateArchiveSearch" request
    And request contains "archive_search_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"rehydration": {"retention_days": 15, "tier": "standard"}}, "type": "archive_search"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/logs-backend @team:ddoghq/logs-federated-search @team:ddoghq/logs-routing
  Scenario: Rehydrate an Archive Search returns "OK" response
    Given new "RehydrateArchiveSearch" request
    And request contains "archive_search_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"rehydration": {"retention_days": 15, "tier": "standard"}}, "type": "archive_search"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/logs-backend @team:ddoghq/logs-federated-search @team:ddoghq/logs-routing
  Scenario: Rehydrate an Archive Search returns "Precondition Failed" response
    Given new "RehydrateArchiveSearch" request
    And request contains "archive_search_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"rehydration": {"retention_days": 15, "tier": "standard"}}, "type": "archive_search"}}
    When the request is sent
    Then the response status is 412 Precondition Failed

  @generated @skip @team:ddoghq/logs-backend @team:ddoghq/logs-federated-search @team:ddoghq/logs-routing
  Scenario: Create an Archive Search returns "Precondition Failed" response
    Given new "CreateArchiveSearch" request
    And body with value {"data": {"attributes": {"archive_id": "mhmyYmyLTOaFYKvhNadu1w", "description": "Investigating the checkout latency spike.", "from": "2026-01-01T00:00:00Z", "name": "checkout-latency-investigation", "query": "service:checkout status:error", "rehydration": {"max_rehydrated_events": 1000000, "retention_days": 15, "tier": "standard"}, "to": "2026-01-02T00:00:00Z"}, "type": "archive_search"}}
    When the request is sent
    Then the response status is 412 Precondition Failed
