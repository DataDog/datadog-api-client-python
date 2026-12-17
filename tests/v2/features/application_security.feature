@endpoint(application-security) @endpoint(application-security-v2)
Feature: Application Security
  [Datadog Application
  Security](https://docs.datadoghq.com/security/application_security/)
  provides protection against application-level attacks that aim to exploit
  code-level vulnerabilities, such as Server-Side-Request-Forgery (SSRF),
  SQL injection, Log4Shell, and Reflected Cross-Site-Scripting (XSS). You
  can monitor and protect apps hosted directly on a server, Docker,
  Kubernetes, Amazon ECS, and (for supported languages) AWS Fargate.

  Background:
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "ApplicationSecurity" API

  @generated @skip @team:ddoghq/k9-cws-backend
  Scenario: Create a WAF Policy returns "Bad Request" response
    Given new "CreateApplicationSecurityWafPolicy" request
    And body with value {"data": {"attributes": {"basedOn": "recommended", "description": "Policy applied to internal web applications.", "isDefault": false, "name": "Internal Network Policy", "protectionPresets": ["attack-tools"], "rules": [{"blocking": false, "enabled": true, "extended_data_collection": false, "id": "rasp-001-002"}], "rulesets": [{"blocking": false, "enabled": true, "id": "attack_tool"}], "scope": [{"env": "prod", "service": "billing-service"}], "version": 0}, "type": "policy"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/k9-cws-backend
  Scenario: Create a WAF Policy returns "Concurrent Modification" response
    Given new "CreateApplicationSecurityWafPolicy" request
    And body with value {"data": {"attributes": {"basedOn": "recommended", "description": "Policy applied to internal web applications.", "isDefault": false, "name": "Internal Network Policy", "protectionPresets": ["attack-tools"], "rules": [{"blocking": false, "enabled": true, "extended_data_collection": false, "id": "rasp-001-002"}], "rulesets": [{"blocking": false, "enabled": true, "id": "attack_tool"}], "scope": [{"env": "prod", "service": "billing-service"}], "version": 0}, "type": "policy"}}
    When the request is sent
    Then the response status is 409 Concurrent Modification

  @team:ddoghq/k9-cws-backend
  Scenario: Create a WAF Policy returns "Created" response
    Given new "CreateApplicationSecurityWafPolicy" request
    And body with value {"data": {"attributes": {"basedOn": "recommended", "description": "Policy applied to internal web applications.", "isDefault": false, "name": "Internal Network Policy", "protectionPresets": ["attack-tools"], "rules": [{"blocking": false, "enabled": true, "id": "rasp-001-002"}], "scope": [{"env": "prod", "service": "billing-service"}], "version": 0}, "type": "policy"}}
    When the request is sent
    Then the response status is 201 Created

  @generated @skip @team:ddoghq/k9-cws-backend
  Scenario: Create a WAF Policy returns "Not Found" response
    Given new "CreateApplicationSecurityWafPolicy" request
    And body with value {"data": {"attributes": {"basedOn": "recommended", "description": "Policy applied to internal web applications.", "isDefault": false, "name": "Internal Network Policy", "protectionPresets": ["attack-tools"], "rules": [{"blocking": false, "enabled": true, "extended_data_collection": false, "id": "rasp-001-002"}], "rulesets": [{"blocking": false, "enabled": true, "id": "attack_tool"}], "scope": [{"env": "prod", "service": "billing-service"}], "version": 0}, "type": "policy"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/k9-cws-backend
  Scenario: Create a WAF custom rule returns "Bad Request" response
    Given new "CreateApplicationSecurityWafCustomRule" request
    And body with value {"data": {"attributes": {"action": {"action": "block_request", "parameters": {"location": "/blocking", "status_code": 403}}, "blocking": false, "conditions": [{"operator": "match_regex", "parameters": {"data": "blocked_users", "inputs": [{"address": "server.db.statement", "key_path": []}], "list": [], "options": {"case_sensitive": false, "min_length": 0}, "regex": "path.*", "type": "string", "value": "custom_tag"}}], "enabled": false, "expire_at_seconds": 1767225600, "name": "Block request from a bad useragent", "output": {"attributes": [{"address": "server.db.statement", "key_path": [], "path": "custom.business_logic.login_method", "transformers": ["lowercase"]}], "event": true, "keep": true}, "path_glob": "/api/search/*", "policies": [{"blocking": false, "enabled": true, "policy_id": "recommended"}], "scope": [{"env": "prod", "service": "billing-service"}], "tags": {"category": "business_logic", "type": "users.login.success"}, "transformers": ["lowercase"]}, "type": "custom_rule"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/k9-cws-backend
  Scenario: Create a WAF custom rule returns "Concurrent Modification" response
    Given new "CreateApplicationSecurityWafCustomRule" request
    And body with value {"data": {"attributes": {"action": {"action": "block_request", "parameters": {"location": "/blocking", "status_code": 403}}, "blocking": false, "conditions": [{"operator": "match_regex", "parameters": {"data": "blocked_users", "inputs": [{"address": "server.db.statement", "key_path": []}], "list": [], "options": {"case_sensitive": false, "min_length": 0}, "regex": "path.*", "type": "string", "value": "custom_tag"}}], "enabled": false, "expire_at_seconds": 1767225600, "name": "Block request from a bad useragent", "output": {"attributes": [{"address": "server.db.statement", "key_path": [], "path": "custom.business_logic.login_method", "transformers": ["lowercase"]}], "event": true, "keep": true}, "path_glob": "/api/search/*", "policies": [{"blocking": false, "enabled": true, "policy_id": "recommended"}], "scope": [{"env": "prod", "service": "billing-service"}], "tags": {"category": "business_logic", "type": "users.login.success"}, "transformers": ["lowercase"]}, "type": "custom_rule"}}
    When the request is sent
    Then the response status is 409 Concurrent Modification

  @generated @skip @team:ddoghq/k9-cws-backend
  Scenario: Create a WAF custom rule returns "Created" response
    Given new "CreateApplicationSecurityWafCustomRule" request
    And body with value {"data": {"attributes": {"action": {"action": "block_request", "parameters": {"location": "/blocking", "status_code": 403}}, "blocking": false, "conditions": [{"operator": "match_regex", "parameters": {"data": "blocked_users", "inputs": [{"address": "server.db.statement", "key_path": []}], "list": [], "options": {"case_sensitive": false, "min_length": 0}, "regex": "path.*", "type": "string", "value": "custom_tag"}}], "enabled": false, "expire_at_seconds": 1767225600, "name": "Block request from a bad useragent", "output": {"attributes": [{"address": "server.db.statement", "key_path": [], "path": "custom.business_logic.login_method", "transformers": ["lowercase"]}], "event": true, "keep": true}, "path_glob": "/api/search/*", "policies": [{"blocking": false, "enabled": true, "policy_id": "recommended"}], "scope": [{"env": "prod", "service": "billing-service"}], "tags": {"category": "business_logic", "type": "users.login.success"}, "transformers": ["lowercase"]}, "type": "custom_rule"}}
    When the request is sent
    Then the response status is 201 Created

  @generated @skip @team:ddoghq/k9-cws-backend
  Scenario: Create a WAF exclusion filter returns "Bad Request" response
    Given new "CreateApplicationSecurityWafExclusionFilter" request
    And body with value {"data": {"attributes": {"conditions": [{"operator": "match_regex", "parameters": {"inputs": [{"address": "server.request.query", "key_path": []}], "list": [], "options": {"case_sensitive": false, "min_length": 0}, "regex": "^/admin"}}], "description": "Exclude false positives on a path", "enabled": true, "inputs": [{"address": "server.request.query", "key_path": []}], "ip_list": ["198.51.100.72"], "on_match": "monitor", "parameters": ["list.search.query"], "path_glob": "/accounts/*", "rules_target": [{"rule_id": "dog-913-009", "rule_name": "Detect common directory discovery scans", "tags": {"category": "attack_attempt", "type": "lfi"}}], "scope": [{"env": "www", "service": "prod"}]}, "type": "exclusion_filter"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/k9-cws-backend
  Scenario: Create a WAF exclusion filter returns "Concurrent Modification" response
    Given new "CreateApplicationSecurityWafExclusionFilter" request
    And body with value {"data": {"attributes": {"conditions": [{"operator": "match_regex", "parameters": {"inputs": [{"address": "server.request.query", "key_path": []}], "list": [], "options": {"case_sensitive": false, "min_length": 0}, "regex": "^/admin"}}], "description": "Exclude false positives on a path", "enabled": true, "inputs": [{"address": "server.request.query", "key_path": []}], "ip_list": ["198.51.100.72"], "on_match": "monitor", "parameters": ["list.search.query"], "path_glob": "/accounts/*", "rules_target": [{"rule_id": "dog-913-009", "rule_name": "Detect common directory discovery scans", "tags": {"category": "attack_attempt", "type": "lfi"}}], "scope": [{"env": "www", "service": "prod"}]}, "type": "exclusion_filter"}}
    When the request is sent
    Then the response status is 409 Concurrent Modification

  @team:ddoghq/k9-cws-backend
  Scenario: Create a WAF exclusion filter returns "OK" response
    Given new "CreateApplicationSecurityWafExclusionFilter" request
    And body with value {"data": {"attributes": {"description": "Exclude false positives on a path", "enabled": true, "parameters": ["list.search.query"], "path_glob": "/accounts/*", "rules_target": [{"tags": {"category": "attack_attempt", "type": "lfi"}}], "scope": [{"env": "www", "service": "prod"}]}, "type": "exclusion_filter"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.attributes.enabled" is equal to true

  @team:ddoghq/k9-cws-backend
  Scenario: Create a legacy WAF exclusion filter returns "Bad Request" response
    Given new "CreateApplicationSecurityWafExclusionFilter" request
    And body with value {"data": {"attributes": {"description": "Exclude false positives on a path", "enabled": true, "event_query": "test:1"}, "type": "exclusion_filter"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/k9-cws-backend
  Scenario: Delete a WAF Custom Rule returns "Concurrent Modification" response
    Given new "DeleteApplicationSecurityWafCustomRule" request
    And request contains "custom_rule_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 409 Concurrent Modification

  @generated @skip @team:ddoghq/k9-cws-backend
  Scenario: Delete a WAF Custom Rule returns "No Content" response
    Given new "DeleteApplicationSecurityWafCustomRule" request
    And request contains "custom_rule_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 204 No Content

  @generated @skip @team:ddoghq/k9-cws-backend
  Scenario: Delete a WAF Custom Rule returns "Not Found" response
    Given new "DeleteApplicationSecurityWafCustomRule" request
    And request contains "custom_rule_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/k9-cws-backend
  Scenario: Delete a WAF Policy returns "Bad Request" response
    Given new "DeleteApplicationSecurityWafPolicy" request
    And request contains "policy_id" parameter with value "recommended-blocking"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/k9-cws-backend
  Scenario: Delete a WAF Policy returns "Concurrent Modification" response
    Given new "DeleteApplicationSecurityWafPolicy" request
    And request contains "policy_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 409 Concurrent Modification

  @generated @skip @team:ddoghq/k9-cws-backend
  Scenario: Delete a WAF Policy returns "No Content" response
    Given new "DeleteApplicationSecurityWafPolicy" request
    And request contains "policy_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 204 No Content

  @generated @skip @team:ddoghq/k9-cws-backend
  Scenario: Delete a WAF Policy returns "Not Found" response
    Given new "DeleteApplicationSecurityWafPolicy" request
    And request contains "policy_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/k9-cws-backend
  Scenario: Delete a WAF exclusion filter returns "Concurrent Modification" response
    Given new "DeleteApplicationSecurityWafExclusionFilter" request
    And request contains "exclusion_filter_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 409 Concurrent Modification

  @team:ddoghq/k9-cws-backend
  Scenario: Delete a WAF exclusion filter returns "Not Found" response
    Given new "DeleteApplicationSecurityWafExclusionFilter" request
    And request contains "exclusion_filter_id" parameter with value "unknown"
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/k9-cws-backend
  Scenario: Delete a WAF exclusion filter returns "OK" response
    Given there is a valid "exclusion_filter" in the system
    And new "DeleteApplicationSecurityWafExclusionFilter" request
    And request contains "exclusion_filter_id" parameter from "exclusion_filter.data.id"
    When the request is sent
    Then the response status is 204 OK

  @generated @skip @team:ddoghq/asm-backend
  Scenario: Get Application Security details for a service returns "OK" response
    Given operation "GetAsmServiceByName" enabled
    And new "GetAsmServiceByName" request
    And request contains "service_filter" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/k9-cws-backend
  Scenario: Get a WAF Policy returns "Not Found" response
    Given new "GetApplicationSecurityWafPolicy" request
    And request contains "policy_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/k9-cws-backend
  Scenario: Get a WAF Policy returns "OK" response
    Given there is a valid "policy" in the system
    And new "GetApplicationSecurityWafPolicy" request
    And request contains "policy_id" parameter from "policy.data.id"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/k9-cws-backend
  Scenario: Get a WAF custom rule returns "Not Found" response
    Given new "GetApplicationSecurityWafCustomRule" request
    And request contains "custom_rule_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/k9-cws-backend
  Scenario: Get a WAF custom rule returns "OK" response
    Given new "GetApplicationSecurityWafCustomRule" request
    And request contains "custom_rule_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/k9-cws-backend
  Scenario: Get a WAF exclusion filter returns "Not Found" response
    Given new "GetApplicationSecurityWafExclusionFilter" request
    And request contains "exclusion_filter_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/k9-cws-backend
  Scenario: Get a WAF exclusion filter returns "OK" response
    Given there is a valid "exclusion_filter" in the system
    And new "GetApplicationSecurityWafExclusionFilter" request
    And request contains "exclusion_filter_id" parameter from "exclusion_filter.data.id"
    When the request is sent
    Then the response status is 200 OK

  @team:ddoghq/k9-cws-backend
  Scenario: List all WAF custom rules returns "OK" response
    Given new "ListApplicationSecurityWAFCustomRules" request
    When the request is sent
    Then the response status is 200 OK

  @team:ddoghq/k9-cws-backend
  Scenario: List all WAF exclusion filters returns "OK" response
    Given new "ListApplicationSecurityWafExclusionFilters" request
    When the request is sent
    Then the response status is 200 OK

  @team:ddoghq/k9-cws-backend
  Scenario: List all WAF policies returns "OK" response
    Given new "ListApplicationSecurityWAFPolicies" request
    When the request is sent
    Then the response status is 200 OK

  @team:ddoghq/k9-cws-backend
  Scenario: Update a WAF Custom Rule returns "Bad Request" response
    Given there is a valid "custom_rule" in the system
    And new "UpdateApplicationSecurityWafCustomRule" request
    And request contains "custom_rule_id" parameter from "custom_rule.data.id"
    And body with value {"data": {"type": "custom_rule", "attributes": {"blocking": false, "conditions": [{"operator": "match_regex", "parameters": { "inputs": [ { "address": "server.request.query", "key_path": [ "id" ] } ], "regex": "\\" } } ], "enabled": false, "name": "test", "path_glob": "/test", "scope": [ { "env": "test", "service": "test" } ], "tags": { "category": "attack_attempt", "type": "test"}}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/k9-cws-backend
  Scenario: Update a WAF Custom Rule returns "Concurrent Modification" response
    Given new "UpdateApplicationSecurityWafCustomRule" request
    And request contains "custom_rule_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"action": {"action": "block_request", "parameters": {"location": "/blocking", "status_code": 403}}, "blocking": false, "conditions": [{"operator": "match_regex", "parameters": {"data": "blocked_users", "inputs": [{"address": "server.db.statement", "key_path": []}], "list": [], "options": {"case_sensitive": false, "min_length": 0}, "regex": "path.*", "type": "string", "value": "custom_tag"}}], "enabled": false, "expire_at_seconds": 1767225600, "name": "Block request from bad useragent", "output": {"attributes": [{"address": "server.db.statement", "key_path": [], "path": "custom.business_logic.login_method", "transformers": ["lowercase"]}], "event": true, "keep": true}, "path_glob": "/api/search/*", "policies": [{"blocking": false, "enabled": true, "policy_id": "recommended"}], "scope": [{"env": "prod", "service": "billing-service"}], "tags": {"category": "business_logic", "type": "users.login.success"}, "transformers": ["lowercase"]}, "type": "custom_rule"}}
    When the request is sent
    Then the response status is 409 Concurrent Modification

  @team:ddoghq/k9-cws-backend
  Scenario: Update a WAF Custom Rule returns "OK" response
    Given there is a valid "custom_rule" in the system
    And new "UpdateApplicationSecurityWafCustomRule" request
    And request contains "custom_rule_id" parameter from "custom_rule.data.id"
    And body with value {"data": {"type": "custom_rule", "attributes": {"blocking": false, "conditions": [{"operator": "match_regex", "parameters": { "inputs": [ { "address": "server.request.query", "key_path": [ "id" ] } ], "regex": "badactor" } } ], "enabled": false, "name": "test", "path_glob": "/test", "scope": [ { "env": "test", "service": "test" } ], "tags": { "category": "attack_attempt", "type": "test"}}}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/k9-cws-backend
  Scenario: Update a WAF Policy returns "Bad Request" response
    Given new "UpdateApplicationSecurityWafPolicy" request
    And request contains "policy_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"description": "Policy applied to internal web applications.", "isDefault": false, "name": "Internal Network Policy", "protectionPresets": ["attack-tools"], "rules": [{"blocking": false, "enabled": true, "extended_data_collection": false, "id": "rasp-001-002"}], "rulesets": [{"blocking": false, "enabled": true, "id": "attack_tool"}], "scope": [{"env": "prod", "service": "billing-service"}], "version": 0}, "type": "policy"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/k9-cws-backend
  Scenario: Update a WAF Policy returns "Concurrent Modification" response
    Given new "UpdateApplicationSecurityWafPolicy" request
    And request contains "policy_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"description": "Policy applied to internal web applications.", "isDefault": false, "name": "Internal Network Policy", "protectionPresets": ["attack-tools"], "rules": [{"blocking": false, "enabled": true, "extended_data_collection": false, "id": "rasp-001-002"}], "rulesets": [{"blocking": false, "enabled": true, "id": "attack_tool"}], "scope": [{"env": "prod", "service": "billing-service"}], "version": 0}, "type": "policy"}}
    When the request is sent
    Then the response status is 409 Concurrent Modification

  @generated @skip @team:ddoghq/k9-cws-backend
  Scenario: Update a WAF Policy returns "Not Found" response
    Given new "UpdateApplicationSecurityWafPolicy" request
    And request contains "policy_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"description": "Policy applied to internal web applications.", "isDefault": false, "name": "Internal Network Policy", "protectionPresets": ["attack-tools"], "rules": [{"blocking": false, "enabled": true, "extended_data_collection": false, "id": "rasp-001-002"}], "rulesets": [{"blocking": false, "enabled": true, "id": "attack_tool"}], "scope": [{"env": "prod", "service": "billing-service"}], "version": 0}, "type": "policy"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/k9-cws-backend
  Scenario: Update a WAF Policy returns "OK" response
    Given new "UpdateApplicationSecurityWafPolicy" request
    And request contains "policy_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"description": "Policy applied to internal web applications.", "isDefault": false, "name": "Internal Network Policy", "protectionPresets": ["attack-tools"], "rules": [{"blocking": false, "enabled": true, "extended_data_collection": false, "id": "rasp-001-002"}], "rulesets": [{"blocking": false, "enabled": true, "id": "attack_tool"}], "scope": [{"env": "prod", "service": "billing-service"}], "version": 0}, "type": "policy"}}
    When the request is sent
    Then the response status is 200 OK

  @team:ddoghq/k9-cws-backend
  Scenario: Update a WAF exclusion filter returns "Bad Request" response
    Given there is a valid "custom_rule" in the system
    And new "UpdateApplicationSecurityWafExclusionFilter" request
    And request contains "exclusion_filter_id" parameter from "custom_rule.data.id"
    And body with value {"data": {"attributes": {"description": "Exclude false positives on a path", "enabled": false, "ip_list": ["198.51.100.72"], "on_match": "monitor", "parameters": ["list.search.query"], "path_glob": "/accounts/*", "rules_target": [{"rule_id": "dog-913-009", "tags": {"category": "attack_attempt", "type": "lfi"}}], "scope": [{"env": "www", "service": "prod"}]}, "type": "exclusion_filter"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/k9-cws-backend
  Scenario: Update a WAF exclusion filter returns "Concurrent Modification" response
    Given new "UpdateApplicationSecurityWafExclusionFilter" request
    And request contains "exclusion_filter_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"conditions": [{"operator": "match_regex", "parameters": {"inputs": [{"address": "server.request.query", "key_path": []}], "list": [], "options": {"case_sensitive": false, "min_length": 0}, "regex": "^/admin"}}], "description": "Exclude false positives on a path", "enabled": true, "inputs": [{"address": "server.request.query", "key_path": []}], "ip_list": ["198.51.100.72"], "on_match": "monitor", "parameters": ["list.search.query"], "path_glob": "/accounts/*", "rules_target": [{"rule_id": "dog-913-009", "rule_name": "Detect common directory discovery scans", "tags": {"category": "attack_attempt", "type": "lfi"}}], "scope": [{"env": "www", "service": "prod"}]}, "type": "exclusion_filter"}}
    When the request is sent
    Then the response status is 409 Concurrent Modification

  @team:ddoghq/k9-cws-backend
  Scenario: Update a WAF exclusion filter returns "Not Found" response
    Given new "UpdateApplicationSecurityWafExclusionFilter" request
    And request contains "exclusion_filter_id" parameter with value "unknown"
    And body with value {"data": {"attributes": {"description": "Exclude false positives on a path", "enabled": true, "parameters": ["list.search.query"], "path_glob": "/accounts/*", "rules_target": [{"rule_id": "dog-913-009", "tags": {"category": "attack_attempt", "type": "lfi"}}], "scope": [{"env": "www", "service": "prod"}]}, "type": "exclusion_filter"}}
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/k9-cws-backend
  Scenario: Update a WAF exclusion filter returns "OK" response
    Given there is a valid "exclusion_filter" in the system
    And new "UpdateApplicationSecurityWafExclusionFilter" request
    And request contains "exclusion_filter_id" parameter from "exclusion_filter.data.id"
    And body with value {"data": {"attributes": {"description": "Exclude false positives on a path", "enabled": false, "ip_list": ["198.51.100.72"], "on_match": "monitor"}, "type": "exclusion_filter"}}
    When the request is sent
    Then the response status is 200 OK

  @team:ddoghq/k9-cws-backend
  Scenario: Update a legacy WAF exclusion filter returns "Bad Request" response
    Given there is a valid "exclusion_filter" in the system
    And new "UpdateApplicationSecurityWafExclusionFilter" request
    And request contains "exclusion_filter_id" parameter from "exclusion_filter.data.id"
    And body with value {"data": {"attributes": {"description": "Exclude false positives on a path", "enabled": true, "event_query": "test:1"}, "type": "exclusion_filter"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/k9-cws-backend
  Scenario: Create a WAF custom rule returns "Not Found" response
    Given new "CreateApplicationSecurityWafCustomRule" request
    And body with value {"data": {"type": "custom_rule", "attributes": {"blocking": false, "conditions": [{"operator": "match_regex", "parameters": {"inputs": [{"address": "server.request.query", "key_path": ["id"]}], "regex": "badactor"}}], "enabled": false, "name": "test", "path_glob": "/test", "policies": [{"policy_id": "unknown-waf-policy", "enabled": true, "blocking": false}], "scope": [{"env": "test", "service": "test"}], "tags": {"category": "attack_attempt", "type": "test"}}}}
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/k9-cws-backend
  Scenario: Update a WAF Custom Rule returns "Not Found" response
    Given new "UpdateApplicationSecurityWafCustomRule" request
    And request contains "custom_rule_id" parameter with value "unknown-waf-custom-rule"
    And body with value {"data": {"type": "custom_rule", "attributes": {"blocking": false, "conditions": [{"operator": "match_regex", "parameters": {"inputs": [{"address": "server.request.query", "key_path": ["id"]}], "regex": "badactor"}}], "enabled": false, "name": "test", "path_glob": "/test", "policies": [{"policy_id": "unknown-waf-policy", "enabled": true, "blocking": false}], "scope": [{"env": "test", "service": "test"}], "tags": {"category": "attack_attempt", "type": "test"}}}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/asm-backend
  Scenario: List all API data scanners returns "OK" response
    Given operation "ListApplicationSecurityDataScanners" enabled
    And new "ListApplicationSecurityDataScanners" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/asm-backend
  Scenario: Get an API data scanner returns "Not Found" response
    Given operation "GetApplicationSecurityDataScanner" enabled
    And new "GetApplicationSecurityDataScanner" request
    And request contains "scanner_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/asm-backend
  Scenario: Get an API data scanner returns "OK" response
    Given operation "GetApplicationSecurityDataScanner" enabled
    And new "GetApplicationSecurityDataScanner" request
    And request contains "scanner_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/asm-backend
  Scenario: Create an API data scanner returns "Bad Request" response
    Given operation "CreateApplicationSecurityDataScanner" enabled
    And new "CreateApplicationSecurityDataScanner" request
    And body with value {"data": {"type": "application_security_data_scanner", "attributes": {"name": "My token scanner", "description": "Finds API tokens in request and response parameters.", "key": {"operator": "match_regex", "parameters": {"regex": "(?i)token", "list": ["api_token"], "options": {"case_sensitive": false, "min_length": 8}}}, "value": {"operator": "match_regex", "parameters": {"regex": "(?i)token", "list": ["api_token"], "options": {"case_sensitive": false, "min_length": 8}}}, "tags": {"category": "credentials", "type": "token"}}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/asm-backend
  Scenario: Create an API data scanner returns "Concurrent Modification" response
    Given operation "CreateApplicationSecurityDataScanner" enabled
    And new "CreateApplicationSecurityDataScanner" request
    And body with value {"data": {"type": "application_security_data_scanner", "attributes": {"name": "My token scanner", "description": "Finds API tokens in request and response parameters.", "key": {"operator": "match_regex", "parameters": {"regex": "(?i)token", "list": ["api_token"], "options": {"case_sensitive": false, "min_length": 8}}}, "value": {"operator": "match_regex", "parameters": {"regex": "(?i)token", "list": ["api_token"], "options": {"case_sensitive": false, "min_length": 8}}}, "tags": {"category": "credentials", "type": "token"}}}}
    When the request is sent
    Then the response status is 409 Concurrent Modification

  @generated @skip @team:ddoghq/asm-backend
  Scenario: Create an API data scanner returns "Created" response
    Given operation "CreateApplicationSecurityDataScanner" enabled
    And new "CreateApplicationSecurityDataScanner" request
    And body with value {"data": {"type": "application_security_data_scanner", "attributes": {"name": "My token scanner", "description": "Finds API tokens in request and response parameters.", "key": {"operator": "match_regex", "parameters": {"regex": "(?i)token", "list": ["api_token"], "options": {"case_sensitive": false, "min_length": 8}}}, "value": {"operator": "match_regex", "parameters": {"regex": "(?i)token", "list": ["api_token"], "options": {"case_sensitive": false, "min_length": 8}}}, "tags": {"category": "credentials", "type": "token"}}}}
    When the request is sent
    Then the response status is 201 Created

  @generated @skip @team:ddoghq/asm-backend
  Scenario: Update an API data scanner returns "Bad Request" response
    Given operation "UpdateApplicationSecurityDataScanner" enabled
    And new "UpdateApplicationSecurityDataScanner" request
    And request contains "scanner_id" parameter from "REPLACE.ME"
    And body with value {"data": {"id": "2f2d5b2e-3f6a-4c8e-9a51-0b7d4c1e8f20", "type": "application_security_data_scanner", "attributes": {"name": "My token scanner", "description": "Finds API tokens in request and response parameters.", "key": {"operator": "match_regex", "parameters": {"regex": "(?i)token", "list": ["api_token"], "options": {"case_sensitive": false, "min_length": 8}}}, "value": {"operator": "match_regex", "parameters": {"regex": "(?i)token", "list": ["api_token"], "options": {"case_sensitive": false, "min_length": 8}}}, "tags": {"category": "credentials", "type": "token"}, "is_enabled": false}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/asm-backend
  Scenario: Update an API data scanner returns "Concurrent Modification" response
    Given operation "UpdateApplicationSecurityDataScanner" enabled
    And new "UpdateApplicationSecurityDataScanner" request
    And request contains "scanner_id" parameter from "REPLACE.ME"
    And body with value {"data": {"id": "2f2d5b2e-3f6a-4c8e-9a51-0b7d4c1e8f20", "type": "application_security_data_scanner", "attributes": {"name": "My token scanner", "description": "Finds API tokens in request and response parameters.", "key": {"operator": "match_regex", "parameters": {"regex": "(?i)token", "list": ["api_token"], "options": {"case_sensitive": false, "min_length": 8}}}, "value": {"operator": "match_regex", "parameters": {"regex": "(?i)token", "list": ["api_token"], "options": {"case_sensitive": false, "min_length": 8}}}, "tags": {"category": "credentials", "type": "token"}, "is_enabled": false}}}
    When the request is sent
    Then the response status is 409 Concurrent Modification

  @generated @skip @team:ddoghq/asm-backend
  Scenario: Update an API data scanner returns "Not Found" response
    Given operation "UpdateApplicationSecurityDataScanner" enabled
    And new "UpdateApplicationSecurityDataScanner" request
    And request contains "scanner_id" parameter from "REPLACE.ME"
    And body with value {"data": {"id": "2f2d5b2e-3f6a-4c8e-9a51-0b7d4c1e8f20", "type": "application_security_data_scanner", "attributes": {"name": "My token scanner", "description": "Finds API tokens in request and response parameters.", "key": {"operator": "match_regex", "parameters": {"regex": "(?i)token", "list": ["api_token"], "options": {"case_sensitive": false, "min_length": 8}}}, "value": {"operator": "match_regex", "parameters": {"regex": "(?i)token", "list": ["api_token"], "options": {"case_sensitive": false, "min_length": 8}}}, "tags": {"category": "credentials", "type": "token"}, "is_enabled": false}}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/asm-backend
  Scenario: Update an API data scanner returns "OK" response
    Given operation "UpdateApplicationSecurityDataScanner" enabled
    And new "UpdateApplicationSecurityDataScanner" request
    And request contains "scanner_id" parameter from "REPLACE.ME"
    And body with value {"data": {"id": "2f2d5b2e-3f6a-4c8e-9a51-0b7d4c1e8f20", "type": "application_security_data_scanner", "attributes": {"name": "My token scanner", "description": "Finds API tokens in request and response parameters.", "key": {"operator": "match_regex", "parameters": {"regex": "(?i)token", "list": ["api_token"], "options": {"case_sensitive": false, "min_length": 8}}}, "value": {"operator": "match_regex", "parameters": {"regex": "(?i)token", "list": ["api_token"], "options": {"case_sensitive": false, "min_length": 8}}}, "tags": {"category": "credentials", "type": "token"}, "is_enabled": false}}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/asm-backend
  Scenario: Delete an API data scanner returns "Bad Request" response
    Given operation "DeleteApplicationSecurityDataScanner" enabled
    And new "DeleteApplicationSecurityDataScanner" request
    And request contains "scanner_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/asm-backend
  Scenario: Delete an API data scanner returns "Concurrent Modification" response
    Given operation "DeleteApplicationSecurityDataScanner" enabled
    And new "DeleteApplicationSecurityDataScanner" request
    And request contains "scanner_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 409 Concurrent Modification

  @generated @skip @team:ddoghq/asm-backend
  Scenario: Delete an API data scanner returns "No Content" response
    Given operation "DeleteApplicationSecurityDataScanner" enabled
    And new "DeleteApplicationSecurityDataScanner" request
    And request contains "scanner_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 204 No Content

  @generated @skip @team:ddoghq/asm-backend
  Scenario: Delete an API data scanner returns "Not Found" response
    Given operation "DeleteApplicationSecurityDataScanner" enabled
    And new "DeleteApplicationSecurityDataScanner" request
    And request contains "scanner_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found
