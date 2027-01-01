@endpoint(bits-security-analyst) @endpoint(bits-security-analyst-v2)
Feature: Bits Security Analyst
  Use the Bits Security Analyst endpoints to start investigations of your
  Cloud SIEM signals, find their investigations, read an investigation's
  verdict and findings, and count investigations. Manage the organization
  context Bits Security Analyst reads in every investigation.

  Background:
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "BitsSecurityAnalyst" API

  @skip @team:ddoghq/k9-bits-ai
  Scenario: Add an allowed outreach domain returns "Bad Request" response
    Given operation "AddSecurityAgentOutreachPolicyDomain" enabled
    And new "AddSecurityAgentOutreachPolicyDomain" request
    And body with value {"data": {"attributes": {"domain": "not a domain"}, "type": "outreach_policy_domain_add"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/k9-bits-ai
  Scenario: Add an allowed outreach domain returns "Conflict" response
    Given operation "AddSecurityAgentOutreachPolicyDomain" enabled
    And new "AddSecurityAgentOutreachPolicyDomain" request
    And body with value {"data": {"attributes": {"domain": "acme.com"}, "type": "outreach_policy_domain_add"}}
    When the request is sent
    Then the response status is 409 Conflict

  @generated @skip @team:ddoghq/k9-bits-ai
  Scenario: Add an allowed outreach domain returns "Not Found" response
    Given operation "AddSecurityAgentOutreachPolicyDomain" enabled
    And new "AddSecurityAgentOutreachPolicyDomain" request
    And body with value {"data": {"attributes": {"domain": "acme.com"}, "type": "outreach_policy_domain_add"}}
    When the request is sent
    Then the response status is 404 Not Found

  @skip @team:ddoghq/k9-bits-ai
  Scenario: Add an allowed outreach domain returns "OK" response
    Given operation "AddSecurityAgentOutreachPolicyDomain" enabled
    And new "AddSecurityAgentOutreachPolicyDomain" request
    And body with value {"data": {"attributes": {"domain": "acme.com"}, "type": "outreach_policy_domain_add"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "outreach_policy"

  @skip @team:ddoghq/k9-bits-ai
  Scenario: Count Bits Security Analyst investigations returns "Bad Request" response
    Given new "CountSecurityAgentInvestigations" request
    And request contains "field" parameter with value "verdict"
    And request contains "filter[from]" parameter with value "not-a-time"
    When the request is sent
    Then the response status is 400 Bad Request
    And the response "errors" has length 1
    And the response "errors[0].source.parameter" is equal to "filter[from]"

  @skip @team:ddoghq/k9-bits-ai
  Scenario: Count Bits Security Analyst investigations returns "OK" response
    Given new "CountSecurityAgentInvestigations" request
    And request contains "field" parameter with value "verdict"
    When the request is sent
    Then the response status is 200 OK
    And the response "data.id" is equal to "verdict"
    And the response "data.type" is equal to "investigation_counts"

  @skip @team:ddoghq/k9-bits-ai
  Scenario: Create a Bits Security Analyst investigation returns "Bad Request" response
    Given new "CreateSecurityAgentInvestigation" request
    And body with value {"data": {"type": "investigations", "attributes": {"signal_id": ""}}}
    When the request is sent
    Then the response status is 400 Bad Request
    And the response "errors" has length 1
    And the response "errors[0].source.pointer" is equal to "/data/attributes/signal_id"

  @generated @skip @team:ddoghq/k9-bits-ai
  Scenario: Create a Bits Security Analyst investigation returns "Conflict" response
    Given new "CreateSecurityAgentInvestigation" request
    And body with value {"data": {"attributes": {"rerun": false, "signal_id": "AQAAAaGNHjq4XzqcIQAAAABBWm8xY0wybUFBQmNYSjl1QUFBQUFBQUE"}, "type": "investigations"}}
    When the request is sent
    Then the response status is 409 Conflict

  @skip @team:ddoghq/k9-bits-ai
  Scenario: Create a Bits Security Analyst investigation returns "Not Found" response
    Given new "CreateSecurityAgentInvestigation" request
    And body with value {"data": {"type": "investigations", "attributes": {"signal_id": "AQAAAaGNHjq4AAAAAAAAAABBQUFBQUFBQUFBQUFBQUFBQUFBQUFBQUE"}}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/k9-bits-ai
  Scenario: Create a Bits Security Analyst investigation returns "OK" response
    Given new "CreateSecurityAgentInvestigation" request
    And body with value {"data": {"attributes": {"rerun": false, "signal_id": "AQAAAaGNHjq4XzqcIQAAAABBWm8xY0wybUFBQmNYSjl1QUFBQUFBQUE"}, "type": "investigations"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/k9-bits-ai
  Scenario: Create a Bits Security Analyst investigation returns "Unprocessable Entity" response
    Given new "CreateSecurityAgentInvestigation" request
    And body with value {"data": {"attributes": {"rerun": false, "signal_id": "AQAAAaGNHjq4XzqcIQAAAABBWm8xY0wybUFBQmNYSjl1QUFBQUFBQUE"}, "type": "investigations"}}
    When the request is sent
    Then the response status is 422 Unprocessable Entity

  @team:ddoghq/k9-bits-ai
  Scenario: Create a situational knowledge entry returns "Bad Request" response
    Given new "CreateSecurityAgentSituationalKnowledge" request
    And body with value {"data": {"type": "situational_knowledge", "attributes": {"content": "Large S3 reads from role backup-runner are expected.", "expiration_time": "2020-01-01T00:00:00Z", "status": "disabled"}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/k9-bits-ai
  Scenario: Create a situational knowledge entry returns "Conflict" response
    Given there is a valid "situational_knowledge" in the system
    And new "CreateSecurityAgentSituationalKnowledge" request
    And body with value {"data": {"type": "situational_knowledge", "attributes": {"title": "{{ unique }}", "content": "{{ situational_knowledge.data.attributes.content }}", "tags": ["service:backup"], "status": "disabled"}}}
    When the request is sent
    Then the response status is 409 Conflict

  @team:ddoghq/k9-bits-ai
  Scenario: Create a situational knowledge entry returns "Created" response
    Given new "CreateSecurityAgentSituationalKnowledge" request
    And body with value {"data": {"type": "situational_knowledge", "attributes": {"title": "{{ unique }}", "content": "Large S3 reads from role backup-runner between 01:00 and 03:00 UTC are expected. {{ unique }}", "tags": ["service:backup"], "status": "disabled"}}}
    When the request is sent
    Then the response status is 201 Created
    And the response "data.type" is equal to "situational_knowledge"
    And the response "data.attributes.title" is equal to "{{ unique }}"
    And the response "data.attributes.version" is equal to 1

  @skip-python @skip-ruby @team:ddoghq/k9-bits-ai
  Scenario: Create a skill returns "Bad Request" response
    Given new "CreateSecurityAgentSkill" request
    And body with value {"data": {"type": "skills", "attributes": {"name": "", "content": "1. Check the user's recent VPN logins.", "tags": ["source:okta"], "status": "disabled"}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/k9-bits-ai
  Scenario: Create a skill returns "Conflict" response
    Given there is a valid "skill" in the system
    And new "CreateSecurityAgentSkill" request
    And body with value {"data": {"type": "skills", "attributes": {"name": "{{ skill.data.attributes.name }}", "content": "1. Check the user's recent VPN logins.", "tags": ["source:okta"], "status": "disabled"}}}
    When the request is sent
    Then the response status is 409 Conflict

  @team:ddoghq/k9-bits-ai
  Scenario: Create a skill returns "Created" response
    Given new "CreateSecurityAgentSkill" request
    And body with value {"data": {"type": "skills", "attributes": {"name": "{{ unique }}", "content": "1. Check the user's recent VPN logins.\n2. Ask the user to confirm the login. {{ unique }}", "tags": ["source:okta"], "status": "disabled"}}}
    When the request is sent
    Then the response status is 201 Created
    And the response "data.type" is equal to "skills"
    And the response "data.attributes.name" is equal to "{{ unique }}"
    And the response "data.attributes.version" is equal to 1

  @team:ddoghq/k9-bits-ai
  Scenario: Delete a situational knowledge entry returns "Bad Request" response
    Given new "DeleteSecurityAgentSituationalKnowledge" request
    And request contains "knowledge_id" parameter with value "not-a-uuid"
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/k9-bits-ai
  Scenario: Delete a situational knowledge entry returns "No Content" response
    Given there is a valid "situational_knowledge" in the system
    And new "DeleteSecurityAgentSituationalKnowledge" request
    And request contains "knowledge_id" parameter from "situational_knowledge.data.id"
    When the request is sent
    Then the response status is 204 No Content

  @team:ddoghq/k9-bits-ai
  Scenario: Delete a situational knowledge entry returns "Not Found" response
    Given new "DeleteSecurityAgentSituationalKnowledge" request
    And request contains "knowledge_id" parameter with value "00000000-0000-0000-0000-000000000000"
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/k9-bits-ai
  Scenario: Delete a skill returns "Bad Request" response
    Given new "DeleteSecurityAgentSkill" request
    And request contains "knowledge_id" parameter with value "not-a-uuid"
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/k9-bits-ai
  Scenario: Delete a skill returns "No Content" response
    Given there is a valid "skill" in the system
    And new "DeleteSecurityAgentSkill" request
    And request contains "knowledge_id" parameter from "skill.data.id"
    When the request is sent
    Then the response status is 204 No Content

  @team:ddoghq/k9-bits-ai
  Scenario: Delete a skill returns "Not Found" response
    Given new "DeleteSecurityAgentSkill" request
    And request contains "knowledge_id" parameter with value "00000000-0000-0000-0000-000000000000"
    When the request is sent
    Then the response status is 404 Not Found

  @skip @team:ddoghq/k9-bits-ai
  Scenario: Get a Bits Security Analyst investigation returns "Bad Request" response
    Given new "GetSecurityAgentInvestigation" request
    And request contains "investigation_id" parameter with value "not-a-uuid"
    When the request is sent
    Then the response status is 400 Bad Request
    And the response "errors[0].source.parameter" is equal to "investigation_id"

  @skip @team:ddoghq/k9-bits-ai
  Scenario: Get a Bits Security Analyst investigation returns "Not Found" response
    Given new "GetSecurityAgentInvestigation" request
    And request contains "investigation_id" parameter with value "00000000-0000-4000-8000-000000000000"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/k9-bits-ai
  Scenario: Get a Bits Security Analyst investigation returns "OK" response
    Given new "GetSecurityAgentInvestigation" request
    And request contains "investigation_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @team:ddoghq/k9-bits-ai
  Scenario: Get a situational knowledge entry returns "Bad Request" response
    Given new "GetSecurityAgentSituationalKnowledge" request
    And request contains "knowledge_id" parameter with value "not-a-uuid"
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/k9-bits-ai
  Scenario: Get a situational knowledge entry returns "Not Found" response
    Given new "GetSecurityAgentSituationalKnowledge" request
    And request contains "knowledge_id" parameter with value "00000000-0000-0000-0000-000000000000"
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/k9-bits-ai
  Scenario: Get a situational knowledge entry returns "OK" response
    Given there is a valid "situational_knowledge" in the system
    And new "GetSecurityAgentSituationalKnowledge" request
    And request contains "knowledge_id" parameter from "situational_knowledge.data.id"
    When the request is sent
    Then the response status is 200 OK
    And the response "data.id" has the same value as "situational_knowledge.data.id"
    And the response "data.attributes.title" has the same value as "situational_knowledge.data.attributes.title"

  @team:ddoghq/k9-bits-ai
  Scenario: Get a skill returns "Bad Request" response
    Given new "GetSecurityAgentSkill" request
    And request contains "knowledge_id" parameter with value "not-a-uuid"
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/k9-bits-ai
  Scenario: Get a skill returns "Not Found" response
    Given new "GetSecurityAgentSkill" request
    And request contains "knowledge_id" parameter with value "00000000-0000-0000-0000-000000000000"
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/k9-bits-ai
  Scenario: Get a skill returns "OK" response
    Given there is a valid "skill" in the system
    And new "GetSecurityAgentSkill" request
    And request contains "knowledge_id" parameter from "skill.data.id"
    When the request is sent
    Then the response status is 200 OK
    And the response "data.id" has the same value as "skill.data.id"
    And the response "data.attributes.name" has the same value as "skill.data.attributes.name"

  @skip @team:ddoghq/k9-bits-ai
  Scenario: Get the global knowledge returns "OK" response
    Given there is a valid "global_knowledge" in the system
    And new "GetSecurityAgentGlobalKnowledge" request
    When the request is sent
    Then the response status is 200 OK
    And the response "data.attributes.content" has the same value as "global_knowledge.data.attributes.content"

  @generated @skip @team:ddoghq/k9-bits-ai
  Scenario: Get the user outreach policy returns "Not Found" response
    Given operation "GetSecurityAgentOutreachPolicy" enabled
    And new "GetSecurityAgentOutreachPolicy" request
    When the request is sent
    Then the response status is 404 Not Found

  @skip @team:ddoghq/k9-bits-ai
  Scenario: Get the user outreach policy returns "OK" response
    Given operation "GetSecurityAgentOutreachPolicy" enabled
    And new "GetSecurityAgentOutreachPolicy" request
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "outreach_policy"

  @skip @team:ddoghq/k9-bits-ai
  Scenario: List Bits Security Analyst investigations returns "Bad Request" response
    Given new "ListSecurityAgentInvestigations" request
    And request contains "filter[signal_id]" parameter with value "first-signal,second-signal"
    When the request is sent
    Then the response status is 400 Bad Request
    And the response "errors[0].source.parameter" is equal to "filter[signal_id]"

  @skip @team:ddoghq/k9-bits-ai
  Scenario: List Bits Security Analyst investigations returns "OK" response
    Given new "ListSecurityAgentInvestigations" request
    And request contains "page[size]" parameter with value 1
    When the request is sent
    Then the response status is 200 OK

  @skip-python @skip-ruby @team:ddoghq/k9-bits-ai
  Scenario: List situational knowledge returns "Bad Request" response
    Given new "ListSecurityAgentSituationalKnowledge" request
    And request contains "page[size]" parameter with value 0
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/k9-bits-ai
  Scenario: List situational knowledge returns "OK" response
    Given there is a valid "situational_knowledge" in the system
    And new "ListSecurityAgentSituationalKnowledge" request
    And request contains "filter[id]" parameter with value ["{{ situational_knowledge.data.id }}"]
    When the request is sent
    Then the response status is 200 OK
    And the response "data" has length 1
    And the response "data[0].id" has the same value as "situational_knowledge.data.id"
    And the response "meta.page.total_filtered_count" is equal to 1

  @skip-python @skip-ruby @team:ddoghq/k9-bits-ai
  Scenario: List skills returns "Bad Request" response
    Given new "ListSecurityAgentSkills" request
    And request contains "page[size]" parameter with value 0
    When the request is sent
    Then the response status is 400 Bad Request

  # Lists org-wide data; the list has no id filter.
  @integration-only @team:ddoghq/k9-bits-ai
  Scenario: List skills returns "OK" response
    Given there is a valid "skill" in the system
    And new "ListSecurityAgentSkills" request
    And request contains "filter[status]" parameter with value "disabled"
    And request contains "page[size]" parameter with value 50
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/k9-bits-ai
  Scenario: Remove an allowed outreach domain returns "Bad Request" response
    Given operation "RemoveSecurityAgentOutreachPolicyDomain" enabled
    And new "RemoveSecurityAgentOutreachPolicyDomain" request
    And request contains "domain" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/k9-bits-ai
  Scenario: Remove an allowed outreach domain returns "Conflict" response
    Given operation "RemoveSecurityAgentOutreachPolicyDomain" enabled
    And new "RemoveSecurityAgentOutreachPolicyDomain" request
    And request contains "domain" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 409 Conflict

  @generated @skip @team:ddoghq/k9-bits-ai
  Scenario: Remove an allowed outreach domain returns "Not Found" response
    Given operation "RemoveSecurityAgentOutreachPolicyDomain" enabled
    And new "RemoveSecurityAgentOutreachPolicyDomain" request
    And request contains "domain" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @skip @team:ddoghq/k9-bits-ai
  Scenario: Remove an allowed outreach domain returns "OK" response
    Given operation "RemoveSecurityAgentOutreachPolicyDomain" enabled
    And new "RemoveSecurityAgentOutreachPolicyDomain" request
    And request contains "domain" parameter with value "acme.com"
    When the request is sent
    Then the response status is 200 OK

  @team:ddoghq/k9-bits-ai
  Scenario: Update a situational knowledge entry returns "Bad Request" response
    Given there is a valid "situational_knowledge" in the system
    And new "UpdateSecurityAgentSituationalKnowledge" request
    And request contains "knowledge_id" parameter from "situational_knowledge.data.id"
    And body with value {"data": {"id": "{{ situational_knowledge.data.id }}", "type": "situational_knowledge", "attributes": {"title": " Nightly backup job ", "content": "Large S3 reads from role backup-runner are expected.", "tags": ["service:backup"], "status": "disabled"}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/k9-bits-ai
  Scenario: Update a situational knowledge entry returns "Conflict" response
    Given there is a valid "situational_knowledge" in the system
    And there is a valid "other_situational_knowledge" in the system
    And new "UpdateSecurityAgentSituationalKnowledge" request
    And request contains "knowledge_id" parameter from "situational_knowledge.data.id"
    And body with value {"data": {"id": "{{ situational_knowledge.data.id }}", "type": "situational_knowledge", "attributes": {"title": "{{ situational_knowledge.data.attributes.title }}", "content": "{{ other_situational_knowledge.data.attributes.content }}", "tags": ["service:backup"], "status": "disabled"}}}
    When the request is sent
    Then the response status is 409 Conflict

  @team:ddoghq/k9-bits-ai
  Scenario: Update a situational knowledge entry returns "Not Found" response
    Given new "UpdateSecurityAgentSituationalKnowledge" request
    And request contains "knowledge_id" parameter with value "00000000-0000-0000-0000-000000000000"
    And body with value {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "situational_knowledge", "attributes": {"content": "Large S3 reads from role backup-runner are expected.", "status": "disabled"}}}
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/k9-bits-ai
  Scenario: Update a situational knowledge entry returns "OK" response
    Given there is a valid "situational_knowledge" in the system
    And new "UpdateSecurityAgentSituationalKnowledge" request
    And request contains "knowledge_id" parameter from "situational_knowledge.data.id"
    And body with value {"data": {"id": "{{ situational_knowledge.data.id }}", "type": "situational_knowledge", "attributes": {"title": "{{ unique }}", "content": "Large S3 reads from role backup-runner between 01:00 and 04:00 UTC are expected. {{ unique }}", "tags": ["service:backup"], "status": "disabled"}}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.id" has the same value as "situational_knowledge.data.id"
    And the response "data.attributes.version" is equal to 2

  @team:ddoghq/k9-bits-ai
  Scenario: Update a situational knowledge entry returns "Unprocessable Entity" response
    Given there is a valid "situational_knowledge" in the system
    And new "UpdateSecurityAgentSituationalKnowledge" request
    And request contains "knowledge_id" parameter from "situational_knowledge.data.id"
    And body with value {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "situational_knowledge", "attributes": {"content": "Large S3 reads from role backup-runner are expected.", "status": "disabled"}}}
    When the request is sent
    Then the response status is 422 Unprocessable Entity

  @skip-python @skip-ruby @team:ddoghq/k9-bits-ai
  Scenario: Update a skill returns "Bad Request" response
    Given there is a valid "skill" in the system
    And new "UpdateSecurityAgentSkill" request
    And request contains "knowledge_id" parameter from "skill.data.id"
    And body with value {"data": {"id": "{{ skill.data.id }}", "type": "skills", "attributes": {"name": "", "content": "1. Check the user's recent VPN logins.", "tags": ["source:okta"], "status": "disabled"}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/k9-bits-ai
  Scenario: Update a skill returns "Conflict" response
    Given there is a valid "skill" in the system
    And there is a valid "situational_knowledge" in the system
    And new "UpdateSecurityAgentSkill" request
    And request contains "knowledge_id" parameter from "skill.data.id"
    And body with value {"data": {"id": "{{ skill.data.id }}", "type": "skills", "attributes": {"name": "{{ skill.data.attributes.name }}", "content": "{{ situational_knowledge.data.attributes.content }}", "tags": ["source:okta"], "status": "disabled"}}}
    When the request is sent
    Then the response status is 409 Conflict

  @team:ddoghq/k9-bits-ai
  Scenario: Update a skill returns "Not Found" response
    Given new "UpdateSecurityAgentSkill" request
    And request contains "knowledge_id" parameter with value "00000000-0000-0000-0000-000000000000"
    And body with value {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "skills", "attributes": {"name": "{{ unique }}", "content": "1. Check the user's recent VPN logins.", "tags": ["source:okta"], "status": "disabled"}}}
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/k9-bits-ai
  Scenario: Update a skill returns "OK" response
    Given there is a valid "skill" in the system
    And new "UpdateSecurityAgentSkill" request
    And request contains "knowledge_id" parameter from "skill.data.id"
    And body with value {"data": {"id": "{{ skill.data.id }}", "type": "skills", "attributes": {"name": "{{ skill.data.attributes.name }}", "content": "1. Check the user's recent VPN logins.\n2. Check the device posture.\n3. Ask the user to confirm the login. {{ unique }}", "tags": ["source:okta"], "status": "disabled"}}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.id" has the same value as "skill.data.id"
    And the response "data.attributes.version" is equal to 2

  @team:ddoghq/k9-bits-ai
  Scenario: Update a skill returns "Unprocessable Entity" response
    Given there is a valid "skill" in the system
    And new "UpdateSecurityAgentSkill" request
    And request contains "knowledge_id" parameter from "skill.data.id"
    And body with value {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "skills", "attributes": {"name": "{{ skill.data.attributes.name }}", "content": "1. Check the user's recent VPN logins.", "tags": ["source:okta"], "status": "disabled"}}}
    When the request is sent
    Then the response status is 422 Unprocessable Entity

  @skip @team:ddoghq/k9-bits-ai
  Scenario: Update outreach policy rules returns "Bad Request" response
    Given operation "UpdateSecurityAgentOutreachPolicyRules" enabled
    And new "UpdateSecurityAgentOutreachPolicyRules" request
    And body with value {"data": {"attributes": {"rules": []}, "type": "outreach_policy_rules_update"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/k9-bits-ai
  Scenario: Update outreach policy rules returns "Conflict" response
    Given operation "UpdateSecurityAgentOutreachPolicyRules" enabled
    And new "UpdateSecurityAgentOutreachPolicyRules" request
    And body with value {"data": {"attributes": {"rules": [{"is_enabled": true, "rule_id": "abc-def-ghi"}]}, "type": "outreach_policy_rules_update"}}
    When the request is sent
    Then the response status is 409 Conflict

  @generated @skip @team:ddoghq/k9-bits-ai
  Scenario: Update outreach policy rules returns "Not Found" response
    Given operation "UpdateSecurityAgentOutreachPolicyRules" enabled
    And new "UpdateSecurityAgentOutreachPolicyRules" request
    And body with value {"data": {"attributes": {"rules": [{"is_enabled": true, "rule_id": "abc-def-ghi"}]}, "type": "outreach_policy_rules_update"}}
    When the request is sent
    Then the response status is 404 Not Found

  @skip @team:ddoghq/k9-bits-ai
  Scenario: Update outreach policy rules returns "OK" response
    Given operation "UpdateSecurityAgentOutreachPolicyRules" enabled
    And new "UpdateSecurityAgentOutreachPolicyRules" request
    And body with value {"data": {"attributes": {"rules": [{"is_enabled": true, "rule_id": "abc-def-ghi"}]}, "type": "outreach_policy_rules_update"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "outreach_policy"

  @skip-java @skip-python @skip-typescript @team:ddoghq/k9-bits-ai
  Scenario: Update the global knowledge returns "Bad Request" response
    Given new "UpdateSecurityAgentGlobalKnowledge" request
    And body with value {"data": {"type": "global_knowledge", "attributes": {}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/k9-bits-ai
  Scenario: Update the global knowledge returns "Conflict" response
    Given there is a valid "situational_knowledge" in the system
    And new "UpdateSecurityAgentGlobalKnowledge" request
    And body with value {"data": {"type": "global_knowledge", "attributes": {"content": "{{ situational_knowledge.data.attributes.content }}"}}}
    When the request is sent
    Then the response status is 409 Conflict

  @skip @team:ddoghq/k9-bits-ai
  Scenario: Update the global knowledge returns "OK" response
    Given new "UpdateSecurityAgentGlobalKnowledge" request
    And body with value {"data": {"type": "global_knowledge", "attributes": {"content": "Our production AWS accounts are 123456789012 and 210987654321."}}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.attributes.content" is equal to "Our production AWS accounts are 123456789012 and 210987654321."

  @skip @team:ddoghq/k9-bits-ai
  Scenario: Update the outreach mode returns "Bad Request" response
    Given operation "UpdateSecurityAgentOutreachMode" enabled
    And new "UpdateSecurityAgentOutreachMode" request
    And body with value {"data": {"attributes": {"mode": "always"}, "type": "outreach_policy"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/k9-bits-ai
  Scenario: Update the outreach mode returns "Not Found" response
    Given operation "UpdateSecurityAgentOutreachMode" enabled
    And new "UpdateSecurityAgentOutreachMode" request
    And body with value {"data": {"attributes": {"mode": "automated"}, "type": "outreach_policy"}}
    When the request is sent
    Then the response status is 404 Not Found

  @skip @team:ddoghq/k9-bits-ai
  Scenario: Update the outreach mode returns "OK" response
    Given operation "UpdateSecurityAgentOutreachMode" enabled
    And new "UpdateSecurityAgentOutreachMode" request
    And body with value {"data": {"attributes": {"mode": "automated"}, "type": "outreach_policy"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.attributes.mode" is equal to "automated"

  @generated @skip @team:ddoghq/k9-bits-ai
  Scenario: Get a Bits Security Analyst detection rule returns "Bad Request" response
    Given new "GetSecurityAgentDetectionRule" request
    And request contains "rule_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @skip @team:ddoghq/k9-bits-ai
  Scenario: Get a Bits Security Analyst detection rule returns "Not Found" response
    Given new "GetSecurityAgentDetectionRule" request
    And request contains "rule_id" parameter with value "000-000-000"
    When the request is sent
    Then the response status is 404 Not Found

  @skip @team:ddoghq/k9-bits-ai
  Scenario: Get a Bits Security Analyst detection rule returns "OK" response
    Given there is a valid "security_rule" in the system
    And new "GetSecurityAgentDetectionRule" request
    And request contains "rule_id" parameter from "security_rule.id"
    When the request is sent
    Then the response status is 200 OK
    And the response "data.id" has the same value as "security_rule.id"
    And the response "data.type" is equal to "security_agent_detection_rule"
    And the response "data.attributes.enabled" is false

  @generated @skip @team:ddoghq/k9-bits-ai
  Scenario: List Bits Security Analyst detection rules returns "Bad Request" response
    Given new "ListSecurityAgentDetectionRules" request
    When the request is sent
    Then the response status is 400 Bad Request

  @skip @team:ddoghq/k9-bits-ai
  Scenario: List Bits Security Analyst detection rules returns "OK" response
    Given new "ListSecurityAgentDetectionRules" request
    And request contains "page[size]" parameter with value 1
    When the request is sent
    Then the response status is 200 OK
    And the response "data" has length 1

  @skip @team:ddoghq/k9-bits-ai
  Scenario: Update a Bits Security Analyst detection rule returns "Bad Request" response
    Given there is a valid "security_rule" in the system
    And new "UpdateSecurityAgentDetectionRule" request
    And request contains "rule_id" parameter from "security_rule.id"
    And body with value {"data": {"id": "{{ security_rule.id }}", "type": "security_agent_detection_rule", "attributes": {"enabled": true}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @skip @team:ddoghq/k9-bits-ai
  Scenario: Update a Bits Security Analyst detection rule returns "Not Found" response
    Given new "UpdateSecurityAgentDetectionRule" request
    And request contains "rule_id" parameter with value "000-000-000"
    And body with value {"data": {"id": "000-000-000", "type": "security_agent_detection_rule", "attributes": {"enabled": false}}}
    When the request is sent
    Then the response status is 404 Not Found

  @skip @team:ddoghq/k9-bits-ai
  Scenario: Update a Bits Security Analyst detection rule returns "OK" response
    Given there is a valid "security_rule" in the system
    And new "UpdateSecurityAgentDetectionRule" request
    And request contains "rule_id" parameter from "security_rule.id"
    And body with value {"data": {"id": "{{ security_rule.id }}", "type": "security_agent_detection_rule", "attributes": {"enabled": false}}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.id" has the same value as "security_rule.id"
    And the response "data.attributes.enabled" is false

  @skip @team:ddoghq/k9-bits-ai
  Scenario: Update a Bits Security Analyst detection rule returns "Unprocessable Entity" response
    Given there is a valid "security_rule" in the system
    And new "UpdateSecurityAgentDetectionRule" request
    And request contains "rule_id" parameter from "security_rule.id"
    And body with value {"data": {"id": "000-000-000", "type": "security_agent_detection_rule", "attributes": {"enabled": false}}}
    When the request is sent
    Then the response status is 422 Unprocessable Entity
