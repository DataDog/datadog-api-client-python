@endpoint(bits-security-analyst) @endpoint(bits-security-analyst-v2)
Feature: Bits Security Analyst
  Use the Bits Security Analyst endpoints to start investigations of your
  Cloud SIEM signals, find their investigations, read an investigation's
  verdict and findings, and count investigations.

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
    Given operation "CountSecurityAgentInvestigations" enabled
    And new "CountSecurityAgentInvestigations" request
    And request contains "field" parameter with value "verdict"
    And request contains "filter[from]" parameter with value "not-a-time"
    When the request is sent
    Then the response status is 400 Bad Request
    And the response "errors" has length 1
    And the response "errors[0].source.parameter" is equal to "filter[from]"

  @skip @team:ddoghq/k9-bits-ai
  Scenario: Count Bits Security Analyst investigations returns "OK" response
    Given operation "CountSecurityAgentInvestigations" enabled
    And new "CountSecurityAgentInvestigations" request
    And request contains "field" parameter with value "verdict"
    When the request is sent
    Then the response status is 200 OK
    And the response "data.id" is equal to "verdict"
    And the response "data.type" is equal to "investigation_counts"

  @skip @team:ddoghq/k9-bits-ai
  Scenario: Create a Bits Security Analyst investigation returns "Bad Request" response
    Given operation "CreateSecurityAgentInvestigation" enabled
    And new "CreateSecurityAgentInvestigation" request
    And body with value {"data": {"type": "investigations", "attributes": {"signal_id": ""}}}
    When the request is sent
    Then the response status is 400 Bad Request
    And the response "errors" has length 1
    And the response "errors[0].source.pointer" is equal to "/data/attributes/signal_id"

  @generated @skip @team:ddoghq/k9-bits-ai
  Scenario: Create a Bits Security Analyst investigation returns "Conflict" response
    Given operation "CreateSecurityAgentInvestigation" enabled
    And new "CreateSecurityAgentInvestigation" request
    And body with value {"data": {"attributes": {"rerun": false, "signal_id": "AQAAAaGNHjq4XzqcIQAAAABBWm8xY0wybUFBQmNYSjl1QUFBQUFBQUE"}, "type": "investigations"}}
    When the request is sent
    Then the response status is 409 Conflict

  @skip @team:ddoghq/k9-bits-ai
  Scenario: Create a Bits Security Analyst investigation returns "Not Found" response
    Given operation "CreateSecurityAgentInvestigation" enabled
    And new "CreateSecurityAgentInvestigation" request
    And body with value {"data": {"type": "investigations", "attributes": {"signal_id": "AQAAAaGNHjq4AAAAAAAAAABBQUFBQUFBQUFBQUFBQUFBQUFBQUFBQUE"}}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/k9-bits-ai
  Scenario: Create a Bits Security Analyst investigation returns "OK" response
    Given operation "CreateSecurityAgentInvestigation" enabled
    And new "CreateSecurityAgentInvestigation" request
    And body with value {"data": {"attributes": {"rerun": false, "signal_id": "AQAAAaGNHjq4XzqcIQAAAABBWm8xY0wybUFBQmNYSjl1QUFBQUFBQUE"}, "type": "investigations"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/k9-bits-ai
  Scenario: Create a Bits Security Analyst investigation returns "Unprocessable Entity" response
    Given operation "CreateSecurityAgentInvestigation" enabled
    And new "CreateSecurityAgentInvestigation" request
    And body with value {"data": {"attributes": {"rerun": false, "signal_id": "AQAAAaGNHjq4XzqcIQAAAABBWm8xY0wybUFBQmNYSjl1QUFBQUFBQUE"}, "type": "investigations"}}
    When the request is sent
    Then the response status is 422 Unprocessable Entity

  @skip @skip-python @skip-ruby @team:ddoghq/k9-bits-ai
  Scenario: Create a procedural knowledge entry returns "Bad Request" response
    Given operation "CreateSecurityAgentProceduralKnowledge" enabled
    And new "CreateSecurityAgentProceduralKnowledge" request
    And body with value {"data": {"type": "procedural_knowledge", "attributes": {"name": "", "content": "1. Check the user's recent VPN logins.", "tags": ["source:okta"], "status": "disabled"}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @skip @team:ddoghq/k9-bits-ai
  Scenario: Create a procedural knowledge entry returns "Conflict" response
    Given operation "CreateSecurityAgentProceduralKnowledge" enabled
    And there is a valid "procedural_knowledge" in the system
    And new "CreateSecurityAgentProceduralKnowledge" request
    And body with value {"data": {"type": "procedural_knowledge", "attributes": {"name": "{{ procedural_knowledge.data.attributes.name }}", "content": "1. Check the user's recent VPN logins.", "tags": ["source:okta"], "status": "disabled"}}}
    When the request is sent
    Then the response status is 409 Conflict

  @skip @team:ddoghq/k9-bits-ai
  Scenario: Create a procedural knowledge entry returns "Created" response
    Given operation "CreateSecurityAgentProceduralKnowledge" enabled
    And new "CreateSecurityAgentProceduralKnowledge" request
    And body with value {"data": {"type": "procedural_knowledge", "attributes": {"name": "{{ unique }}", "content": "1. Check the user's recent VPN logins.\n2. Ask the user to confirm the login. {{ unique }}", "tags": ["source:okta"], "status": "disabled"}}}
    When the request is sent
    Then the response status is 201 Created
    And the response "data.type" is equal to "procedural_knowledge"
    And the response "data.attributes.name" is equal to "{{ unique }}"
    And the response "data.attributes.version" is equal to 1

  @skip @team:ddoghq/k9-bits-ai
  Scenario: Delete a procedural knowledge entry returns "Bad Request" response
    Given operation "DeleteSecurityAgentProceduralKnowledge" enabled
    And new "DeleteSecurityAgentProceduralKnowledge" request
    And request contains "knowledge_id" parameter with value "not-a-uuid"
    When the request is sent
    Then the response status is 400 Bad Request

  @skip @team:ddoghq/k9-bits-ai
  Scenario: Delete a procedural knowledge entry returns "No Content" response
    Given operation "DeleteSecurityAgentProceduralKnowledge" enabled
    And operation "CreateSecurityAgentProceduralKnowledge" enabled
    And there is a valid "procedural_knowledge" in the system
    And new "DeleteSecurityAgentProceduralKnowledge" request
    And request contains "knowledge_id" parameter from "procedural_knowledge.data.id"
    When the request is sent
    Then the response status is 204 No Content

  @skip @team:ddoghq/k9-bits-ai
  Scenario: Delete a procedural knowledge entry returns "Not Found" response
    Given operation "DeleteSecurityAgentProceduralKnowledge" enabled
    And new "DeleteSecurityAgentProceduralKnowledge" request
    And request contains "knowledge_id" parameter with value "00000000-0000-0000-0000-000000000000"
    When the request is sent
    Then the response status is 404 Not Found

  @skip @team:ddoghq/k9-bits-ai
  Scenario: Get a Bits Security Analyst investigation returns "Bad Request" response
    Given operation "GetSecurityAgentInvestigation" enabled
    And new "GetSecurityAgentInvestigation" request
    And request contains "investigation_id" parameter with value "not-a-uuid"
    When the request is sent
    Then the response status is 400 Bad Request
    And the response "errors[0].source.parameter" is equal to "investigation_id"

  @skip @team:ddoghq/k9-bits-ai
  Scenario: Get a Bits Security Analyst investigation returns "Not Found" response
    Given operation "GetSecurityAgentInvestigation" enabled
    And new "GetSecurityAgentInvestigation" request
    And request contains "investigation_id" parameter with value "00000000-0000-4000-8000-000000000000"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/k9-bits-ai
  Scenario: Get a Bits Security Analyst investigation returns "OK" response
    Given operation "GetSecurityAgentInvestigation" enabled
    And new "GetSecurityAgentInvestigation" request
    And request contains "investigation_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @skip @team:ddoghq/k9-bits-ai
  Scenario: Get a procedural knowledge entry returns "Bad Request" response
    Given operation "GetSecurityAgentProceduralKnowledge" enabled
    And new "GetSecurityAgentProceduralKnowledge" request
    And request contains "knowledge_id" parameter with value "not-a-uuid"
    When the request is sent
    Then the response status is 400 Bad Request

  @skip @team:ddoghq/k9-bits-ai
  Scenario: Get a procedural knowledge entry returns "Not Found" response
    Given operation "GetSecurityAgentProceduralKnowledge" enabled
    And new "GetSecurityAgentProceduralKnowledge" request
    And request contains "knowledge_id" parameter with value "00000000-0000-0000-0000-000000000000"
    When the request is sent
    Then the response status is 404 Not Found

  @skip @team:ddoghq/k9-bits-ai
  Scenario: Get a procedural knowledge entry returns "OK" response
    Given operation "GetSecurityAgentProceduralKnowledge" enabled
    And operation "CreateSecurityAgentProceduralKnowledge" enabled
    And there is a valid "procedural_knowledge" in the system
    And new "GetSecurityAgentProceduralKnowledge" request
    And request contains "knowledge_id" parameter from "procedural_knowledge.data.id"
    When the request is sent
    Then the response status is 200 OK
    And the response "data.id" has the same value as "procedural_knowledge.data.id"
    And the response "data.attributes.name" has the same value as "procedural_knowledge.data.attributes.name"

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
    Given operation "ListSecurityAgentInvestigations" enabled
    And new "ListSecurityAgentInvestigations" request
    And request contains "filter[signal_id]" parameter with value "first-signal,second-signal"
    When the request is sent
    Then the response status is 400 Bad Request
    And the response "errors[0].source.parameter" is equal to "filter[signal_id]"

  @skip @team:ddoghq/k9-bits-ai
  Scenario: List Bits Security Analyst investigations returns "OK" response
    Given operation "ListSecurityAgentInvestigations" enabled
    And new "ListSecurityAgentInvestigations" request
    And request contains "page[size]" parameter with value 1
    When the request is sent
    Then the response status is 200 OK

  @skip @skip-python @skip-ruby @team:ddoghq/k9-bits-ai
  Scenario: List procedural knowledge returns "Bad Request" response
    Given operation "ListSecurityAgentProceduralKnowledge" enabled
    And new "ListSecurityAgentProceduralKnowledge" request
    And request contains "page[size]" parameter with value 0
    When the request is sent
    Then the response status is 400 Bad Request

  # Lists org-wide data; the list has no id filter.
  @integration-only @skip @team:ddoghq/k9-bits-ai
  Scenario: List procedural knowledge returns "OK" response
    Given operation "ListSecurityAgentProceduralKnowledge" enabled
    And operation "CreateSecurityAgentProceduralKnowledge" enabled
    And there is a valid "procedural_knowledge" in the system
    And new "ListSecurityAgentProceduralKnowledge" request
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

  @skip @skip-python @skip-ruby @team:ddoghq/k9-bits-ai
  Scenario: Update a procedural knowledge entry returns "Bad Request" response
    Given operation "UpdateSecurityAgentProceduralKnowledge" enabled
    And operation "CreateSecurityAgentProceduralKnowledge" enabled
    And there is a valid "procedural_knowledge" in the system
    And new "UpdateSecurityAgentProceduralKnowledge" request
    And request contains "knowledge_id" parameter from "procedural_knowledge.data.id"
    And body with value {"data": {"id": "{{ procedural_knowledge.data.id }}", "type": "procedural_knowledge", "attributes": {"name": "", "content": "1. Check the user's recent VPN logins.", "tags": ["source:okta"], "status": "disabled"}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/k9-bits-ai
  Scenario: Update a procedural knowledge entry returns "Conflict" response
    Given operation "UpdateSecurityAgentProceduralKnowledge" enabled
    And new "UpdateSecurityAgentProceduralKnowledge" request
    And request contains "knowledge_id" parameter from "REPLACE.ME"
    And body with value {"data": {"id": "5e1d2c3b-4a59-4687-9e0f-1a2b3c4d5e6f", "type": "procedural_knowledge", "attributes": {"name": "Impossible travel triage", "content": "1. Check the user's recent VPN logins.\n2. Ask the user to confirm the login.", "tags": ["source:okta"], "status": "enabled"}}}
    When the request is sent
    Then the response status is 409 Conflict

  @skip @team:ddoghq/k9-bits-ai
  Scenario: Update a procedural knowledge entry returns "Not Found" response
    Given operation "UpdateSecurityAgentProceduralKnowledge" enabled
    And new "UpdateSecurityAgentProceduralKnowledge" request
    And request contains "knowledge_id" parameter with value "00000000-0000-0000-0000-000000000000"
    And body with value {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "procedural_knowledge", "attributes": {"name": "{{ unique }}", "content": "1. Check the user's recent VPN logins.", "tags": ["source:okta"], "status": "disabled"}}}
    When the request is sent
    Then the response status is 404 Not Found

  @skip @team:ddoghq/k9-bits-ai
  Scenario: Update a procedural knowledge entry returns "OK" response
    Given operation "UpdateSecurityAgentProceduralKnowledge" enabled
    And operation "CreateSecurityAgentProceduralKnowledge" enabled
    And there is a valid "procedural_knowledge" in the system
    And new "UpdateSecurityAgentProceduralKnowledge" request
    And request contains "knowledge_id" parameter from "procedural_knowledge.data.id"
    And body with value {"data": {"id": "{{ procedural_knowledge.data.id }}", "type": "procedural_knowledge", "attributes": {"name": "{{ procedural_knowledge.data.attributes.name }}", "content": "1. Check the user's recent VPN logins.\n2. Check the device posture.\n3. Ask the user to confirm the login. {{ unique }}", "tags": ["source:okta"], "status": "disabled"}}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.id" has the same value as "procedural_knowledge.data.id"
    And the response "data.attributes.version" is equal to 2

  @skip @team:ddoghq/k9-bits-ai
  Scenario: Update a procedural knowledge entry returns "Unprocessable Entity" response
    Given operation "UpdateSecurityAgentProceduralKnowledge" enabled
    And operation "CreateSecurityAgentProceduralKnowledge" enabled
    And there is a valid "procedural_knowledge" in the system
    And new "UpdateSecurityAgentProceduralKnowledge" request
    And request contains "knowledge_id" parameter from "procedural_knowledge.data.id"
    And body with value {"data": {"id": "00000000-0000-0000-0000-000000000000", "type": "procedural_knowledge", "attributes": {"name": "{{ procedural_knowledge.data.attributes.name }}", "content": "1. Check the user's recent VPN logins.", "tags": ["source:okta"], "status": "disabled"}}}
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
