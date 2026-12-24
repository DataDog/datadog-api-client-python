@endpoint(logs) @endpoint(logs-v2)
Feature: Logs
  Search your logs and send them to your Datadog platform over HTTP. See the
  [Log Management page](https://docs.datadoghq.com/logs/) for more
  information.

  Background:
    Given a valid "apiKeyAuth" key in the system
    And an instance of "Logs" API

  @team:ddoghq/logs-app
  Scenario: Aggregate compute events returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "AggregateLogs" request
    And body with value {"compute": [{"aggregation": "count", "interval": "5m", "type": "timeseries"}], "filter": {"from": "now-15m", "indexes": ["main"], "query": "*", "to": "now"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "meta.status" is equal to "done"

  @team:ddoghq/logs-app
  Scenario: Aggregate compute events with group by returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "AggregateLogs" request
    And body with value {"compute": [{"aggregation": "count", "interval": "5m", "type": "timeseries"}], "filter": {"from": "now-15m", "indexes": ["main"], "query": "*", "to": "now"}, "group_by": [{"facet": "host", "missing": "miss", "sort": {"type": "measure", "order": "asc", "aggregation": "pc90", "metric": "@duration"}}]}
    When the request is sent
    Then the response status is 200 OK
    And the response "meta.status" is equal to "done"

  @generated @skip @team:ddoghq/logs-app
  Scenario: Aggregate events returns "Bad Request" response
    Given a valid "appKeyAuth" key in the system
    And new "AggregateLogs" request
    And body with value {"compute": [{"aggregation": "pc90", "interval": "5m", "metric": "@duration", "type": "total"}], "filter": {"from": "now-15m", "indexes": ["main", "web"], "query": "service:web-api AND @http.status_code:[200 TO 299]", "storage_tier": "indexes", "to": "now"}, "group_by": [{"facet": "host", "histogram": {"interval": 10, "max": 100, "min": 50}, "limit": 10, "sort": {"aggregation": "count", "order": "asc"}, "total": false}], "options": {"timezone": "GMT"}, "page": {"cursor": "eyJzdGFydEF0IjoiQVFBQUFYS2tMS3pPbm40NGV3QUFBQUJCV0V0clRFdDZVbG8zY3pCRmNsbHJiVmxDWlEifQ=="}}
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/logs-app
  Scenario: Aggregate events returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "AggregateLogs" request
    And body with value {"filter": {"from": "now-15m", "indexes": ["main"], "query": "*", "to": "now"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "meta.status" is equal to "done"

  @generated @skip @team:ddoghq/logs-app
  Scenario: Cancel a logs patterns query returns "Gone" response
    Given a valid "appKeyAuth" key in the system
    And operation "DeleteLogsPatternsQuery" enabled
    And new "DeleteLogsPatternsQuery" request
    And request contains "request_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 410 Gone

  @generated @skip @team:ddoghq/logs-app
  Scenario: Cancel a logs patterns query returns "No Content" response
    Given a valid "appKeyAuth" key in the system
    And operation "DeleteLogsPatternsQuery" enabled
    And new "DeleteLogsPatternsQuery" request
    And request contains "request_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 204 No Content

  @generated @skip @team:ddoghq/logs-app
  Scenario: Cancel a logs patterns query returns "Not Found" response
    Given a valid "appKeyAuth" key in the system
    And operation "DeleteLogsPatternsQuery" enabled
    And new "DeleteLogsPatternsQuery" request
    And request contains "request_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @replay-only @skip-validation @team:ddoghq/logs-app @with-pagination
  Scenario: Get a list of logs returns "OK" response with pagination
    Given a valid "appKeyAuth" key in the system
    And new "ListLogsGet" request
    And request contains "page[limit]" parameter with value 2
    When the request with pagination is sent
    Then the response status is 200 OK
    And the response has 3 items

  @generated @skip @team:ddoghq/logs-app
  Scenario: Get a logs patterns query returns "Gone" response
    Given a valid "appKeyAuth" key in the system
    And operation "GetLogsPatternsQuery" enabled
    And new "GetLogsPatternsQuery" request
    And request contains "request_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 410 Gone

  @generated @skip @team:ddoghq/logs-app
  Scenario: Get a logs patterns query returns "Not Found" response
    Given a valid "appKeyAuth" key in the system
    And operation "GetLogsPatternsQuery" enabled
    And new "GetLogsPatternsQuery" request
    And request contains "request_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/logs-app
  Scenario: Get a logs patterns query returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And operation "GetLogsPatternsQuery" enabled
    And new "GetLogsPatternsQuery" request
    And request contains "request_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @team:ddoghq/logs-app
  Scenario: Get a quick list of logs returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "ListLogsGet" request
    And request contains "filter[query]" parameter with value "datadog-agent"
    And request contains "filter[indexes]" parameter with value ["main"]
    And request contains "filter[from]" parameter with value "2020-09-17T11:48:36+01:00"
    And request contains "filter[to]" parameter with value "2020-09-17T12:48:36+01:00"
    And request contains "page[limit]" parameter with value 5
    When the request is sent
    Then the response status is 200 OK
    And the response "data" has length 0

  @generated @skip @team:ddoghq/logs-app
  Scenario: Search logs (GET) returns "Bad Request" response
    Given a valid "appKeyAuth" key in the system
    And new "ListLogsGet" request
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/logs-app
  Scenario: Search logs (GET) returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "ListLogsGet" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/logs-app @with-pagination
  Scenario: Search logs (GET) returns "OK" response with pagination
    Given a valid "appKeyAuth" key in the system
    And new "ListLogsGet" request
    When the request with pagination is sent
    Then the response status is 200 OK

  @team:ddoghq/logs-app
  Scenario: Search logs (GET) with a page limit of 5000 returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "ListLogsGet" request
    And request contains "filter[query]" parameter with value "datadog-agent"
    And request contains "filter[indexes]" parameter with value ["main"]
    And request contains "filter[from]" parameter with value "2020-09-17T11:48:36+01:00"
    And request contains "filter[to]" parameter with value "2020-09-17T12:48:36+01:00"
    And request contains "page[limit]" parameter with value 5000
    When the request is sent
    Then the response status is 200 OK
    And the response "data" has length 0

  @generated @skip @team:ddoghq/logs-app
  Scenario: Search logs (POST) returns "Bad Request" response
    Given a valid "appKeyAuth" key in the system
    And new "ListLogs" request
    And body with value {"filter": {"from": "now-15m", "indexes": ["main", "web"], "query": "service:web-api AND @http.status_code:[200 TO 299]", "storage_tier": "indexes", "to": "now"}, "options": {"timezone": "GMT"}, "page": {"cursor": "eyJzdGFydEF0IjoiQVFBQUFYS2tMS3pPbm40NGV3QUFBQUJCV0V0clRFdDZVbG8zY3pCRmNsbHJiVmxDWlEifQ==", "limit": 25}, "sort": "timestamp"}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/logs-app
  Scenario: Search logs (POST) returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "ListLogs" request
    And body with value {"filter": {"from": "now-15m", "indexes": ["main", "web"], "query": "service:web-api AND @http.status_code:[200 TO 299]", "storage_tier": "indexes", "to": "now"}, "options": {"timezone": "GMT"}, "page": {"cursor": "eyJzdGFydEF0IjoiQVFBQUFYS2tMS3pPbm40NGV3QUFBQUJCV0V0clRFdDZVbG8zY3pCRmNsbHJiVmxDWlEifQ==", "limit": 25}, "sort": "timestamp"}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/logs-app @with-pagination
  Scenario: Search logs (POST) returns "OK" response with pagination
    Given a valid "appKeyAuth" key in the system
    And new "ListLogs" request
    And body with value {"filter": {"from": "now-15m", "indexes": ["main", "web"], "query": "service:web-api AND @http.status_code:[200 TO 299]", "storage_tier": "indexes", "to": "now"}, "options": {"timezone": "GMT"}, "page": {"cursor": "eyJzdGFydEF0IjoiQVFBQUFYS2tMS3pPbm40NGV3QUFBQUJCV0V0clRFdDZVbG8zY3pCRmNsbHJiVmxDWlEifQ==", "limit": 25}, "sort": "timestamp"}
    When the request with pagination is sent
    Then the response status is 200 OK

  @team:ddoghq/logs-app
  Scenario: Search logs returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "ListLogs" request
    And body with value {"filter": {"query": "datadog-agent", "indexes": ["main"], "from": "2020-09-17T11:48:36+01:00", "to": "2020-09-17T12:48:36+01:00"}, "sort": "timestamp", "page": {"limit": 5}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data" has length 0

  @replay-only @skip-validation @team:ddoghq/logs-app @with-pagination
  Scenario: Search logs returns "OK" response with pagination
    Given a valid "appKeyAuth" key in the system
    And new "ListLogs" request
    And body with value {"filter": {"from": "now-15m", "indexes": ["main"], "to": "now"}, "options": {"timezone": "GMT"}, "page": {"limit": 2}, "sort": "timestamp"}
    When the request with pagination is sent
    Then the response status is 200 OK
    And the response has 3 items

  @team:ddoghq/logs-app
  Scenario: Search logs with a page limit above 1000 returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And new "ListLogs" request
    And body with value {"filter": {"query": "datadog-agent", "indexes": ["main"], "from": "2020-09-17T11:48:36+01:00", "to": "2020-09-17T12:48:36+01:00"}, "sort": "timestamp", "page": {"limit": 5000}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data" has length 0

  @integration-only @skip-terraform-config @skip-validation @team:ddoghq/event-platform-intake @team:ddoghq/logs-backend @team:ddoghq/logs-federated-search @team:ddoghq/logs-routing
  Scenario: Send deflate logs returns "Request accepted for processing (always 202 empty JSON)." response
    Given new "SubmitLog" request
    And body with value [{"ddsource": "nginx", "ddtags": "env:staging,version:5.1", "hostname": "i-012345678", "message": "2019-11-19T14:37:58,995 INFO [process.name][20081] Hello World", "service": "payment"}]
    And request contains "Content-Encoding" parameter with value "deflate"
    When the request is sent
    Then the response status is 202 Response from server (always 202 empty JSON).

  @skip-terraform-config @skip-validation @team:ddoghq/event-platform-intake @team:ddoghq/logs-backend @team:ddoghq/logs-federated-search @team:ddoghq/logs-routing
  Scenario: Send deflate logs with explicit compression returns "Request accepted for processing (always 202 empty JSON)." response
    Given new "SubmitLog" request
    And body with value [{"ddsource": "nginx", "ddtags": "env:staging,version:5.1", "hostname": "i-012345678", "message": "2019-11-19T14:37:58,995 INFO [process.name][20081] Hello World", "service": "payment"}]
    And the client selects "deflate" compression
    When the request is sent
    Then the response status is 202 Response from server (always 202 empty JSON).
    And the request uses "deflate" compression

  @integration-only @skip-terraform-config @skip-validation @team:ddoghq/event-platform-intake @team:ddoghq/logs-backend @team:ddoghq/logs-federated-search @team:ddoghq/logs-routing
  Scenario: Send gzip logs returns "Request accepted for processing (always 202 empty JSON)." response
    Given new "SubmitLog" request
    And body with value [{"ddsource": "nginx", "ddtags": "env:staging,version:5.1", "hostname": "i-012345678", "message": "2019-11-19T14:37:58,995 INFO [process.name][20081] Hello World", "service": "payment"}]
    And request contains "Content-Encoding" parameter with value "gzip"
    When the request is sent
    Then the response status is 202 Request accepted for processing (always 202 empty JSON).

  @skip-terraform-config @skip-validation @team:ddoghq/event-platform-intake @team:ddoghq/logs-backend @team:ddoghq/logs-federated-search @team:ddoghq/logs-routing
  Scenario: Send gzip logs with explicit compression returns "Request accepted for processing (always 202 empty JSON)." response
    Given new "SubmitLog" request
    And body with value [{"ddsource": "nginx", "ddtags": "env:staging,version:5.1", "hostname": "i-012345678", "message": "2019-11-19T14:37:58,995 INFO [process.name][20081] Hello World", "service": "payment"}]
    And the client selects "gzip" compression
    When the request is sent
    Then the response status is 202 Request accepted for processing (always 202 empty JSON).
    And the request uses "gzip" compression

  @generated @skip @team:ddoghq/event-platform-intake @team:ddoghq/logs-backend @team:ddoghq/logs-federated-search @team:ddoghq/logs-routing
  Scenario: Send logs returns "Bad Request" response
    Given new "SubmitLog" request
    And body with value [{"ddsource": "nginx", "ddtags": "env:staging,version:5.1", "hostname": "i-012345678", "message": "2019-11-19T14:37:58,995 INFO [process.name][20081] Hello World", "service": "payment"}]
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/event-platform-intake @team:ddoghq/logs-backend @team:ddoghq/logs-federated-search @team:ddoghq/logs-routing
  Scenario: Send logs returns "Payload Too Large" response
    Given new "SubmitLog" request
    And body with value [{"ddsource": "nginx", "ddtags": "env:staging,version:5.1", "hostname": "i-012345678", "message": "2019-11-19T14:37:58,995 INFO [process.name][20081] Hello World", "service": "payment"}]
    When the request is sent
    Then the response status is 413 Payload Too Large

  @generated @skip @team:ddoghq/event-platform-intake @team:ddoghq/logs-backend @team:ddoghq/logs-federated-search @team:ddoghq/logs-routing
  Scenario: Send logs returns "Request Timeout" response
    Given new "SubmitLog" request
    And body with value [{"ddsource": "nginx", "ddtags": "env:staging,version:5.1", "hostname": "i-012345678", "message": "2019-11-19T14:37:58,995 INFO [process.name][20081] Hello World", "service": "payment"}]
    When the request is sent
    Then the response status is 408 Request Timeout

  @team:ddoghq/event-platform-intake @team:ddoghq/logs-backend @team:ddoghq/logs-federated-search @team:ddoghq/logs-routing
  Scenario: Send logs returns "Request accepted for processing (always 202 empty JSON)." response
    Given new "SubmitLog" request
    And body with value [{"ddsource": "nginx", "ddtags": "env:staging,version:5.1", "hostname": "i-012345678", "message": "2019-11-19T14:37:58,995 INFO [process.name][20081] Hello World", "service": "payment", "status": "info"}]
    When the request is sent
    Then the response status is 202 Request accepted for processing (always 202 empty JSON).

  @generated @skip @team:ddoghq/logs-app
  Scenario: Start a logs patterns query returns "Bad Request" response
    Given a valid "appKeyAuth" key in the system
    And operation "CreateLogsPatternsQuery" enabled
    And new "CreateLogsPatternsQuery" request
    And body with value {"data": {"type": "logs_patterns_query", "attributes": {"filter": {"query": "service:web-api AND @http.status_code:[200 TO 299]", "indexes": ["main", "web"], "from": "now-15m", "to": "now", "storage_tier": "indexes"}, "pattern_field": "message", "group_by": ["service", "status"], "options": {"sample_size": 10000, "samples_per_pattern": 5, "time_buckets": 10, "scaled": true, "ignore_empty_values": true, "timezone": "UTC"}}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/logs-app
  Scenario: Start a logs patterns query returns "OK" response
    Given a valid "appKeyAuth" key in the system
    And operation "CreateLogsPatternsQuery" enabled
    And new "CreateLogsPatternsQuery" request
    And body with value {"data": {"type": "logs_patterns_query", "attributes": {"filter": {"query": "service:web-api AND @http.status_code:[200 TO 299]", "indexes": ["main", "web"], "from": "now-15m", "to": "now", "storage_tier": "indexes"}, "pattern_field": "message", "group_by": ["service", "status"], "options": {"sample_size": 10000, "samples_per_pattern": 5, "time_buckets": 10, "scaled": true, "ignore_empty_values": true, "timezone": "UTC"}}}}
    When the request is sent
    Then the response status is 200 OK
