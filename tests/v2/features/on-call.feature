@endpoint(on-call) @endpoint(on-call-v2)
Feature: On-Call
  Configure your [Datadog On-
  Call](https://docs.datadoghq.com/service_management/on-call/) directly
  through the Datadog API.

  Background:
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "On-Call" API

  @team:ddoghq/on-call
  Scenario: Create On-Call Page comment returns "Bad Request" response
    Given new "CreateOnCallPageComment" request
    And request contains "page_id" parameter with value "00000000-0000-0000-0000-000000000000"
    And body with value {"data": {"attributes": {"body": "Comment from the API client integration tests."}, "type": "comment"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/on-call
  Scenario: Create On-Call Page comment returns "No Content" response
    Given new "CreateOnCallPageComment" request
    And request contains "page_id" parameter with value "f63eb677-07ce-46ab-b2e0-80ca1ffe91bf"
    And body with value {"data": {"attributes": {"body": "Comment from the API client integration tests."}, "id": "3c5f5b5e-3a3e-4f8c-9b1d-2f6a7e8d9c0b", "type": "comments"}}
    When the request is sent
    Then the response status is 204 No Content

  @team:ddoghq/on-call
  Scenario: Create On-Call Page comment returns "Not Found" response
    Given new "CreateOnCallPageComment" request
    And request contains "page_id" parameter with value "00000000-0000-0000-0000-000000000000"
    And body with value {"data": {"attributes": {"body": "Comment from the API client integration tests."}, "type": "comments"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/on-call
  Scenario: Create On-Call escalation policy returns "Bad Request" response
    Given new "CreateOnCallEscalationPolicy" request
    And body with value {"data": {"attributes": {"name": "Escalation Policy 1", "resolve_page_on_policy_end": true, "retries": 2, "steps": [{"assignment": "default", "escalate_after_seconds": 3600, "targets": [{"id": "00000000-aba1-0000-0000-000000000000", "type": "users"}, {"config": {"schedule": {"position": "previous"}}, "id": "00000000-aba2-0000-0000-000000000000", "type": "schedules"}, {"id": "00000000-aba3-0000-0000-000000000000", "type": "teams"}]}, {"assignment": "round-robin", "escalate_after_seconds": 3600, "targets": [{"id": "00000000-aba1-0000-0000-000000000000", "type": "users"}, {"id": "00000000-abb1-0000-0000-000000000000", "type": "users"}]}]}, "relationships": {"teams": {"data": [{"id": "00000000-da3a-0000-0000-000000000000", "type": "teams"}]}}, "type": "policies"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/on-call
  Scenario: Create On-Call escalation policy returns "Created" response
    Given new "CreateOnCallEscalationPolicy" request
    And there is a valid "user" in the system
    And there is a valid "schedule" in the system
    And there is a valid "dd_team" in the system
    And body with value {"data": {"attributes": {"name": "{{ unique }}", "resolve_page_on_policy_end": true, "retries": 2, "steps": [{"assignment": "default", "escalate_after_seconds": 3600, "targets": [{"id": "{{ user.data.id }}", "type": "users"}, {"id": "{{ schedule.data.id }}", "type": "schedules"}, {"config": {"schedule": {"position": "previous"}}, "id": "{{ schedule.data.id }}", "type": "schedules"}, {"id": "{{ dd_team.data.id }}", "type": "teams"}]}, {"assignment": "round-robin", "escalate_after_seconds": 3600, "targets": [{"id": "{{ dd_team.data.id }}", "type": "teams"}]}]}, "relationships": {"teams": {"data": [{"id": "{{ dd_team.data.id }}", "type": "teams"}]}}, "type": "policies"}}
    And request contains "include" parameter with value "steps.targets"
    When the request is sent
    Then the response status is 201 Created

  @generated @skip @team:ddoghq/on-call
  Scenario: Create On-Call schedule overrides returns "Bad Request" response
    Given new "CreateScheduleOverrides" request
    And request contains "schedule_id" parameter from "REPLACE.ME"
    And body with value {"data": [{"attributes": {"end": "2024-01-08T02:53:01.000000000Z", "start": "2024-01-07T02:53:01.000000000Z"}, "relationships": {"overridden_user": {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "users"}}, "user": {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "users"}}}, "type": "overrides"}]}
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/on-call
  Scenario: Create On-Call schedule overrides returns "Created" response
    Given new "CreateScheduleOverrides" request
    And there is a valid "user" in the system
    And there is a valid "schedule" in the system
    And request contains "schedule_id" parameter from "schedule.data.id"
    And body with value {"data": [{"attributes": {"end": "{{ timeISO('now + 1d') }}", "start": "{{ timeISO('now') }}"}, "relationships": {"user": {"data": {"id": "{{ user.data.id }}", "type": "users"}}}, "type": "overrides"}]}
    When the request is sent
    Then the response status is 201 Created

  @generated @skip @team:ddoghq/on-call
  Scenario: Create On-Call schedule overrides returns "Not Found" response
    Given new "CreateScheduleOverrides" request
    And request contains "schedule_id" parameter from "REPLACE.ME"
    And body with value {"data": [{"attributes": {"end": "2024-01-08T02:53:01.000000000Z", "start": "2024-01-07T02:53:01.000000000Z"}, "relationships": {"overridden_user": {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "users"}}, "user": {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "users"}}}, "type": "overrides"}]}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/on-call
  Scenario: Create On-Call schedule returns "Bad Request" response
    Given new "CreateOnCallSchedule" request
    And body with value {"data": {"attributes": {"layers": [{"effective_date": "2025-02-03T05:00:00Z", "end_date": "2025-12-31T00:00:00Z", "interval": {"days": 1}, "members": [{"user": {"id": "00000000-aba1-0000-0000-000000000000"}}], "name": "Layer 1", "restrictions": [{"end_day": "friday", "end_time": "17:00:00", "start_day": "monday", "start_time": "09:00:00"}], "rotation_start": "2025-02-01T00:00:00Z"}], "max_responders": 1, "name": "On-Call Schedule", "time_zone": "America/New_York"}, "relationships": {"teams": {"data": [{"id": "00000000-da3a-0000-0000-000000000000", "type": "teams"}]}}, "type": "schedules"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/on-call
  Scenario: Create On-Call schedule returns "Created" response
    Given new "CreateOnCallSchedule" request
    And there is a valid "user" in the system
    And there is a valid "dd_team" in the system
    And body with value {"data": {"attributes": {"layers": [{"effective_date": "{{ timeISO('now - 10d') }}", "end_date": "{{ timeISO('now + 10d') }}", "interval": {"days": 1}, "members": [{"user": {"id": "{{user.data.id}}"}}], "name": "Layer 1", "restrictions": [{"end_day": "friday", "end_time": "17:00:00", "start_day": "monday", "start_time": "09:00:00"}], "rotation_start": "{{ timeISO('now - 5d') }}"}], "name": "{{ unique }}", "time_zone": "America/New_York"}, "relationships": {"teams": {"data": [{"id": "{{dd_team.data.id}}", "type": "teams"}]}}, "type": "schedules"}}
    When the request is sent
    Then the response status is 201 Created

  @team:ddoghq/on-call
  Scenario: Create additive On-Call schedule returns "Created" response
    Given new "CreateOnCallSchedule" request
    And there is a valid "user" in the system
    And there is a valid "dd_team" in the system
    And body with value {"data": {"attributes": {"max_responders": 1, "layers": [{"effective_date": "{{ timeISO('now - 10d') }}", "end_date": "{{ timeISO('now + 10d') }}", "interval": {"days": 1}, "members": [{"user": {"id": "{{user.data.id}}"}}], "name": "Layer 1", "restrictions": [{"end_day": "friday", "end_time": "17:00:00", "start_day": "monday", "start_time": "09:00:00"}], "rotation_start": "{{ timeISO('now - 5d') }}"}], "name": "{{ unique }}", "time_zone": "America/New_York"}, "relationships": {"teams": {"data": [{"id": "{{dd_team.data.id}}", "type": "teams"}]}}, "type": "schedules"}}
    When the request is sent
    Then the response status is 201 Created
    And the response "data.attributes.max_responders" is equal to 1

  @generated @skip @team:ddoghq/on-call
  Scenario: Create an On-Call notification channel for a user returns "Bad Request" response
    Given new "CreateUserNotificationChannel" request
    And request contains "user_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"config": {"address": "foo@bar.com", "formats": ["html"], "type": "email"}}, "type": "notification_channels"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @replay-only @team:ddoghq/on-call
  Scenario: Create an On-Call notification channel for a user returns "Created" response
    Given new "CreateUserNotificationChannel" request
    And there is a valid "user" in the system
    And request contains "user_id" parameter from "user.data.id"
    And body with value {"data": {"attributes": {"config": {"address": "foo@bar.com", "formats": ["html"], "type": "email"}}, "type": "notification_channels"}}
    When the request is sent
    Then the response status is 201 Created
    And the response "data.attributes.config.type" is equal to "email"
    And the response "data.attributes.config.address" is equal to "foo@bar.com"

  @generated @skip @team:ddoghq/on-call
  Scenario: Create an On-Call notification channel for a user returns "Not Found" response
    Given new "CreateUserNotificationChannel" request
    And request contains "user_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"config": {"address": "foo@bar.com", "formats": ["html"], "type": "email"}}, "type": "notification_channels"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/on-call
  Scenario: Create an On-Call notification rule for a user returns "Bad Request" response
    Given new "CreateUserNotificationRule" request
    And request contains "user_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"category": "high_urgency", "channel_settings": {"method": "sms", "type": "phone"}, "delay_minutes": 1}, "relationships": {"channel": {"data": {"id": "1562fab3-a8c2-49e2-8f3a-28dcda2405e2", "type": "notification_channels"}}}, "type": "notification_rules"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @replay-only @team:ddoghq/on-call
  Scenario: Create an On-Call notification rule for a user returns "Created" response
    Given new "CreateUserNotificationRule" request
    And there is a valid "user" in the system
    And request contains "user_id" parameter from "user.data.id"
    And there is a valid "oncall_email_notification_channel" in the system
    And body with value {"data": {"attributes": {"category": "high_urgency", "delay_minutes": 0}, "relationships": {"channel": {"data": {"id": "{{ oncall_email_notification_channel.data.id }}", "type": "notification_channels"}}}, "type": "notification_rules"}}
    When the request is sent
    Then the response status is 201 Created

  @generated @skip @team:ddoghq/on-call
  Scenario: Create an On-Call notification rule for a user returns "Not Found" response
    Given new "CreateUserNotificationRule" request
    And request contains "user_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"category": "high_urgency", "channel_settings": {"method": "sms", "type": "phone"}, "delay_minutes": 1}, "relationships": {"channel": {"data": {"id": "1562fab3-a8c2-49e2-8f3a-28dcda2405e2", "type": "notification_channels"}}}, "type": "notification_rules"}}
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/on-call
  Scenario: Delete On-Call escalation policy returns "No Content" response
    Given new "DeleteOnCallEscalationPolicy" request
    And there is a valid "user" in the system
    And there is a valid "dd_team" in the system
    And there is a valid "schedule" in the system
    And there is a valid "escalation_policy" in the system
    And request contains "policy_id" parameter from "escalation_policy.data.id"
    When the request is sent
    Then the response status is 204 No Content

  @generated @skip @team:ddoghq/on-call
  Scenario: Delete On-Call escalation policy returns "Not Found" response
    Given new "DeleteOnCallEscalationPolicy" request
    And request contains "policy_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/on-call
  Scenario: Delete On-Call schedule override returns "Bad Request" response
    Given new "DeleteScheduleOverride" request
    And request contains "schedule_id" parameter from "REPLACE.ME"
    And request contains "override_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/on-call
  Scenario: Delete On-Call schedule override returns "No Content" response
    Given new "DeleteScheduleOverride" request
    And there is a valid "user" in the system
    And there is a valid "schedule" in the system
    And there is a valid "override" in the system
    And request contains "schedule_id" parameter from "schedule.data.id"
    And request contains "override_id" parameter from "override.data[0].id"
    When the request is sent
    Then the response status is 204 No Content

  @generated @skip @team:ddoghq/on-call
  Scenario: Delete On-Call schedule override returns "Not Found" response
    Given new "DeleteScheduleOverride" request
    And request contains "schedule_id" parameter from "REPLACE.ME"
    And request contains "override_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/on-call
  Scenario: Delete On-Call schedule returns "No Content" response
    Given new "DeleteOnCallSchedule" request
    And there is a valid "user" in the system
    And there is a valid "schedule" in the system
    And request contains "schedule_id" parameter from "schedule.data.id"
    When the request is sent
    Then the response status is 204 No Content

  @generated @skip @team:ddoghq/on-call
  Scenario: Delete On-Call schedule returns "Not Found" response
    Given new "DeleteOnCallSchedule" request
    And request contains "schedule_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/on-call
  Scenario: Delete an On-Call notification channel for a user returns "Bad Request" response
    Given new "DeleteUserNotificationChannel" request
    And request contains "user_id" parameter from "REPLACE.ME"
    And request contains "channel_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @replay-only @team:ddoghq/on-call
  Scenario: Delete an On-Call notification channel for a user returns "No Content" response
    Given new "DeleteUserNotificationChannel" request
    And there is a valid "user" in the system
    And there is a valid "oncall_email_notification_channel" in the system
    And request contains "user_id" parameter from "user.data.id"
    And request contains "channel_id" parameter from "oncall_email_notification_channel.data.id"
    When the request is sent
    Then the response status is 204 No Content

  @generated @skip @team:ddoghq/on-call
  Scenario: Delete an On-Call notification channel for a user returns "Not Found" response
    Given new "DeleteUserNotificationChannel" request
    And request contains "user_id" parameter from "REPLACE.ME"
    And request contains "channel_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/on-call
  Scenario: Delete an On-Call notification rule for a user returns "Bad Request" response
    Given new "DeleteUserNotificationRule" request
    And request contains "user_id" parameter from "REPLACE.ME"
    And request contains "rule_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @replay-only @team:ddoghq/on-call
  Scenario: Delete an On-Call notification rule for a user returns "No Content" response
    Given new "DeleteUserNotificationRule" request
    And there is a valid "user" in the system
    And there is a valid "oncall_email_notification_channel" in the system
    And there is a valid "oncall_email_notification_rule" in the system
    And request contains "user_id" parameter from "user.data.id"
    And request contains "rule_id" parameter from "oncall_email_notification_rule.data.id"
    When the request is sent
    Then the response status is 204 No Content

  @generated @skip @team:ddoghq/on-call
  Scenario: Delete an On-Call notification rule for a user returns "Not Found" response
    Given new "DeleteUserNotificationRule" request
    And request contains "user_id" parameter from "REPLACE.ME"
    And request contains "rule_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/on-call
  Scenario: Get On-Call Page returns "Not Found" response
    Given new "GetOnCallPage" request
    And request contains "page_id" parameter with value "00000000-0000-0000-0000-000000000000"
    When the request is sent
    Then the response status is 404 Not Found

  @replay-only @team:ddoghq/on-call
  Scenario: Get On-Call Page returns "OK" response
    Given new "GetOnCallPage" request
    And request contains "page_id" parameter with value "f63eb677-07ce-46ab-b2e0-80ca1ffe91bf"
    When the request is sent
    Then the response status is 200 OK
    And the response "data.id" is equal to "f63eb677-07ce-46ab-b2e0-80ca1ffe91bf"
    And the response "data.type" is equal to "pages"

  @generated @skip @team:ddoghq/on-call
  Scenario: Get On-Call escalation policy returns "Bad Request" response
    Given new "GetOnCallEscalationPolicy" request
    And request contains "policy_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/on-call
  Scenario: Get On-Call escalation policy returns "Not Found" response
    Given new "GetOnCallEscalationPolicy" request
    And request contains "policy_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/on-call
  Scenario: Get On-Call escalation policy returns "OK" response
    Given new "GetOnCallEscalationPolicy" request
    And there is a valid "user" in the system
    And there is a valid "dd_team" in the system
    And there is a valid "schedule" in the system
    And there is a valid "escalation_policy" in the system
    And request contains "policy_id" parameter from "escalation_policy.data.id"
    And request contains "include" parameter with value "steps.targets"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/on-call
  Scenario: Get On-Call schedule returns "Not Found" response
    Given new "GetOnCallSchedule" request
    And request contains "schedule_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/on-call
  Scenario: Get On-Call schedule returns "OK" response
    Given new "GetOnCallSchedule" request
    And there is a valid "user" in the system
    And there is a valid "schedule" in the system
    And request contains "schedule_id" parameter from "schedule.data.id"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/on-call
  Scenario: Get On-Call team returns "Bad Request" response
    Given new "GetOnCallTeam" request
    And request contains "team_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/on-call
  Scenario: Get On-Call team returns "Not Found" response
    Given new "GetOnCallTeam" request
    And there is a valid "dd_team" in the system
    And request contains "team_id" parameter from "dd_team.data.id"
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/on-call
  Scenario: Get On-Call team returns "OK" response
    Given new "GetOnCallTeam" request
    And there is a valid "user" in the system
    And there is a valid "dd_team" in the system
    And there is a valid "schedule" in the system
    And there is a valid "escalation_policy" in the system
    And there are valid "routing_rules" in the system
    And request contains "team_id" parameter from "routing_rules.data.id"
    When the request is sent
    Then the response status is 200 OK
    And the response "data.id" is equal to "{{ dd_team.data.id }}"
    And the response "data.type" is equal to "teams"
    And the response "data.attributes.handle" is equal to "{{ dd_team.data.attributes.handle }}"
    And the response "data.attributes.name" is equal to "{{ dd_team.data.attributes.name }}"

  @generated @skip @team:ddoghq/on-call
  Scenario: Get On-Call team routing rules returns "OK" response
    Given new "GetOnCallTeamRoutingRules" request
    And request contains "team_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/on-call
  Scenario: Get an On-Call notification channel for a user returns "Bad Request" response
    Given new "GetUserNotificationChannel" request
    And request contains "user_id" parameter from "REPLACE.ME"
    And request contains "channel_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/on-call
  Scenario: Get an On-Call notification channel for a user returns "Not Found" response
    Given new "GetUserNotificationChannel" request
    And request contains "user_id" parameter from "REPLACE.ME"
    And request contains "channel_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @replay-only @team:ddoghq/on-call
  Scenario: Get an On-Call notification channel for a user returns "OK" response
    Given new "GetUserNotificationChannel" request
    And there is a valid "user" in the system
    And there is a valid "oncall_email_notification_channel" in the system
    And request contains "user_id" parameter from "user.data.id"
    And request contains "channel_id" parameter from "oncall_email_notification_channel.data.id"
    When the request is sent
    Then the response status is 200 OK
    And the response "data.attributes.config.type" is equal to "email"
    And the response "data.attributes.config.address" is equal to "{{ user.data.attributes.email }}"

  @generated @skip @team:ddoghq/on-call
  Scenario: Get an On-Call notification rule for a user returns "Bad Request" response
    Given new "GetUserNotificationRule" request
    And request contains "user_id" parameter from "REPLACE.ME"
    And request contains "rule_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/on-call
  Scenario: Get an On-Call notification rule for a user returns "Not Found" response
    Given new "GetUserNotificationRule" request
    And request contains "user_id" parameter from "REPLACE.ME"
    And request contains "rule_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @replay-only @team:ddoghq/on-call
  Scenario: Get an On-Call notification rule for a user returns "OK" response
    Given new "GetUserNotificationRule" request
    And there is a valid "user" in the system
    And there is a valid "oncall_email_notification_channel" in the system
    And there is a valid "oncall_email_notification_rule" in the system
    And request contains "user_id" parameter from "user.data.id"
    And request contains "rule_id" parameter from "oncall_email_notification_rule.data.id"
    And request contains "include" parameter with value "channel"
    When the request is sent
    Then the response status is 200 OK
    And the response "data.attributes.category" is equal to "high_urgency"
    And the response "included" has length 1

  @generated @skip @team:ddoghq/on-call
  Scenario: Get on-call responders for a schedule returns "Bad Request" response
    Given new "GetScheduleOnCallResponders" request
    And request contains "schedule_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/on-call
  Scenario: Get on-call responders for a schedule returns "Not Found" response
    Given new "GetScheduleOnCallResponders" request
    And request contains "schedule_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/on-call
  Scenario: Get on-call responders for a schedule returns "OK" response
    Given new "GetScheduleOnCallResponders" request
    And there is a valid "user" in the system
    And there is a valid "schedule" in the system
    And request contains "schedule_id" parameter from "schedule.data.id"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/on-call
  Scenario: Get scheduled on-call user returns "Bad Request" response
    Given new "GetScheduleOnCallUser" request
    And request contains "schedule_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/on-call
  Scenario: Get scheduled on-call user returns "Not Found" response
    Given new "GetScheduleOnCallUser" request
    And request contains "schedule_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/on-call
  Scenario: Get scheduled on-call user returns "OK" response
    Given new "GetScheduleOnCallUser" request
    And there is a valid "user" in the system
    And there is a valid "schedule" in the system
    And request contains "schedule_id" parameter from "schedule.data.id"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/on-call
  Scenario: Get team on-call users returns "Bad Request" response
    Given new "GetTeamOnCallUsers" request
    And request contains "team_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/on-call
  Scenario: Get team on-call users returns "Not Found" response
    Given new "GetTeamOnCallUsers" request
    And request contains "team_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/on-call
  Scenario: Get team on-call users returns "OK" response
    Given new "GetTeamOnCallUsers" request
    And there is a valid "user" in the system
    And there is a valid "dd_team" in the system
    And there is a valid "schedule" in the system
    And there is a valid "escalation_policy" in the system
    And there are valid "routing_rules" in the system
    And request contains "team_id" parameter from "routing_rules.data.id"
    And request contains "include" parameter with value "responders,escalations.responders"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/on-call
  Scenario: List On-Call Pages returns "Bad Request" response
    Given new "ListOnCallPages" request
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/on-call
  Scenario: List On-Call Pages returns "Not Found" response
    Given new "ListOnCallPages" request
    When the request is sent
    Then the response status is 404 Not Found

  @replay-only @team:ddoghq/on-call
  Scenario: List On-Call Pages returns "OK" response
    Given new "ListOnCallPages" request
    And request contains "filter[query]" parameter with value "key:1"
    When the request is sent
    Then the response status is 200 OK
    And the response "data" has length 1
    And the response "data[0].id" is equal to "f63eb677-07ce-46ab-b2e0-80ca1ffe91bf"

  @generated @skip @team:ddoghq/on-call @with-pagination
  Scenario: List On-Call Pages returns "OK" response with pagination
    Given new "ListOnCallPages" request
    When the request with pagination is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/on-call
  Scenario: List On-Call escalation policies returns "Bad Request" response
    Given new "ListOnCallEscalationPolicies" request
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/on-call
  Scenario: List On-Call escalation policies returns "OK" response
    Given new "ListOnCallEscalationPolicies" request
    And there is a valid "user" in the system
    And there is a valid "dd_team" in the system
    And there is a valid "schedule" in the system
    And there is a valid "escalation_policy" in the system
    And request contains "filter[schedule_id]" parameter from "schedule.data.id"
    And request contains "include" parameter with value "steps.targets"
    When the request is sent
    Then the response status is 200 OK
    And the response "data" has length 1
    And the response "data[0].id" is equal to "{{ escalation_policy.data.id }}"

  @generated @skip @team:ddoghq/on-call @with-pagination
  Scenario: List On-Call escalation policies returns "OK" response with pagination
    Given new "ListOnCallEscalationPolicies" request
    When the request with pagination is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/on-call
  Scenario: List On-Call notification channels for a user returns "Bad Request" response
    Given new "ListUserNotificationChannels" request
    And request contains "user_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/on-call
  Scenario: List On-Call notification channels for a user returns "Not Found" response
    Given new "ListUserNotificationChannels" request
    And request contains "user_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @replay-only @team:ddoghq/on-call
  Scenario: List On-Call notification channels for a user returns "OK" response
    Given new "ListUserNotificationChannels" request
    And there is a valid "user" in the system
    And there is a valid "oncall_email_notification_channel" in the system
    And request contains "user_id" parameter from "user.data.id"
    When the request is sent
    Then the response status is 200 OK
    And the response "data" has length 1
    And the response "data[0].attributes.config.type" is equal to "email"
    And the response "data[0].attributes.config.address" is equal to "{{ user.data.attributes.email }}"

  @generated @skip @team:ddoghq/on-call
  Scenario: List On-Call notification rules for a user returns "Bad Request" response
    Given new "ListUserNotificationRules" request
    And request contains "user_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/on-call
  Scenario: List On-Call notification rules for a user returns "Not Found" response
    Given new "ListUserNotificationRules" request
    And request contains "user_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @replay-only @team:ddoghq/on-call
  Scenario: List On-Call notification rules for a user returns "OK" response
    Given new "ListUserNotificationRules" request
    And there is a valid "user" in the system
    And there is a valid "oncall_email_notification_channel" in the system
    And there is a valid "oncall_email_notification_rule" in the system
    And request contains "user_id" parameter from "user.data.id"
    And request contains "include" parameter with value "channel"
    When the request is sent
    Then the response status is 200 OK
    And the response "data" has length 1
    And the response "included" has length 1

  @generated @skip @team:ddoghq/on-call
  Scenario: List On-Call schedule overrides returns "Bad Request" response
    Given new "ListScheduleOverrides" request
    And request contains "schedule_id" parameter from "REPLACE.ME"
    And request contains "filter[start]" parameter from "REPLACE.ME"
    And request contains "filter[end]" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/on-call
  Scenario: List On-Call schedule overrides returns "Not Found" response
    Given new "ListScheduleOverrides" request
    And request contains "schedule_id" parameter from "REPLACE.ME"
    And request contains "filter[start]" parameter from "REPLACE.ME"
    And request contains "filter[end]" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/on-call
  Scenario: List On-Call schedule overrides returns "OK" response
    Given new "ListScheduleOverrides" request
    And there is a valid "user" in the system
    And there is a valid "schedule" in the system
    And there is a valid "override" in the system
    And request contains "schedule_id" parameter from "schedule.data.id"
    And request contains "filter[start]" parameter with value "{{ timeISO('now - 1d') }}"
    And request contains "filter[end]" parameter with value "{{ timeISO('now + 2d') }}"
    When the request is sent
    Then the response status is 200 OK
    And the response "data" has length 1

  @generated @skip @team:ddoghq/on-call @with-pagination
  Scenario: List On-Call schedule overrides returns "OK" response with pagination
    Given new "ListScheduleOverrides" request
    And request contains "schedule_id" parameter from "REPLACE.ME"
    And request contains "filter[start]" parameter from "REPLACE.ME"
    And request contains "filter[end]" parameter from "REPLACE.ME"
    When the request with pagination is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/on-call
  Scenario: List On-Call schedules returns "Bad Request" response
    Given new "ListOnCallSchedules" request
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/on-call
  Scenario: List On-Call schedules returns "OK" response
    Given new "ListOnCallSchedules" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/on-call @with-pagination
  Scenario: List On-Call schedules returns "OK" response with pagination
    Given new "ListOnCallSchedules" request
    When the request with pagination is sent
    Then the response status is 200 OK

  @team:ddoghq/on-call
  Scenario: List On-Call teams returns "OK" response
    Given new "ListOnCallTeams" request
    And there is a valid "user" in the system
    And there is a valid "dd_team" in the system
    And there is a valid "schedule" in the system
    And there is a valid "escalation_policy" in the system
    And there are valid "routing_rules" in the system
    When the request is sent
    Then the response status is 200 OK
    And the response "data" has item with field "id" with value "{{ dd_team.data.id }}"

  @skip-python @team:ddoghq/on-call
  Scenario: Set On-Call team routing rules returns "OK" response
    Given new "SetOnCallTeamRoutingRules" request
    And there is a valid "user" in the system
    And there is a valid "dd_team" in the system
    And there is a valid "schedule" in the system
    And there is a valid "escalation_policy" in the system
    And request contains "team_id" parameter from "dd_team.data.id"
    And body with value {"data": {"attributes": {"rules": [{"actions": [{"type": "escalation_policy", "policy_id": "{{ escalation_policy.data.id }}", "urgency": "low"}], "query": "tags.service:time_restrictions", "time_restriction": {"time_zone": "Europe/Paris", "restrictions": [{"end_day": "monday", "end_time": "17:00:00", "start_day": "monday", "start_time": "09:00:00"}, {"end_day": "tuesday", "end_time": "17:00:00", "start_day": "tuesday", "start_time": "09:00:00"}]}}, {"actions": [{"type": "escalation_policy", "policy_id": "{{ escalation_policy.data.id }}", "urgency": "low", "ack_timeout_minutes": 30, "support_hours": {"time_zone": "Europe/Paris", "restrictions": [{"end_day": "wednesday", "end_time": "17:00:00", "start_day": "wednesday", "start_time": "09:00:00"}, {"end_day": "thursday", "end_time": "17:00:00", "start_day": "thursday", "start_time": "09:00:00"}]}}], "query": "tags.service:support_hours_and_acknowledgment_timeout"}, {"policy_id": "{{ escalation_policy.data.id }}", "query": "tags.service:legacy_policy_definition", "urgency": "low"}, {"actions": [{"type": "escalation_policy", "policy_id": "{{ escalation_policy.data.id }}", "urgency": "low"}], "query": ""}]}, "id": "{{ dd_team.data.id }}", "type": "team_routing_rules"}}
    And request contains "include" parameter with value "rules"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/on-call
  Scenario: Update On-Call escalation policy returns "Bad Request" response
    Given new "UpdateOnCallEscalationPolicy" request
    And request contains "policy_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"name": "Escalation Policy 1", "resolve_page_on_policy_end": false, "retries": 2, "steps": [{"assignment": "default", "escalate_after_seconds": 3600, "id": "00000000-aba1-0000-0000-000000000000", "targets": [{"id": "00000000-aba1-0000-0000-000000000000", "type": "users"}, {"id": "00000000-aba2-0000-0000-000000000000", "type": "schedules"}]}]}, "id": "a3000000-0000-0000-0000-000000000000", "relationships": {"teams": {"data": [{"id": "00000000-da3a-0000-0000-000000000000", "type": "teams"}]}}, "type": "policies"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/on-call
  Scenario: Update On-Call escalation policy returns "Not Found" response
    Given new "UpdateOnCallEscalationPolicy" request
    And request contains "policy_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"name": "Escalation Policy 1", "resolve_page_on_policy_end": false, "retries": 2, "steps": [{"assignment": "default", "escalate_after_seconds": 3600, "id": "00000000-aba1-0000-0000-000000000000", "targets": [{"id": "00000000-aba1-0000-0000-000000000000", "type": "users"}, {"id": "00000000-aba2-0000-0000-000000000000", "type": "schedules"}]}]}, "id": "a3000000-0000-0000-0000-000000000000", "relationships": {"teams": {"data": [{"id": "00000000-da3a-0000-0000-000000000000", "type": "teams"}]}}, "type": "policies"}}
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/on-call
  Scenario: Update On-Call escalation policy returns "OK" response
    Given new "UpdateOnCallEscalationPolicy" request
    And there is a valid "user" in the system
    And there is a valid "dd_team" in the system
    And there is a valid "schedule" in the system
    And there is a valid "escalation_policy" in the system
    And request contains "policy_id" parameter from "escalation_policy.data.id"
    And body with value {"data": {"attributes": {"name": "{{ unique }}-updated", "resolve_page_on_policy_end": false, "retries": 0, "steps": [{"assignment": "default", "escalate_after_seconds": 3600, "id": "{{ escalation_policy.data.relationships.steps.data[0].id }}", "targets": [{"id": "{{ user.data.id }}", "type": "users"}]}]}, "id": "{{ escalation_policy.data.id }}", "relationships": {"teams": {"data": [{"id": "{{ dd_team.data.id }}", "type": "teams"}]}}, "type": "policies"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/on-call
  Scenario: Update On-Call schedule returns "Bad Request" response
    Given new "UpdateOnCallSchedule" request
    And request contains "schedule_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"layers": [{"effective_date": "2025-02-03T05:00:00Z", "end_date": "2025-12-31T00:00:00Z", "interval": {"seconds": 3600}, "members": [{"user": {"id": "00000000-aba1-0000-0000-000000000000"}}], "name": "Layer 1", "restrictions": [{"end_day": "friday", "end_time": "17:00:00", "start_day": "monday", "start_time": "09:00:00"}], "rotation_start": "2025-02-01T00:00:00Z"}], "max_responders": 1, "name": "On-Call Schedule Updated", "time_zone": "America/New_York"}, "id": "3653d3c6-0c75-11ea-ad28-fb5701eabc7d", "relationships": {"teams": {"data": [{"id": "00000000-da3a-0000-0000-000000000000", "type": "teams"}]}}, "type": "schedules"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/on-call
  Scenario: Update On-Call schedule returns "Not Found" response
    Given new "UpdateOnCallSchedule" request
    And request contains "schedule_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"layers": [{"effective_date": "2025-02-03T05:00:00Z", "end_date": "2025-12-31T00:00:00Z", "interval": {"seconds": 3600}, "members": [{"user": {"id": "00000000-aba1-0000-0000-000000000000"}}], "name": "Layer 1", "restrictions": [{"end_day": "friday", "end_time": "17:00:00", "start_day": "monday", "start_time": "09:00:00"}], "rotation_start": "2025-02-01T00:00:00Z"}], "max_responders": 1, "name": "On-Call Schedule Updated", "time_zone": "America/New_York"}, "id": "3653d3c6-0c75-11ea-ad28-fb5701eabc7d", "relationships": {"teams": {"data": [{"id": "00000000-da3a-0000-0000-000000000000", "type": "teams"}]}}, "type": "schedules"}}
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/on-call
  Scenario: Update On-Call schedule returns "OK" response
    Given new "UpdateOnCallSchedule" request
    And there is a valid "user" in the system
    And there is a valid "schedule" in the system
    And there is a valid "dd_team" in the system
    And request contains "schedule_id" parameter from "schedule.data.id"
    And body with value {"data": { "id": "{{ schedule.data.id }}", "attributes": {"layers": [{"id": "{{ schedule.data.relationships.layers.data[0].id }}" , "effective_date": "{{ timeISO('now - 10d') }}", "end_date": "{{ timeISO('now + 10d') }}", "interval": {"seconds": 3600}, "members": [{"user": {"id": "{{user.data.id}}"}}], "name": "Layer 1", "restrictions": [{"end_day": "friday", "end_time": "17:00:00", "start_day": "monday", "start_time": "09:00:00"}], "rotation_start": "{{ timeISO('now - 5d') }}"}], "name": "{{ unique }}", "time_zone": "America/New_York"}, "relationships": {"teams": {"data": [{"id": "{{dd_team.data.id}}", "type": "teams"}]}}, "type": "schedules"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/on-call
  Scenario: Update an On-Call notification rule for a user returns "Bad Request" response
    Given new "UpdateUserNotificationRule" request
    And request contains "user_id" parameter from "REPLACE.ME"
    And request contains "rule_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"category": "high_urgency", "channel_settings": {"method": "sms", "type": "phone"}, "delay_minutes": 1}, "id": "2462ace1-49e2-aab1-xc4f-29cc4ae1105n7", "relationships": {"channel": {"data": {"id": "1562fab3-a8c2-49e2-8f3a-28dcda2405e2", "type": "notification_channels"}}}, "type": "notification_rules"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/on-call
  Scenario: Update an On-Call notification rule for a user returns "Not Found" response
    Given new "UpdateUserNotificationRule" request
    And request contains "user_id" parameter from "REPLACE.ME"
    And request contains "rule_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"category": "high_urgency", "channel_settings": {"method": "sms", "type": "phone"}, "delay_minutes": 1}, "id": "2462ace1-49e2-aab1-xc4f-29cc4ae1105n7", "relationships": {"channel": {"data": {"id": "1562fab3-a8c2-49e2-8f3a-28dcda2405e2", "type": "notification_channels"}}}, "type": "notification_rules"}}
    When the request is sent
    Then the response status is 404 Not Found

  @replay-only @team:ddoghq/on-call
  Scenario: Update an On-Call notification rule for a user returns "OK" response
    Given new "UpdateUserNotificationRule" request
    And there is a valid "user" in the system
    And there is a valid "oncall_email_notification_channel" in the system
    And there is a valid "oncall_email_notification_rule" in the system
    And request contains "user_id" parameter from "user.data.id"
    And request contains "rule_id" parameter from "oncall_email_notification_rule.data.id"
    And body with value {"data": {"attributes": {"category": "high_urgency", "delay_minutes": 1}, "id": "{{ oncall_email_notification_rule.data.id }}", "relationships": {"channel": {"data": {"id": "{{ oncall_email_notification_channel.data.id }}", "type": "notification_channels"}}}, "type": "notification_rules"}}
    And request contains "include" parameter with value "channel"
    When the request is sent
    Then the response status is 200 OK
    And the response "included" has length 1
    And the response "data.attributes.delay_minutes" is equal to 1

  @generated @skip @team:ddoghq/on-call
  Scenario: Create an On-Call configuration policy returns "Bad Request" response
    Given operation "CreateOnCallConfigurationPolicy" enabled
    And new "CreateOnCallConfigurationPolicy" request
    And body with value {"data": {"attributes": {"enabled": true, "enforced": true, "policy_type": "notification_profile", "scope": {"channel": "push", "max_delay_minutes": 5, "urgency": "high"}}, "relationships": {"teams": {"data": [{"id": "00000000-da3a-0000-0000-000000000000", "type": "teams"}]}}, "type": "configuration_policies"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/on-call
  Scenario: Create an On-Call configuration policy returns "Created" response
    Given operation "CreateOnCallConfigurationPolicy" enabled
    And new "CreateOnCallConfigurationPolicy" request
    And body with value {"data": {"attributes": {"enabled": true, "enforced": true, "policy_type": "notification_profile", "scope": {"channel": "push", "max_delay_minutes": 5, "urgency": "high"}}, "relationships": {"teams": {"data": [{"id": "00000000-da3a-0000-0000-000000000000", "type": "teams"}]}}, "type": "configuration_policies"}}
    When the request is sent
    Then the response status is 201 Created

  @generated @skip @team:ddoghq/on-call
  Scenario: Delete an On-Call configuration policy returns "Bad Request" response
    Given operation "DeleteOnCallConfigurationPolicy" enabled
    And new "DeleteOnCallConfigurationPolicy" request
    And request contains "policy_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/on-call
  Scenario: Delete an On-Call configuration policy returns "No Content" response
    Given operation "DeleteOnCallConfigurationPolicy" enabled
    And new "DeleteOnCallConfigurationPolicy" request
    And request contains "policy_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 204 No Content

  @generated @skip @team:ddoghq/on-call
  Scenario: Delete an On-Call configuration policy returns "Not Found" response
    Given operation "DeleteOnCallConfigurationPolicy" enabled
    And new "DeleteOnCallConfigurationPolicy" request
    And request contains "policy_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/on-call
  Scenario: Get an On-Call configuration policy returns "Bad Request" response
    Given operation "GetOnCallConfigurationPolicy" enabled
    And new "GetOnCallConfigurationPolicy" request
    And request contains "policy_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/on-call
  Scenario: Get an On-Call configuration policy returns "Not Found" response
    Given operation "GetOnCallConfigurationPolicy" enabled
    And new "GetOnCallConfigurationPolicy" request
    And request contains "policy_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/on-call
  Scenario: Get an On-Call configuration policy returns "OK" response
    Given operation "GetOnCallConfigurationPolicy" enabled
    And new "GetOnCallConfigurationPolicy" request
    And request contains "policy_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/on-call
  Scenario: List On-Call configuration policies for a user returns "Bad Request" response
    Given operation "ListOnCallUserConfigurationPolicies" enabled
    And new "ListOnCallUserConfigurationPolicies" request
    And request contains "user_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/on-call
  Scenario: List On-Call configuration policies for a user returns "OK" response
    Given operation "ListOnCallUserConfigurationPolicies" enabled
    And new "ListOnCallUserConfigurationPolicies" request
    And request contains "user_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/on-call
  Scenario: List On-Call configuration policies returns "Bad Request" response
    Given operation "ListOnCallConfigurationPolicies" enabled
    And new "ListOnCallConfigurationPolicies" request
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/on-call
  Scenario: List On-Call configuration policies returns "OK" response
    Given operation "ListOnCallConfigurationPolicies" enabled
    And new "ListOnCallConfigurationPolicies" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/on-call
  Scenario: List configuration policies a user violates returns "Bad Request" response
    Given operation "ListOnCallUserConfigurationPolicyViolations" enabled
    And new "ListOnCallUserConfigurationPolicyViolations" request
    And request contains "user_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/on-call
  Scenario: List configuration policies a user violates returns "OK" response
    Given operation "ListOnCallUserConfigurationPolicyViolations" enabled
    And new "ListOnCallUserConfigurationPolicyViolations" request
    And request contains "user_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/on-call
  Scenario: List violations of an On-Call configuration policy returns "Bad Request" response
    Given operation "ListOnCallConfigurationPolicyViolations" enabled
    And new "ListOnCallConfigurationPolicyViolations" request
    And request contains "policy_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/on-call
  Scenario: List violations of an On-Call configuration policy returns "Not Found" response
    Given operation "ListOnCallConfigurationPolicyViolations" enabled
    And new "ListOnCallConfigurationPolicyViolations" request
    And request contains "policy_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/on-call
  Scenario: List violations of an On-Call configuration policy returns "OK" response
    Given operation "ListOnCallConfigurationPolicyViolations" enabled
    And new "ListOnCallConfigurationPolicyViolations" request
    And request contains "policy_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/on-call
  Scenario: Update an On-Call configuration policy returns "Bad Request" response
    Given operation "UpdateOnCallConfigurationPolicy" enabled
    And new "UpdateOnCallConfigurationPolicy" request
    And request contains "policy_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"enabled": true, "enforced": true, "policy_type": "notification_profile", "scope": {"channel": "push", "max_delay_minutes": 5, "urgency": "high"}}, "id": "3f2c9c3e-5f5b-4c8f-9a5e-2f0e7b0d1a11", "relationships": {"teams": {"data": [{"id": "00000000-da3a-0000-0000-000000000000", "type": "teams"}]}}, "type": "configuration_policies"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/on-call
  Scenario: Update an On-Call configuration policy returns "Not Found" response
    Given operation "UpdateOnCallConfigurationPolicy" enabled
    And new "UpdateOnCallConfigurationPolicy" request
    And request contains "policy_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"enabled": true, "enforced": true, "policy_type": "notification_profile", "scope": {"channel": "push", "max_delay_minutes": 5, "urgency": "high"}}, "id": "3f2c9c3e-5f5b-4c8f-9a5e-2f0e7b0d1a11", "relationships": {"teams": {"data": [{"id": "00000000-da3a-0000-0000-000000000000", "type": "teams"}]}}, "type": "configuration_policies"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/on-call
  Scenario: Update an On-Call configuration policy returns "OK" response
    Given operation "UpdateOnCallConfigurationPolicy" enabled
    And new "UpdateOnCallConfigurationPolicy" request
    And request contains "policy_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"enabled": true, "enforced": true, "policy_type": "notification_profile", "scope": {"channel": "push", "max_delay_minutes": 5, "urgency": "high"}}, "id": "3f2c9c3e-5f5b-4c8f-9a5e-2f0e7b0d1a11", "relationships": {"teams": {"data": [{"id": "00000000-da3a-0000-0000-000000000000", "type": "teams"}]}}, "type": "configuration_policies"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/on-call
  Scenario: Validate a notification rule change returns "Bad Request" response
    Given operation "ValidateOnCallConfigurationPolicies" enabled
    And new "ValidateOnCallConfigurationPolicies" request
    And body with value {"data": {"attributes": {"notification_rule": {"category": "high_urgency", "channel_type": "email", "delay_minutes": 15}, "notification_rule_id": "1562fab3-a8c2-49e2-8f3a-28dcda2405e2", "policy_type": "notification_profile"}, "type": "configuration_policy_validations"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/on-call
  Scenario: Validate a notification rule change returns "Not Found" response
    Given operation "ValidateOnCallConfigurationPolicies" enabled
    And new "ValidateOnCallConfigurationPolicies" request
    And body with value {"data": {"attributes": {"notification_rule": {"category": "high_urgency", "channel_type": "email", "delay_minutes": 15}, "notification_rule_id": "1562fab3-a8c2-49e2-8f3a-28dcda2405e2", "policy_type": "notification_profile"}, "type": "configuration_policy_validations"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/on-call
  Scenario: Validate a notification rule change returns "OK" response
    Given operation "ValidateOnCallConfigurationPolicies" enabled
    And new "ValidateOnCallConfigurationPolicies" request
    And body with value {"data": {"attributes": {"notification_rule": {"category": "high_urgency", "channel_type": "email", "delay_minutes": 15}, "notification_rule_id": "1562fab3-a8c2-49e2-8f3a-28dcda2405e2", "policy_type": "notification_profile"}, "type": "configuration_policy_validations"}}
    When the request is sent
    Then the response status is 200 OK
