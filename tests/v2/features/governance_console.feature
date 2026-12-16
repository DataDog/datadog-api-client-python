@endpoint(governance-console) @endpoint(governance-console-v2)
Feature: Governance Console
  The Governance Console finds issues that build up across a Datadog
  organization over time, such as API keys nobody uses, users who no longer
  need access, or custom metrics that are never queried, and tracks them
  through to a fix.  These endpoints allow you to:  - Read insights:
  measures of how your organization uses Datadog, each with the query behind
  it. - Configure controls: the rules deciding how one kind of issue is
  found and what is done about it. - Act on detections: the issues a control
  found. Assign, defer, accept as an exception, or fix. - Manage settings:
  organization-wide configuration and notification destinations.  See the
  [Governance Console
  page](https://docs.datadoghq.com/account_management/governance_console/)
  for more information.

  Background:
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "GovernanceConsole" API

  @generated @skip @team:ddoghq/aaa-governance-console
  Scenario: Get a control returns "Bad Request" response
    Given operation "GetGovernanceControl" enabled
    And new "GetGovernanceControl" request
    And request contains "detection_type" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/aaa-governance-console
  Scenario: Get a control returns "Not Found" response
    Given operation "GetGovernanceControl" enabled
    And new "GetGovernanceControl" request
    And request contains "detection_type" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/aaa-governance-console
  Scenario: Get a control returns "OK" response
    Given operation "GetGovernanceControl" enabled
    And new "GetGovernanceControl" request
    And request contains "detection_type" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/aaa-governance-console
  Scenario: Get a detection returns "Bad Request" response
    Given operation "GetGovernanceDetection" enabled
    And new "GetGovernanceDetection" request
    And request contains "detection_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/aaa-governance-console
  Scenario: Get a detection returns "Not Found" response
    Given operation "GetGovernanceDetection" enabled
    And new "GetGovernanceDetection" request
    And request contains "detection_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/aaa-governance-console
  Scenario: Get a detection returns "OK" response
    Given operation "GetGovernanceDetection" enabled
    And new "GetGovernanceDetection" request
    And request contains "detection_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/aaa-governance-console
  Scenario: Get control notification settings returns "Bad Request" response
    Given operation "GetGovernanceControlNotificationSettings" enabled
    And new "GetGovernanceControlNotificationSettings" request
    And request contains "detection_type" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/aaa-governance-console
  Scenario: Get control notification settings returns "OK" response
    Given operation "GetGovernanceControlNotificationSettings" enabled
    And new "GetGovernanceControlNotificationSettings" request
    And request contains "detection_type" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/aaa-governance-console
  Scenario: Get notification settings returns "Bad Request" response
    Given operation "GetGovernanceNotificationSettings" enabled
    And new "GetGovernanceNotificationSettings" request
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/aaa-governance-console
  Scenario: Get notification settings returns "OK" response
    Given operation "GetGovernanceNotificationSettings" enabled
    And new "GetGovernanceNotificationSettings" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/aaa-governance-console
  Scenario: Get the Governance Console configuration returns "Bad Request" response
    Given operation "GetGovernanceConfig" enabled
    And new "GetGovernanceConfig" request
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/aaa-governance-console
  Scenario: Get the Governance Console configuration returns "OK" response
    Given operation "GetGovernanceConfig" enabled
    And new "GetGovernanceConfig" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/aaa-governance-console
  Scenario: List control detections returns "Bad Request" response
    Given operation "ListGovernanceControlDetections" enabled
    And new "ListGovernanceControlDetections" request
    And request contains "detection_type" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/aaa-governance-console
  Scenario: List control detections returns "OK" response
    Given operation "ListGovernanceControlDetections" enabled
    And new "ListGovernanceControlDetections" request
    And request contains "detection_type" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/aaa-governance-console
  Scenario: List controls returns "Bad Request" response
    Given operation "ListGovernanceControls" enabled
    And new "ListGovernanceControls" request
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/aaa-governance-console
  Scenario: List controls returns "OK" response
    Given operation "ListGovernanceControls" enabled
    And new "ListGovernanceControls" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/aaa-governance-console
  Scenario: List insights returns "Bad Request" response
    Given operation "ListGovernanceInsights" enabled
    And new "ListGovernanceInsights" request
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/aaa-governance-console
  Scenario: List insights returns "OK" response
    Given operation "ListGovernanceInsights" enabled
    And new "ListGovernanceInsights" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/aaa-governance-console
  Scenario: Mitigate detections returns "Accepted" response
    Given operation "MitigateGovernanceDetections" enabled
    And new "MitigateGovernanceDetections" request
    And body with value {"data": {"attributes": {"detection_ids": ["3f9b2c1a-8d4e-4a6b-9c2f-1e7d5a0b3c4d"], "detection_type": "unused_api_keys", "mitigation_type": "revoke_api_key"}, "type": "governance_control_detection"}}
    When the request is sent
    Then the response status is 202 Accepted

  @generated @skip @team:ddoghq/aaa-governance-console
  Scenario: Mitigate detections returns "Bad Request" response
    Given operation "MitigateGovernanceDetections" enabled
    And new "MitigateGovernanceDetections" request
    And body with value {"data": {"attributes": {"detection_ids": ["3f9b2c1a-8d4e-4a6b-9c2f-1e7d5a0b3c4d"], "detection_type": "unused_api_keys", "mitigation_type": "revoke_api_key"}, "type": "governance_control_detection"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/aaa-governance-console
  Scenario: Update a control returns "Bad Request" response
    Given operation "UpdateGovernanceControl" enabled
    And new "UpdateGovernanceControl" request
    And request contains "detection_type" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"mitigation_type": "revoke_api_key"}, "type": "governance_control"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/aaa-governance-console
  Scenario: Update a control returns "Not Found" response
    Given operation "UpdateGovernanceControl" enabled
    And new "UpdateGovernanceControl" request
    And request contains "detection_type" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"mitigation_type": "revoke_api_key"}, "type": "governance_control"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/aaa-governance-console
  Scenario: Update a control returns "OK" response
    Given operation "UpdateGovernanceControl" enabled
    And new "UpdateGovernanceControl" request
    And request contains "detection_type" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"mitigation_type": "revoke_api_key"}, "type": "governance_control"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/aaa-governance-console
  Scenario: Update a detection returns "Bad Request" response
    Given operation "UpdateGovernanceDetection" enabled
    And new "UpdateGovernanceDetection" request
    And request contains "detection_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"assigned_team": "platform-security", "assigned_to": "11111111-2222-3333-4444-555555555555", "mitigate_after": "2024-03-15T00:00:00Z", "state": "exception"}, "type": "governance_control_detection"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/aaa-governance-console
  Scenario: Update a detection returns "Not Found" response
    Given operation "UpdateGovernanceDetection" enabled
    And new "UpdateGovernanceDetection" request
    And request contains "detection_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"assigned_team": "platform-security", "assigned_to": "11111111-2222-3333-4444-555555555555", "mitigate_after": "2024-03-15T00:00:00Z", "state": "exception"}, "type": "governance_control_detection"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/aaa-governance-console
  Scenario: Update a detection returns "OK" response
    Given operation "UpdateGovernanceDetection" enabled
    And new "UpdateGovernanceDetection" request
    And request contains "detection_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"assigned_team": "platform-security", "assigned_to": "11111111-2222-3333-4444-555555555555", "mitigate_after": "2024-03-15T00:00:00Z", "state": "exception"}, "type": "governance_control_detection"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/aaa-governance-console
  Scenario: Update control notification settings returns "Bad Request" response
    Given operation "UpdateGovernanceControlNotificationSettings" enabled
    And new "UpdateGovernanceControlNotificationSettings" request
    And request contains "detection_type" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"event_settings": [{"enabled": true, "event_type": "new_detection", "targets": [{"handle": "#governance-alerts", "type": "slack"}]}]}, "type": "control_notification_settings"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/aaa-governance-console
  Scenario: Update control notification settings returns "OK" response
    Given operation "UpdateGovernanceControlNotificationSettings" enabled
    And new "UpdateGovernanceControlNotificationSettings" request
    And request contains "detection_type" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"event_settings": [{"enabled": true, "event_type": "new_detection", "targets": [{"handle": "#governance-alerts", "type": "slack"}]}]}, "type": "control_notification_settings"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/aaa-governance-console
  Scenario: Update notification settings returns "Bad Request" response
    Given operation "UpdateGovernanceNotificationSettings" enabled
    And new "UpdateGovernanceNotificationSettings" request
    And body with value {"data": {"attributes": {"assignment_notifications_enabled": true}, "type": "governance_notification_settings"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/aaa-governance-console
  Scenario: Update notification settings returns "OK" response
    Given operation "UpdateGovernanceNotificationSettings" enabled
    And new "UpdateGovernanceNotificationSettings" request
    And body with value {"data": {"attributes": {"assignment_notifications_enabled": true}, "type": "governance_notification_settings"}}
    When the request is sent
    Then the response status is 200 OK

  @team:ddoghq/aaa-governance-console
  Scenario: List telemetry quotas returns "OK" response
    Given operation "ListTelemetryQuotas" enabled
    And there is a valid "telemetry_quota" in the system
    And new "ListTelemetryQuotas" request
    When the request is sent
    Then the response status is 200 OK
    And the response "data" has item with field "id" with value "{{ telemetry_quota.data.id }}"

  @team:ddoghq/aaa-governance-console
  Scenario: Create a telemetry quota returns "Bad Request" response
    Given operation "CreateTelemetryQuota" enabled
    And new "CreateTelemetryQuota" request
    And body with value {"data": {"type": "telemetry_quota", "attributes": {"origin": "spans", "name": "{{ unique }}", "limit": 1000000000000, "granularity": "monthly", "sampling_rate": 10, "enabled": false}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/aaa-governance-console
  Scenario: Create a telemetry quota returns "Conflict" response
    Given operation "CreateTelemetryQuota" enabled
    And there is a valid "telemetry_quota" in the system
    And new "CreateTelemetryQuota" request
    And body with value {"data": {"type": "telemetry_quota", "attributes": {"origin": "spans", "name": "{{ unique }}", "limit": 1000000000000, "granularity": "monthly", "enabled": false}}}
    When the request is sent
    Then the response status is 409 Conflict

  @team:ddoghq/aaa-governance-console
  Scenario: Create a telemetry quota returns "Created" response
    Given operation "CreateTelemetryQuota" enabled
    And new "CreateTelemetryQuota" request
    And body with value {"data": {"type": "telemetry_quota", "attributes": {"origin": "spans", "name": "{{ unique }}", "limit": 1000000000000, "granularity": "monthly", "enabled": false, "notification_thresholds": [{"threshold": 90, "targets": ["@test@example.com"]}]}}}
    When the request is sent
    Then the response status is 201 Created
    And the response "data.type" is equal to "telemetry_quota"
    And the response "data.attributes.name" is equal to "{{ unique }}"
    And the response "data.attributes.origin" is equal to "spans"
    And the response "data.attributes.granularity" is equal to "monthly"
    And the response "data.attributes.limit" is equal to 1000000000000
    And the response "data.attributes.enabled" is false

  @generated @skip @team:ddoghq/aaa-governance-console
  Scenario: Create a telemetry quota returns "Unprocessable Entity" response
    Given operation "CreateTelemetryQuota" enabled
    And new "CreateTelemetryQuota" request
    And body with value {"data": {"type": "telemetry_quota", "attributes": {"origin": "logs", "name": "Daily logs quota", "limit": 1000000000, "granularity": "daily", "sampling_rate": 10, "sampling_threshold": 80, "dropping_threshold": 100, "enabled": true, "notification_thresholds": [{"threshold": 90, "targets": ["@user@example.com"]}]}}}
    When the request is sent
    Then the response status is 422 Unprocessable Entity

  @generated @skip @team:ddoghq/aaa-governance-console
  Scenario: Get a telemetry quota returns "Bad Request" response
    Given operation "GetTelemetryQuota" enabled
    And new "GetTelemetryQuota" request
    And request contains "quota_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/aaa-governance-console
  Scenario: Get a telemetry quota returns "Not Found: the quota doesn't exist, or telemetry quotas are not enabled for the organization" response
    Given operation "GetTelemetryQuota" enabled
    And new "GetTelemetryQuota" request
    And request contains "quota_id" parameter with value "00000000-0000-0000-0000-000000000000"
    When the request is sent
    Then the response status is 404 Not Found: the quota doesn't exist, or telemetry quotas are not enabled for the organization

  @team:ddoghq/aaa-governance-console
  Scenario: Get a telemetry quota returns "OK" response
    Given operation "GetTelemetryQuota" enabled
    And there is a valid "telemetry_quota" in the system
    And new "GetTelemetryQuota" request
    And request contains "quota_id" parameter from "telemetry_quota.data.id"
    When the request is sent
    Then the response status is 200 OK
    And the response "data.id" has the same value as "telemetry_quota.data.id"
    And the response "data.attributes.name" has the same value as "telemetry_quota.data.attributes.name"
    And the response "data.attributes.status" is equal to "disabled"

  @team:ddoghq/aaa-governance-console
  Scenario: Update a telemetry quota returns "Bad Request" response
    Given operation "UpdateTelemetryQuota" enabled
    And there is a valid "telemetry_quota" in the system
    And new "UpdateTelemetryQuota" request
    And request contains "quota_id" parameter from "telemetry_quota.data.id"
    And body with value {"data": {"id": "{{ telemetry_quota.data.id }}", "type": "telemetry_quota", "attributes": {"sampling_rate": 10}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/aaa-governance-console
  Scenario: Update a telemetry quota returns "Conflict" response
    Given operation "UpdateTelemetryQuota" enabled
    And new "UpdateTelemetryQuota" request
    And request contains "quota_id" parameter from "REPLACE.ME"
    And body with value {"data": {"id": "3fa85f64-5717-4562-b3fc-2c963f66afa6", "type": "telemetry_quota", "attributes": {"name": "Daily logs quota (production)", "limit": 2000000000, "sampling_rate": 10, "sampling_threshold": 80, "dropping_threshold": 100, "enabled": true, "notification_thresholds": [{"threshold": 90, "targets": ["@user@example.com"]}]}}}
    When the request is sent
    Then the response status is 409 Conflict

  @team:ddoghq/aaa-governance-console
  Scenario: Update a telemetry quota returns "Not Found: the quota doesn't exist, or telemetry quotas are not enabled for the organization" response
    Given operation "UpdateTelemetryQuota" enabled
    And new "UpdateTelemetryQuota" request
    And request contains "quota_id" parameter with value "00000000-0000-0000-0000-000000000000"
    And body with value {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "telemetry_quota", "attributes": {"name": "{{ unique }}"}}}
    When the request is sent
    Then the response status is 404 Not Found: the quota doesn't exist, or telemetry quotas are not enabled for the organization

  @team:ddoghq/aaa-governance-console
  Scenario: Update a telemetry quota returns "OK" response
    Given operation "UpdateTelemetryQuota" enabled
    And there is a valid "telemetry_quota" in the system
    And new "UpdateTelemetryQuota" request
    And request contains "quota_id" parameter from "telemetry_quota.data.id"
    And body with value {"data": {"id": "{{ telemetry_quota.data.id }}", "type": "telemetry_quota", "attributes": {"name": "{{ unique }}-updated", "limit": 999999999999, "notification_thresholds": [{"threshold": 75, "targets": ["@test@example.com"]}]}}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.id" has the same value as "telemetry_quota.data.id"
    And the response "data.attributes.name" is equal to "{{ unique }}-updated"
    And the response "data.attributes.limit" is equal to 999999999999
    And the response "data.attributes.notification_thresholds" has length 1
    And the response "data.attributes.granularity" is equal to "monthly"

  @generated @skip @team:ddoghq/aaa-governance-console
  Scenario: Delete a telemetry quota returns "Bad Request" response
    Given operation "DeleteTelemetryQuota" enabled
    And new "DeleteTelemetryQuota" request
    And request contains "quota_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/aaa-governance-console
  Scenario: Delete a telemetry quota returns "No Content" response
    Given operation "DeleteTelemetryQuota" enabled
    And there is a valid "telemetry_quota" in the system
    And new "DeleteTelemetryQuota" request
    And request contains "quota_id" parameter from "telemetry_quota.data.id"
    When the request is sent
    Then the response status is 204 No Content

  @team:ddoghq/aaa-governance-console
  Scenario: Delete a telemetry quota returns "Not Found: the quota doesn't exist, or telemetry quotas are not enabled for the organization" response
    Given operation "DeleteTelemetryQuota" enabled
    And new "DeleteTelemetryQuota" request
    And request contains "quota_id" parameter with value "00000000-0000-0000-0000-000000000000"
    When the request is sent
    Then the response status is 404 Not Found: the quota doesn't exist, or telemetry quotas are not enabled for the organization

  @generated @skip @team:ddoghq/aaa-governance-console
  Scenario: List telemetry quotas returns "Not Found: telemetry quotas are not enabled for the organization" response
    Given operation "ListTelemetryQuotas" enabled
    And new "ListTelemetryQuotas" request
    When the request is sent
    Then the response status is 404 Not Found: telemetry quotas are not enabled for the organization

  @generated @skip @team:ddoghq/aaa-governance-console
  Scenario: Create a telemetry quota returns "Not Found: telemetry quotas are not enabled for the organization, or not for the requested origin" response
    Given operation "CreateTelemetryQuota" enabled
    And new "CreateTelemetryQuota" request
    And body with value {"data": {"type": "telemetry_quota", "attributes": {"origin": "logs", "name": "Daily logs quota", "limit": 1000000000, "granularity": "daily", "sampling_rate": 10, "sampling_threshold": 80, "dropping_threshold": 100, "enabled": true, "notification_thresholds": [{"threshold": 90, "targets": ["@user@example.com"]}]}}}
    When the request is sent
    Then the response status is 404 Not Found: telemetry quotas are not enabled for the organization, or not for the requested origin
