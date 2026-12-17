@endpoint(rum) @endpoint(rum-v2)
Feature: RUM
  Manage your Real User Monitoring (RUM) applications, and search or
  aggregate your RUM events over HTTP. See the [RUM & Session Replay
  page](https://docs.datadoghq.com/real_user_monitoring/) for more
  information.

  Background:
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "RUM" API

  @team:ddoghq/rum-backend
  Scenario: Aggregate RUM events returns "Bad Request" response
    Given new "AggregateRUMEvents" request
    And body with value {"compute": [{"aggregation": "count", "type": "total"}], "filter": {"from": "invalid_date", "query": "@type:view", "to": "now"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/rum-backend
  Scenario: Aggregate RUM events returns "OK" response
    Given new "AggregateRUMEvents" request
    And body with value {"compute": [{"aggregation": "pc90", "metric": "@view.time_spent", "type": "total"}], "filter": {"from": "now-15m", "query": "@type:view AND @session.type:user", "to": "now"}, "group_by": [{"facet": "@view.time_spent", "limit": 10, "total": false}], "options": {"timezone": "GMT"}, "page": { "limit": 25}}
    When the request is sent
    Then the response status is 200 OK
    And the response "meta.status" is equal to "done"
    And the response "data.buckets" has length 0

  @generated @skip @team:ddoghq/rum-backend
  Scenario: Aggregate RUM session timeseries returns "Bad Request" response
    Given new "AggregateRUMTimeseries" request
    And request contains "session_id" parameter from "REPLACE.ME"
    And request contains "application_id" parameter from "REPLACE.ME"
    And request contains "timeseries_name" parameter from "REPLACE.ME"
    And request contains "from" parameter from "REPLACE.ME"
    And request contains "to" parameter from "REPLACE.ME"
    And request contains "aggregations" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/rum-backend
  Scenario: Aggregate RUM session timeseries returns "Successful response" response
    Given new "AggregateRUMTimeseries" request
    And request contains "session_id" parameter with value "2e3e5d49-2833-4fdf-944d-dc73cd6676c8"
    And request contains "application_id" parameter with value "134f6c05-7da5-42bf-93d6-5f8f17166b21"
    And request contains "timeseries_name" parameter with value "cpu"
    And request contains "from" parameter with value 1785924000000
    And request contains "to" parameter with value 1785924001000
    And request contains "aggregations" parameter with value ["min", "max"]
    When the request is sent
    Then the response status is 200 Successful response
    And the response "data.type" is equal to "timeseries_aggregate"
    And the response "data.attributes.schema" is equal to "object-v2"
    And the response "data.attributes.count" is equal to 0

  @team:ddoghq/rum-backend
  Scenario: Create a new RUM application returns "Bad Request" response
    Given new "CreateRUMApplication" request
    And body with value {"data": {"attributes": {"name": "test-rum-{{ unique_hash }}", "type": "browser", "rum_event_processing_state": "INVALID_STATE"}, "type": "rum_application_create"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @skip-validation @team:ddoghq/rum-backend
  Scenario: Create a new RUM application returns "Created" response
    Given new "CreateRUMApplication" request
    And body with value {"data": {"attributes": {"name": "test-rum-{{ unique_hash }}", "type": "ios"}, "type": "rum_application_create"}}
    When the request is sent
    Then the response status is 201 Created
    And the response "data.type" is equal to "rum_application"
    And the response "data.attributes.type" is equal to "ios"
    And the response "data.attributes.name" is equal to "test-rum-{{ unique_hash }}"
    And the response "data.attributes.product_scales.rum_event_processing_scale.state" is equal to "ALL"
    And the response "data.attributes.product_scales.product_analytics_retention_scale.state" is equal to "NONE"
    And the response "data.attributes.product_scales.rum_event_processing_scale" has field "last_modified_at"
    And the response "data.attributes.product_scales.product_analytics_retention_scale" has field "last_modified_at"

  @skip-validation @team:ddoghq/rum-backend
  Scenario: Create a new RUM application with Product Scales returns "Created" response
    Given new "CreateRUMApplication" request
    And body with value {"data": {"attributes": {"name": "test-rum-with-product-scales-{{ unique_hash }}", "type": "browser", "rum_event_processing_state": "ERROR_FOCUSED_MODE", "product_analytics_retention_state": "NONE"}, "type": "rum_application_create"}}
    When the request is sent
    Then the response status is 201 Created
    And the response "data.type" is equal to "rum_application"
    And the response "data.attributes.name" is equal to "test-rum-with-product-scales-{{ unique_hash }}"
    And the response "data.attributes.product_scales.rum_event_processing_scale.state" is equal to "ERROR_FOCUSED_MODE"
    And the response "data.attributes.product_scales.product_analytics_retention_scale.state" is equal to "NONE"
    And the response "data.attributes.product_scales.rum_event_processing_scale" has field "last_modified_at"
    And the response "data.attributes.product_scales.product_analytics_retention_scale" has field "last_modified_at"

  @skip-validation @team:ddoghq/rum-backend
  Scenario: Create a new RUM application without default retention filters returns "Created" response
    Given new "CreateRUMApplication" request
    And body with value {"data": {"attributes": {"name": "test-rum-no-default-rf-{{ unique_hash }}", "type": "browser", "create_default_retention_filters": false}, "type": "rum_application_create"}}
    When the request is sent
    Then the response status is 201 Created
    And the response "data.type" is equal to "rum_application"
    And the response "data.attributes.name" is equal to "test-rum-no-default-rf-{{ unique_hash }}"
    And the response "data.attributes.type" is equal to "browser"

  @generated @skip @team:ddoghq/rum-backend
  Scenario: Delete a RUM application returns "Bad Request" response
    Given new "DeleteRUMApplication" request
    And request contains "id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @skip-validation @team:ddoghq/rum-backend
  Scenario: Delete a RUM application returns "No Content" response
    Given there is a valid "rum_application" in the system
    And new "DeleteRUMApplication" request
    And request contains "id" parameter from "rum_application.data.id"
    When the request is sent
    Then the response status is 204 No Content

  @team:ddoghq/rum-backend
  Scenario: Delete a RUM application returns "Not Found" response
    Given new "DeleteRUMApplication" request
    And request contains "id" parameter with value "abcd1234-0000-0000-abcd-1234abcd5678"
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/rum-backend
  Scenario: Delete source maps returns "Bad Request" response
    Given new "DeleteSourcemaps" request
    And request contains "mapkind" parameter with value "js"
    And request contains "dry_run" parameter with value true
    And request contains "symbol_type" parameter with value "sourcemap"
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/rum-backend
  Scenario: Delete source maps returns "Not Found" response
    Given new "DeleteSourcemaps" request
    And request contains "mapkind" parameter with value "wasm"
    And request contains "dry_run" parameter with value false
    And request contains "symbol_type" parameter with value "sourcemap"
    And request contains "filter[service]" parameter with value ["nonexistent-svc-{{ unique_lower_alnum }}"]
    And request contains "filter[version]" parameter with value ["0.0.0-none"]
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/rum-backend
  Scenario: Delete source maps returns "OK" response
    Given new "DeleteSourcemaps" request
    And request contains "mapkind" parameter with value "wasm"
    And request contains "dry_run" parameter with value true
    And request contains "symbol_type" parameter with value "sourcemap"
    And request contains "filter[service]" parameter with value ["nonexistent-svc"]
    And request contains "filter[version]" parameter with value ["0.0.0-none"]
    When the request is sent
    Then the response status is 200 OK
    And the response "data" has length 0

  @skip-go @skip-java @skip-python @team:ddoghq/rum-backend
  Scenario: Get GeoIP processing configuration returns "Bad Request" response
    Given new "GetRUMGeoIPProcessing" request
    And request contains "app_id" parameter with value "not-a-uuid"
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/rum-backend
  Scenario: Get GeoIP processing configuration returns "Not Found" response
    Given new "GetRUMGeoIPProcessing" request
    And request contains "app_id" parameter with value "00000000-0000-0000-0000-000000000000"
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/rum-backend
  Scenario: Get GeoIP processing configuration returns "OK" response
    Given there is a valid "rum_application" in the system
    And new "GetRUMGeoIPProcessing" request
    And request contains "app_id" parameter from "rum_application.data.id"
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "rum_geoip_processing"
    And the response "data.id" has the same value as "rum_application.data.id"

  @team:ddoghq/rum-backend
  Scenario: Get a JavaScript source map returns "Bad Request" response
    Given new "GetSourcemaps" request
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/rum-backend
  Scenario: Get a JavaScript source map returns "Not Found" response
    Given new "GetSourcemaps" request
    And request contains "debug_id" parameter with value "00000000-0000-4000-8000-000000000001"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/rum-backend
  Scenario: Get a JavaScript source map returns "OK" response
    Given new "GetSourcemaps" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/rum-backend
  Scenario: Get a RUM application returns "Bad Request" response
    Given new "GetRUMApplication" request
    And request contains "id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/rum-backend
  Scenario: Get a RUM application returns "Not Found" response
    Given new "GetRUMApplication" request
    And request contains "id" parameter with value "abcd1234-0000-0000-abcd-1234abcd5678"
    When the request is sent
    Then the response status is 404 Not Found

  @skip-validation @team:ddoghq/rum-backend
  Scenario: Get a RUM application returns "OK" response
    Given there is a valid "rum_application" in the system
    And new "GetRUMApplication" request
    And request contains "id" parameter from "rum_application.data.id"
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "rum_application"
    And the response "data.attributes.type" is equal to "ios"
    And the response "data.attributes.name" is equal to "test-rum-{{ unique_hash }}"
    And the response "data.attributes" has field "product_scales"

  @team:ddoghq/rum-backend
  Scenario: Get a list of RUM events returns "Bad Request" response
    Given new "ListRUMEvents" request
    And request contains "filter[from]" parameter with value "invalid_date"
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/rum-backend
  Scenario: Get a list of RUM events returns "OK" response
    Given new "ListRUMEvents" request
    When the request is sent
    Then the response status is 200 OK

  @replay-only @skip-validation @team:ddoghq/rum-backend @with-pagination
  Scenario: Get a list of RUM events returns "OK" response with pagination
    Given new "ListRUMEvents" request
    And request contains "page[limit]" parameter with value 2
    When the request with pagination is sent
    Then the response status is 200 OK
    And the response has 3 items

  @team:ddoghq/rum-backend
  Scenario: Get service repository information returns "Bad Request" response
    Given new "GetServiceRepositoryInfo" request
    And body with value {"data": {"attributes": {"service": "my-web-service"}, "type": "service_repository_info"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/rum-backend
  Scenario: Get service repository information returns "OK" response
    Given new "GetServiceRepositoryInfo" request
    And body with value {"data": {"attributes": {"debug_id": "00000000-0000-4000-8000-000000000001"}, "type": "service_repository_info"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.id" is equal to "00000000-0000-4000-8000-000000000001"

  @skip-ruby @team:ddoghq/rum-backend
  Scenario: List all the RUM applications returns "Bad Request" response
    Given new "GetRUMApplications" request
    And request contains "filter[rum_event_processing_state]" parameter with value "INVALID_STATE"
    When the request is sent
    Then the response status is 400 Bad Request

  @skip-validation @team:ddoghq/rum-backend
  Scenario: List all the RUM applications returns "OK" response
    Given there is a valid "rum_application" in the system
    And new "GetRUMApplications" request
    When the request is sent
    Then the response status is 200 OK
    And the response "data" has item with field "attributes.application_id" with value "{{ rum_application.data.id }}"
    And the response "data" has item with field "attributes.product_scales.rum_event_processing_scale.state" with value "ALL"
    And the response "data" has item with field "attributes.product_scales.product_analytics_retention_scale.state" with value "NONE"

  @team:ddoghq/rum-backend
  Scenario: List source maps returns "Bad Request" response
    Given new "ListSourcemaps" request
    And request contains "mapkind" parameter with value "js"
    And request contains "symbol_type" parameter with value "sourcemap"
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/rum-backend
  Scenario: List source maps returns "OK" response
    Given new "ListSourcemaps" request
    And request contains "mapkind" parameter with value "wasm"
    And request contains "symbol_type" parameter with value "sourcemap"
    And request contains "filter[service]" parameter with value ["my-wasm-app"]
    And request contains "filter[version]" parameter with value ["1.0.0"]
    When the request is sent
    Then the response status is 200 OK
    And the response "data" has length 0

  @generated @skip @team:ddoghq/rum-backend
  Scenario: List source maps returns "Request Entity Too Large" response
    Given new "ListSourcemaps" request
    When the request is sent
    Then the response status is 413 Request Entity Too Large

  @generated @skip @team:ddoghq/rum-backend
  Scenario: Query RUM session timeseries returns "Bad Request" response
    Given new "QueryRUMTimeseries" request
    And request contains "session_id" parameter from "REPLACE.ME"
    And request contains "application_id" parameter from "REPLACE.ME"
    And request contains "timeseries_name" parameter from "REPLACE.ME"
    And request contains "from" parameter from "REPLACE.ME"
    And request contains "to" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/rum-backend
  Scenario: Query RUM session timeseries returns "Successful response" response
    Given new "QueryRUMTimeseries" request
    And request contains "session_id" parameter with value "2e3e5d49-2833-4fdf-944d-dc73cd6676c8"
    And request contains "application_id" parameter with value "134f6c05-7da5-42bf-93d6-5f8f17166b21"
    And request contains "timeseries_name" parameter with value "cpu"
    And request contains "from" parameter with value 1785924000000
    And request contains "to" parameter with value 1785924001000
    When the request is sent
    Then the response status is 200 Successful response
    And the response "data.type" is equal to "timeseries"
    And the response "data.attributes.schema" is equal to "object-v2"
    And the response "data.attributes.data.timestamps" has length 0

  @team:ddoghq/rum-backend
  Scenario: Restore source maps returns "Bad Request" response
    Given new "RestoreSourcemaps" request
    And request contains "mapkind" parameter with value "js"
    And request contains "dry_run" parameter with value true
    And request contains "symbol_type" parameter with value "sourcemap"
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/rum-backend
  Scenario: Restore source maps returns "Not Found" response
    Given new "RestoreSourcemaps" request
    And request contains "mapkind" parameter with value "wasm"
    And request contains "dry_run" parameter with value false
    And request contains "symbol_type" parameter with value "sourcemap"
    And request contains "filter[service]" parameter with value ["nonexistent-svc-{{ unique_lower_alnum }}"]
    And request contains "filter[version]" parameter with value ["0.0.0-none"]
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/rum-backend
  Scenario: Restore source maps returns "OK" response
    Given new "RestoreSourcemaps" request
    And request contains "mapkind" parameter with value "wasm"
    And request contains "dry_run" parameter with value true
    And request contains "symbol_type" parameter with value "sourcemap"
    And request contains "filter[service]" parameter with value ["nonexistent-svc"]
    And request contains "filter[version]" parameter with value ["0.0.0-none"]
    When the request is sent
    Then the response status is 200 OK
    And the response "data" has length 0

  @team:ddoghq/rum-backend
  Scenario: Search RUM events returns "Bad Request" response
    Given new "SearchRUMEvents" request
    And body with value {"filter": {"from": "invalid_date", "query": "@type:session", "to": "now"}, "page": {"limit": 25}, "sort": "timestamp"}
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/rum-backend
  Scenario: Search RUM events returns "OK" response
    Given new "SearchRUMEvents" request
    And body with value {"filter": {"from": "now-15m", "query": "@type:session AND @session.type:user", "to": "now"}, "options": {"time_offset": 0, "timezone": "GMT"}, "page": {"limit": 25}, "sort": "timestamp"}
    When the request is sent
    Then the response status is 200 OK

  @replay-only @skip-validation @team:ddoghq/rum-backend @with-pagination
  Scenario: Search RUM events returns "OK" response with pagination
    Given new "SearchRUMEvents" request
    And body with value {"filter": {"from": "now-15m", "query": "@type:session AND @session.type:user", "to": "now"}, "options": {"time_offset": 0, "timezone": "GMT"}, "page": {"limit": 2}, "sort": "timestamp"}
    When the request with pagination is sent
    Then the response status is 200 OK
    And the response has 3 items

  @skip-go @skip-java @skip-python @team:ddoghq/rum-backend
  Scenario: Update GeoIP processing configuration returns "Bad Request" response
    Given new "UpdateRUMGeoIPProcessing" request
    And request contains "app_id" parameter with value "not-a-uuid"
    And body with value {"data": {"attributes": {"remove_ip": true}, "id": "not-a-uuid", "type": "rum_geoip_processing"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/rum-backend
  Scenario: Update GeoIP processing configuration returns "Conflict" response
    Given there is a valid "rum_application" in the system
    And new "UpdateRUMGeoIPProcessing" request
    And request contains "app_id" parameter from "rum_application.data.id"
    And body with value {"data": {"attributes": {"remove_ip": true}, "id": "00000000-0000-0000-0000-000000000000", "type": "rum_geoip_processing"}}
    When the request is sent
    Then the response status is 409 Conflict

  @team:ddoghq/rum-backend
  Scenario: Update GeoIP processing configuration returns "Not Found" response
    Given new "UpdateRUMGeoIPProcessing" request
    And request contains "app_id" parameter with value "00000000-0000-0000-0000-000000000000"
    And body with value {"data": {"attributes": {"remove_ip": true}, "id": "00000000-0000-0000-0000-000000000000", "type": "rum_geoip_processing"}}
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/rum-backend
  Scenario: Update GeoIP processing configuration returns "OK" response
    Given there is a valid "rum_application" in the system
    And new "UpdateRUMGeoIPProcessing" request
    And request contains "app_id" parameter from "rum_application.data.id"
    And body with value {"data": {"attributes": {"remove_geo": false, "remove_ip": true}, "id": "{{ rum_application.data.id }}", "type": "rum_geoip_processing"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.attributes.remove_ip" is equal to true
    And the response "data.attributes.remove_geo" is equal to false

  @skip-validation @team:ddoghq/rum-backend
  Scenario: Update a RUM application returns "Bad Request" response
    Given there is a valid "rum_application" in the system
    And new "UpdateRUMApplication" request
    And request contains "id" parameter from "rum_application.data.id"
    And body with value {"data": {"attributes": {"rum_event_processing_state": "INVALID_STATE"}, "id": "{{ rum_application.data.id }}", "type": "rum_application_update"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/rum-backend
  Scenario: Update a RUM application returns "Not Found" response
    Given new "UpdateRUMApplication" request
    And request contains "id" parameter with value "abcd1234-0000-0000-abcd-1234abcd5678"
    And body with value {"data": {"attributes": {"name": "updated_name_for_my_existing_rum_application"}, "id": "abcd1234-0000-0000-abcd-1234abcd5678", "type": "rum_application_update"}}
    When the request is sent
    Then the response status is 404 Not Found

  @skip-validation @team:ddoghq/rum-backend
  Scenario: Update a RUM application returns "OK" response
    Given there is a valid "rum_application" in the system
    And new "UpdateRUMApplication" request
    And request contains "id" parameter from "rum_application.data.id"
    And body with value {"data": {"attributes": {"name": "updated_name_for_my_existing_rum_application", "type": "browser"}, "id": "{{ rum_application.data.id }}","type": "rum_application_update"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "rum_application"
    And the response "data.attributes.application_id" is equal to "{{ rum_application.data.id }}"
    And the response "data.attributes.type" is equal to "browser"
    And the response "data.attributes.name" is equal to "updated_name_for_my_existing_rum_application"
    And the response "data.attributes.product_scales.rum_event_processing_scale.state" is equal to "ALL"
    And the response "data.attributes.product_scales.product_analytics_retention_scale.state" is equal to "NONE"
    And the response "data.attributes.product_scales.rum_event_processing_scale" has field "last_modified_at"
    And the response "data.attributes.product_scales.product_analytics_retention_scale" has field "last_modified_at"

  @skip-validation @team:ddoghq/rum-backend
  Scenario: Update a RUM application returns "Unprocessable Entity. The `data.id` of the request body does not match the `id` path parameter." response
    Given there is a valid "rum_application" in the system
    And new "UpdateRUMApplication" request
    And request contains "id" parameter from "rum_application.data.id"
    And body with value {"data": {"id": "abcd1234-0000-0000-abcd-1234abcd5678", "type": "rum_application_update"}}
    When the request is sent
    Then the response status is 422 Unprocessable Entity. The `data.id` of the request body does not match the `id` path parameter.

  @skip-validation @team:ddoghq/rum-backend
  Scenario: Update a RUM application with Product Scales returns "OK" response
    Given there is a valid "rum_application" in the system
    And new "UpdateRUMApplication" request
    And request contains "id" parameter from "rum_application.data.id"
    And body with value {"data": {"attributes": {"name": "updated_rum_with_product_scales", "rum_event_processing_state": "ALL", "product_analytics_retention_state": "MAX"}, "id": "{{ rum_application.data.id }}", "type": "rum_application_update"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "rum_application"
    And the response "data.attributes.name" is equal to "updated_rum_with_product_scales"
    And the response "data.attributes.product_scales.rum_event_processing_scale.state" is equal to "ALL"
    And the response "data.attributes.product_scales.product_analytics_retention_scale.state" is equal to "MAX"
    And the response "data.attributes.product_scales.rum_event_processing_scale" has field "last_modified_at"
    And the response "data.attributes.product_scales.product_analytics_retention_scale" has field "last_modified_at"

  @skip @team:ddoghq/rum-backend
  Scenario: Create a new RUM application returns "Conflict" response
    Given new "CreateRUMApplication" request
    And body with value {"data": {"attributes": {"apm_rum_flat_sampling_replay_enabled": true, "apm_rum_flat_sampling_replay_sample_rate": 1, "create_default_retention_filters": false, "error_tracking_exclusion_filter_enabled": false, "name": "my_new_rum_application", "product_analytics_replay_sample_rate": 100, "product_analytics_retention_state": "MAX", "rum_event_processing_state": "ALL", "tags": ["team:rum"], "type": "browser"}, "type": "rum_application_create"}}
    When the request is sent
    Then the response status is 409 Conflict
