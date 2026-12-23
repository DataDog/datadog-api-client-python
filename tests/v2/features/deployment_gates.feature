@endpoint(deployment-gates) @endpoint(deployment-gates-v2)
Feature: Deployment Gates
  Manage Deployment Gates using this API to reduce the likelihood and impact
  of incidents caused by deployments. See the [Deployment Gates
  documentation](https://docs.datadoghq.com/deployment_gates/) for more
  information.

  Background:
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "DeploymentGates" API

  @team:ddoghq/ci-app-backend
  Scenario: Create bits deployment analysis deployment rule returns "OK" response
    Given there is a valid "deployment_gate" in the system
    And new "CreateDeploymentRule" request
    And request contains "gate_id" parameter from "deployment_gate.data.id"
    And body with value {"data": {"attributes": {"dry_run": false, "name": "Bits deployment analysis rule", "options": {"duration": 900}, "type": "bits_deployment_analysis"}, "type": "deployment_rule"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.attributes.type" is equal to "bits_deployment_analysis"

  @team:ddoghq/ci-app-backend
  Scenario: Create deployment gate returns "Bad Request" response
    Given new "CreateDeploymentGate" request
    And body with value {"data": {"attributes": {"env": "", "service":"test-service", "identifier": "my-gate"}, "type": "deployment_gate"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ci-app-backend
  Scenario: Create deployment gate returns "Bad request." response
    Given new "CreateDeploymentGate" request
    And body with value {"data": {"attributes": {"dry_run": false, "env": "production", "identifier": "pre", "service": "my-service"}, "type": "deployment_gate"}}
    When the request is sent
    Then the response status is 400 Bad request.

  @team:ddoghq/ci-app-backend
  Scenario: Create deployment gate returns "OK" response
    Given new "CreateDeploymentGate" request
    And body with value {"data": {"attributes": {"dry_run": false, "env": "production", "identifier": "my-gate-1", "service": "my-service"}, "type": "deployment_gate"}}
    When the request is sent
    Then the response status is 200 OK

  @team:ddoghq/ci-app-backend
  Scenario: Create deployment rule returns "Bad Request" response
    Given there is a valid "deployment_gate" in the system
    And new "CreateDeploymentRule" request
    And request contains "gate_id" parameter from "deployment_gate.data.id"
    And body with value {"data": {"attributes": {"dry_run": false, "name":"test", "options": {"excluded_resources": []}, "type": "fdd"}, "type": "deployment_rule"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ci-app-backend
  Scenario: Create deployment rule returns "Bad request." response
    Given new "CreateDeploymentRule" request
    And request contains "gate_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"dry_run": false, "name": "My deployment rule", "options": {"allowed_resources": ["resource1", "resource2"], "duration": 3600, "excluded_resources": ["resource1", "resource2"]}, "type": "faulty_deployment_detection"}, "type": "deployment_rule"}}
    When the request is sent
    Then the response status is 400 Bad request.

  @team:ddoghq/ci-app-backend
  Scenario: Create deployment rule returns "OK" response
    Given there is a valid "deployment_gate" in the system
    And new "CreateDeploymentRule" request
    And request contains "gate_id" parameter from "deployment_gate.data.id"
    And body with value {"data": {"attributes": {"dry_run": false, "name": "My deployment rule", "options": {"excluded_resources": []}, "type": "faulty_deployment_detection"}, "type": "deployment_rule"}}
    When the request is sent
    Then the response status is 200 OK

  @team:ddoghq/ci-app-backend
  Scenario: Create monitor deployment rule with monitor IDs returns "OK" response
    Given there is a valid "deployment_gate" in the system
    And there is a valid "monitor" in the system
    And new "CreateDeploymentRule" request
    And request contains "gate_id" parameter from "deployment_gate.data.id"
    And body with value {"data": {"attributes": {"dry_run": false, "name": "Specific monitor deployment rule", "options": {"monitor_ids": [{"id": "{{ monitor.id }}", "groups": []}]}, "type": "monitor"}, "type": "deployment_rule"}}
    When the request is sent
    Then the response status is 200 OK

  @team:ddoghq/ci-app-backend
  Scenario: Create monitor deployment rule with query and monitor IDs returns "Bad Request" response
    Given there is a valid "deployment_gate" in the system
    And new "CreateDeploymentRule" request
    And request contains "gate_id" parameter from "deployment_gate.data.id"
    And body with value {"data": {"attributes": {"dry_run": false, "name": "Ambiguous monitor deployment rule", "options": {"query": "service:transaction-backend env:production", "monitor_ids": [{"id": "123456", "groups": []}]}, "type": "monitor"}, "type": "deployment_rule"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/ci-app-backend
  Scenario: Create monitor deployment rule with query returns "OK" response
    Given there is a valid "deployment_gate" in the system
    And new "CreateDeploymentRule" request
    And request contains "gate_id" parameter from "deployment_gate.data.id"
    And body with value {"data": {"attributes": {"dry_run": false, "name": "Query monitor deployment rule", "options": {"query": "service:transaction-backend env:production"}, "type": "monitor"}, "type": "deployment_rule"}}
    When the request is sent
    Then the response status is 200 OK

  @team:ddoghq/ci-app-backend
  Scenario: Delete deployment gate returns "Bad Request" response
    Given new "DeleteDeploymentGate" request
    And request contains "id" parameter with value "invalid-gate-id"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ci-app-backend
  Scenario: Delete deployment gate returns "Bad request." response
    Given new "DeleteDeploymentGate" request
    And request contains "id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad request.

  @team:ddoghq/ci-app-backend
  Scenario: Delete deployment gate returns "Deployment gate not found." response
    Given new "DeleteDeploymentGate" request
    And request contains "id" parameter with value "00000000-0000-0000-0000-000000000000"
    When the request is sent
    Then the response status is 404 Deployment gate not found.

  @team:ddoghq/ci-app-backend
  Scenario: Delete deployment gate returns "No Content" response
    Given there is a valid "deployment_gate" in the system
    And new "DeleteDeploymentGate" request
    And request contains "id" parameter from "deployment_gate.data.id"
    When the request is sent
    Then the response status is 204 No Content

  @team:ddoghq/ci-app-backend
  Scenario: Delete deployment rule returns "Bad Request" response
    Given new "DeleteDeploymentRule" request
    And request contains "gate_id" parameter with value "invalid-gate-id"
    And request contains "id" parameter with value "invalid-rule-id"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ci-app-backend
  Scenario: Delete deployment rule returns "Bad request." response
    Given new "DeleteDeploymentRule" request
    And request contains "gate_id" parameter from "REPLACE.ME"
    And request contains "id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad request.

  @team:ddoghq/ci-app-backend
  Scenario: Delete deployment rule returns "Deployment gate not found." response
    Given new "DeleteDeploymentRule" request
    And request contains "gate_id" parameter with value "00000000-0000-0000-0000-000000000000"
    And request contains "id" parameter with value "00000000-0000-0000-0000-000000000000"
    When the request is sent
    Then the response status is 404 Deployment gate not found.

  @team:ddoghq/ci-app-backend
  Scenario: Delete deployment rule returns "No Content" response
    Given there is a valid "deployment_gate" in the system
    And there is a valid "deployment_rule" in the system
    And new "DeleteDeploymentRule" request
    And request contains "gate_id" parameter from "deployment_gate.data.id"
    And request contains "id" parameter from "deployment_rule.data.id"
    When the request is sent
    Then the response status is 204 No Content

  @generated @skip @team:ddoghq/ci-app-backend
  Scenario: Get a deployment gate evaluation result returns "Bad request." response
    Given new "GetDeploymentGatesEvaluationResult" request
    And request contains "id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad request.

  @generated @skip @team:ddoghq/ci-app-backend
  Scenario: Get a deployment gate evaluation result returns "Deployment gate not found." response
    Given new "GetDeploymentGatesEvaluationResult" request
    And request contains "id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Deployment gate not found.

  @generated @skip @team:ddoghq/ci-app-backend
  Scenario: Get a deployment gate evaluation result returns "OK" response
    Given new "GetDeploymentGatesEvaluationResult" request
    And request contains "id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @team:ddoghq/ci-app-backend
  Scenario: Get a deployment gates evaluation result returns "Deployment gate not found." response
    Given new "GetDeploymentGatesEvaluationResult" request
    And request contains "id" parameter with value "00000000-0000-0000-0000-000000000000"
    When the request is sent
    Then the response status is 404 Deployment gate not found.

  @team:ddoghq/ci-app-backend
  Scenario: Get a deployment gates evaluation result returns "OK" response
    Given there is a valid "deployment_gate" in the system
    And there is a valid "deployment_rule" in the system
    And there is a valid "deployment_gates_evaluation" in the system
    And new "GetDeploymentGatesEvaluationResult" request
    And request contains "id" parameter from "deployment_gates_evaluation.data.id"
    When the request is sent
    Then the response status is 200 OK
    And the response "data.type" is equal to "deployment_gates_evaluation_result_response"

  @generated @skip @team:ddoghq/ci-app-backend
  Scenario: Get all deployment gates returns "Bad request." response
    Given new "ListDeploymentGates" request
    When the request is sent
    Then the response status is 400 Bad request.

  @generated @skip @team:ddoghq/ci-app-backend
  Scenario: Get all deployment gates returns "OK" response
    Given new "ListDeploymentGates" request
    When the request is sent
    Then the response status is 200 OK

  @team:ddoghq/ci-app-backend
  Scenario: Get deployment gate returns "Bad Request" response
    Given new "GetDeploymentGate" request
    And request contains "id" parameter with value "invalid-gate-id"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ci-app-backend
  Scenario: Get deployment gate returns "Bad request." response
    Given new "GetDeploymentGate" request
    And request contains "id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad request.

  @team:ddoghq/ci-app-backend
  Scenario: Get deployment gate returns "Deployment gate not found." response
    Given new "GetDeploymentGate" request
    And request contains "id" parameter with value "00000000-0000-0000-0000-000000000000"
    When the request is sent
    Then the response status is 404 Deployment gate not found.

  @team:ddoghq/ci-app-backend
  Scenario: Get deployment gate returns "OK" response
    Given there is a valid "deployment_gate" in the system
    And new "GetDeploymentGate" request
    And request contains "id" parameter from "deployment_gate.data.id"
    When the request is sent
    Then the response status is 200 OK

  @team:ddoghq/ci-app-backend
  Scenario: Get deployment rule returns "Bad Request" response
    Given there is a valid "deployment_gate" in the system
    And there is a valid "deployment_rule" in the system
    And new "GetDeploymentRule" request
    And request contains "gate_id" parameter with value "invalid-gate-id"
    And request contains "id" parameter with value "invalid-rule-id"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ci-app-backend
  Scenario: Get deployment rule returns "Bad request." response
    Given new "GetDeploymentRule" request
    And request contains "gate_id" parameter from "REPLACE.ME"
    And request contains "id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad request.

  @team:ddoghq/ci-app-backend
  Scenario: Get deployment rule returns "Deployment rule not found." response
    Given new "GetDeploymentRule" request
    And request contains "gate_id" parameter with value "00000000-0000-0000-0000-000000000000"
    And request contains "id" parameter with value "00000000-0000-0000-0000-000000000000"
    When the request is sent
    Then the response status is 404 Deployment rule not found.

  @team:ddoghq/ci-app-backend
  Scenario: Get deployment rule returns "OK" response
    Given there is a valid "deployment_gate" in the system
    And there is a valid "deployment_rule" in the system
    And new "GetDeploymentRule" request
    And request contains "gate_id" parameter from "deployment_gate.data.id"
    And request contains "id" parameter from "deployment_rule.data.id"
    When the request is sent
    Then the response status is 200 OK

  @team:ddoghq/ci-app-backend
  Scenario: Get rules for a deployment gate returns "Bad request." response
    Given new "GetDeploymentGateRules" request
    And request contains "gate_id" parameter with value "not-a-valid-id"
    When the request is sent
    Then the response status is 400 Bad request.

  @team:ddoghq/ci-app-backend
  Scenario: Get rules for a deployment gate returns "OK" response
    Given there is a valid "deployment_gate" in the system
    And new "GetDeploymentGateRules" request
    And request contains "gate_id" parameter from "deployment_gate.data.id"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ci-app-backend
  Scenario: List deployment gate evaluations returns "Bad request." response
    Given new "ListDeploymentGateEvaluations" request
    When the request is sent
    Then the response status is 400 Bad request.

  @generated @skip @team:ddoghq/ci-app-backend
  Scenario: List deployment gate evaluations returns "OK" response
    Given new "ListDeploymentGateEvaluations" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ci-app-backend @with-pagination
  Scenario: List deployment gate evaluations returns "OK" response with pagination
    Given new "ListDeploymentGateEvaluations" request
    When the request with pagination is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ci-app-backend
  Scenario: List deployment gate rule evaluations returns "Bad request." response
    Given new "ListDeploymentRuleEvaluations" request
    When the request is sent
    Then the response status is 400 Bad request.

  @generated @skip @team:ddoghq/ci-app-backend
  Scenario: List deployment gate rule evaluations returns "OK" response
    Given new "ListDeploymentRuleEvaluations" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ci-app-backend @with-pagination
  Scenario: List deployment gate rule evaluations returns "OK" response with pagination
    Given new "ListDeploymentRuleEvaluations" request
    When the request with pagination is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ci-app-backend
  Scenario: Trigger a deployment gate evaluation returns "Accepted" response
    Given new "TriggerDeploymentGatesEvaluation" request
    And body with value {"data": {"attributes": {"configuration": {"dry_run": false, "rules": [{"dry_run": false, "name": "error rate monitors", "options": {"duration": 300, "query": "service:transaction-backend env:production"}, "type": "monitor"}]}, "env": "staging", "identifier": "pre-deploy", "primary_tag": "region:us-east-1", "service": "transaction-backend", "version": "v1.2.3"}, "type": "deployment_gates_evaluation_request"}}
    When the request is sent
    Then the response status is 202 Accepted

  @generated @skip @team:ddoghq/ci-app-backend
  Scenario: Trigger a deployment gate evaluation returns "Bad request." response
    Given new "TriggerDeploymentGatesEvaluation" request
    And body with value {"data": {"attributes": {"configuration": {"dry_run": false, "rules": [{"dry_run": false, "name": "error rate monitors", "options": {"duration": 300, "query": "service:transaction-backend env:production"}, "type": "monitor"}]}, "env": "staging", "identifier": "pre-deploy", "primary_tag": "region:us-east-1", "service": "transaction-backend", "version": "v1.2.3"}, "type": "deployment_gates_evaluation_request"}}
    When the request is sent
    Then the response status is 400 Bad request.

  @generated @skip @team:ddoghq/ci-app-backend
  Scenario: Trigger a deployment gate evaluation returns "Deployment gate not found." response
    Given new "TriggerDeploymentGatesEvaluation" request
    And body with value {"data": {"attributes": {"configuration": {"dry_run": false, "rules": [{"dry_run": false, "name": "error rate monitors", "options": {"duration": 300, "query": "service:transaction-backend env:production"}, "type": "monitor"}]}, "env": "staging", "identifier": "pre-deploy", "primary_tag": "region:us-east-1", "service": "transaction-backend", "version": "v1.2.3"}, "type": "deployment_gates_evaluation_request"}}
    When the request is sent
    Then the response status is 404 Deployment gate not found.

  @team:ddoghq/ci-app-backend
  Scenario: Trigger a deployment gates evaluation returns "Accepted" response
    Given there is a valid "deployment_gate" in the system
    And there is a valid "deployment_rule" in the system
    And new "TriggerDeploymentGatesEvaluation" request
    And body with value {"data": {"attributes": {"env": "production", "identifier": "{{ deployment_gate.data.attributes.identifier }}", "service": "my-service"}, "type": "deployment_gates_evaluation_request"}}
    When the request is sent
    Then the response status is 202 Accepted
    And the response "data.type" is equal to "deployment_gates_evaluation_response"

  @team:ddoghq/ci-app-backend
  Scenario: Trigger a deployment gates evaluation returns "Bad request." response
    Given new "TriggerDeploymentGatesEvaluation" request
    And body with value {"data": {"attributes": {"env": "", "service": "my-service"}, "type": "deployment_gates_evaluation_request"}}
    When the request is sent
    Then the response status is 400 Bad request.

  @team:ddoghq/ci-app-backend
  Scenario: Trigger a deployment gates evaluation returns "Deployment gate not found." response
    Given new "TriggerDeploymentGatesEvaluation" request
    And body with value {"data": {"attributes": {"env": "staging", "service": "non-existent-service-xyz"}, "type": "deployment_gates_evaluation_request"}}
    When the request is sent
    Then the response status is 404 Deployment gate not found.

  @team:ddoghq/ci-app-backend
  Scenario: Trigger a deployment gates evaluation with an inline bits deployment analysis rule returns "Accepted" response
    Given there is a valid "deployment_gate" in the system
    And new "TriggerDeploymentGatesEvaluation" request
    And body with value {"data": {"attributes": {"configuration": {"dry_run": false, "rules": [{"dry_run": false, "name": "bits deployment analysis", "options": {"duration": 900}, "type": "bits_deployment_analysis"}]}, "env": "production", "identifier": "{{ deployment_gate.data.attributes.identifier }}", "service": "my-service"}, "type": "deployment_gates_evaluation_request"}}
    When the request is sent
    Then the response status is 202 Accepted
    And the response "data.type" is equal to "deployment_gates_evaluation_response"

  @team:ddoghq/ci-app-backend
  Scenario: Update deployment gate returns "Bad Request" response
    Given new "UpdateDeploymentGate" request
    And request contains "id" parameter with value "invalid-gate-id"
    And body with value {"data": {"attributes": {"dry_run":true}, "id": "invalid-gate-id", "type": "deployment_gate"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ci-app-backend
  Scenario: Update deployment gate returns "Bad request." response
    Given new "UpdateDeploymentGate" request
    And request contains "id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"dry_run": false}, "id": "12345678-1234-1234-1234-123456789012", "type": "deployment_gate"}}
    When the request is sent
    Then the response status is 400 Bad request.

  @team:ddoghq/ci-app-backend
  Scenario: Update deployment gate returns "Deployment gate not found." response
    Given new "UpdateDeploymentGate" request
    And request contains "id" parameter with value "00000000-0000-0000-0000-000000000000"
    And body with value {"data": {"attributes": {"dry_run": false}, "id": "12345678-1234-1234-1234-123456789012", "type": "deployment_gate"}}
    When the request is sent
    Then the response status is 404 Deployment gate not found.

  @team:ddoghq/ci-app-backend
  Scenario: Update deployment gate returns "OK" response
    Given there is a valid "deployment_gate" in the system
    And new "UpdateDeploymentGate" request
    And request contains "id" parameter from "deployment_gate.data.id"
    And body with value {"data": {"attributes": {"dry_run": false}, "id": "12345678-1234-1234-1234-123456789012", "type": "deployment_gate"}}
    When the request is sent
    Then the response status is 200 OK

  @team:ddoghq/ci-app-backend
  Scenario: Update deployment rule returns "Bad Request" response
    Given there is a valid "deployment_gate" in the system
    And there is a valid "deployment_rule" in the system
    And new "UpdateDeploymentRule" request
    And request contains "gate_id" parameter with value "invalid-gate-id"
    And request contains "id" parameter with value "invalid-rule-id"
    And body with value {"data": {"attributes": {"dry_run": false, "name": "Updated deployment rule", "options": {"excluded_resources": []}}, "type": "deployment_rule"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ci-app-backend
  Scenario: Update deployment rule returns "Bad request." response
    Given new "UpdateDeploymentRule" request
    And request contains "gate_id" parameter from "REPLACE.ME"
    And request contains "id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"dry_run": false, "name": "Updated deployment rule", "options": {"allowed_resources": ["resource1", "resource2"], "duration": 3600, "excluded_resources": ["resource1", "resource2"]}}, "type": "deployment_rule"}}
    When the request is sent
    Then the response status is 400 Bad request.

  @team:ddoghq/ci-app-backend
  Scenario: Update deployment rule returns "Deployment rule not found." response
    Given new "UpdateDeploymentRule" request
    And request contains "gate_id" parameter with value "00000000-0000-0000-0000-000000000000"
    And request contains "id" parameter with value "00000000-0000-0000-0000-000000000000"
    And body with value {"data": {"attributes": {"dry_run": false, "name": "Updated deployment rule", "options": {"duration": 3600, "excluded_resources": ["resource1", "resource2"]}}, "type": "deployment_rule"}}
    When the request is sent
    Then the response status is 404 Deployment rule not found.

  @team:ddoghq/ci-app-backend
  Scenario: Update deployment rule returns "OK" response
    Given there is a valid "deployment_gate" in the system
    And there is a valid "deployment_rule" in the system
    And new "UpdateDeploymentRule" request
    And request contains "gate_id" parameter from "deployment_gate.data.id"
    And request contains "id" parameter from "deployment_rule.data.id"
    And body with value {"data": {"attributes": {"dry_run": false, "name": "Updated deployment rule", "options": {"excluded_resources": []}}, "type": "deployment_rule"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ci-app-backend
  Scenario: Create deployment gate evaluation feedback returns "Bad Request" response
    Given operation "CreateDeploymentGateEvaluationFeedback" enabled
    And new "CreateDeploymentGateEvaluationFeedback" request
    And request contains "id" parameter from "REPLACE.ME"
    And body with value {"data": {"id": "9f3c7e12-4a8b-4d6e-91c2-3b5a7d9e0f12", "type": "gate_evaluation_feedback", "attributes": {"verdict": "incorrect", "rule_evaluation_id": "2c9c8b63-6a3f-4c66-8e3b-7d8a0f9b2e02", "comment": "Monitor fired due to a planned load test rather than a deployment regression.", "notification_kind": "blocking"}}}
    When the request is sent
    Then the response status is 400 Bad Request


  @generated @skip @team:ddoghq/ci-app-backend
  Scenario: Create deployment gate evaluation feedback returns "Created" response
    Given operation "CreateDeploymentGateEvaluationFeedback" enabled
    And new "CreateDeploymentGateEvaluationFeedback" request
    And request contains "id" parameter from "REPLACE.ME"
    And body with value {"data": {"id": "9f3c7e12-4a8b-4d6e-91c2-3b5a7d9e0f12", "type": "gate_evaluation_feedback", "attributes": {"verdict": "incorrect", "rule_evaluation_id": "2c9c8b63-6a3f-4c66-8e3b-7d8a0f9b2e02", "comment": "Monitor fired due to a planned load test rather than a deployment regression.", "notification_kind": "blocking"}}}
    When the request is sent
    Then the response status is 201 Created

  @generated @skip @team:ddoghq/ci-app-backend
  Scenario: Create deployment gate evaluation feedback returns "Not Found" response
    Given operation "CreateDeploymentGateEvaluationFeedback" enabled
    And new "CreateDeploymentGateEvaluationFeedback" request
    And request contains "id" parameter from "REPLACE.ME"
    And body with value {"data": {"id": "9f3c7e12-4a8b-4d6e-91c2-3b5a7d9e0f12", "type": "gate_evaluation_feedback", "attributes": {"verdict": "incorrect", "rule_evaluation_id": "2c9c8b63-6a3f-4c66-8e3b-7d8a0f9b2e02", "comment": "Monitor fired due to a planned load test rather than a deployment regression.", "notification_kind": "blocking"}}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/ci-app-backend
  Scenario: List deployment gate evaluation feedback returns "Bad Request" response
    Given operation "ListDeploymentGateEvaluationFeedback" enabled
    And new "ListDeploymentGateEvaluationFeedback" request
    And request contains "id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ci-app-backend
  Scenario: List deployment gate evaluation feedback returns "OK" response
    Given operation "ListDeploymentGateEvaluationFeedback" enabled
    And new "ListDeploymentGateEvaluationFeedback" request
    And request contains "id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ci-app-backend
  Scenario: List deployment gate feedback returns "Bad Request" response
    Given operation "ListDeploymentGateFeedback" enabled
    And new "ListDeploymentGateFeedback" request
    And request contains "id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ci-app-backend
  Scenario: List deployment gate feedback returns "OK" response
    Given operation "ListDeploymentGateFeedback" enabled
    And new "ListDeploymentGateFeedback" request
    And request contains "id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ci-app-backend @with-pagination
  Scenario: List deployment gate feedback returns "OK" response with pagination
    Given operation "ListDeploymentGateFeedback" enabled
    And new "ListDeploymentGateFeedback" request
    And request contains "id" parameter from "REPLACE.ME"
    When the request with pagination is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ci-app-backend
  Scenario: Update deployment gate evaluation feedback returns "Bad Request" response
    Given operation "UpdateDeploymentGateEvaluationFeedback" enabled
    And new "UpdateDeploymentGateEvaluationFeedback" request
    And request contains "id" parameter from "REPLACE.ME"
    And request contains "feedback_id" parameter from "REPLACE.ME"
    And body with value {"data": {"id": "4e1eac85-8c51-4e88-a05d-9fac2b1d4a04", "type": "deployment_gate_feedback", "attributes": {"verdict": "incorrect", "feedback": "false_positive", "comment": "Confirmed as a real regression after checking error logs."}}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ci-app-backend
  Scenario: Update deployment gate evaluation feedback returns "Not Found" response
    Given operation "UpdateDeploymentGateEvaluationFeedback" enabled
    And new "UpdateDeploymentGateEvaluationFeedback" request
    And request contains "id" parameter from "REPLACE.ME"
    And request contains "feedback_id" parameter from "REPLACE.ME"
    And body with value {"data": {"id": "4e1eac85-8c51-4e88-a05d-9fac2b1d4a04", "type": "deployment_gate_feedback", "attributes": {"verdict": "incorrect", "feedback": "false_positive", "comment": "Confirmed as a real regression after checking error logs."}}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/ci-app-backend
  Scenario: Update deployment gate evaluation feedback returns "OK" response
    Given operation "UpdateDeploymentGateEvaluationFeedback" enabled
    And new "UpdateDeploymentGateEvaluationFeedback" request
    And request contains "id" parameter from "REPLACE.ME"
    And request contains "feedback_id" parameter from "REPLACE.ME"
    And body with value {"data": {"id": "4e1eac85-8c51-4e88-a05d-9fac2b1d4a04", "type": "deployment_gate_feedback", "attributes": {"verdict": "incorrect", "feedback": "false_positive", "comment": "Confirmed as a real regression after checking error logs."}}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ci-app-backend
  Scenario: Create deployment gate evaluation feedback returns "Conflict" response
    Given operation "CreateDeploymentGateEvaluationFeedback" enabled
    And new "CreateDeploymentGateEvaluationFeedback" request
    And request contains "id" parameter from "REPLACE.ME"
    And body with value {"data": {"id": "9f3c7e12-4a8b-4d6e-91c2-3b5a7d9e0f12", "type": "gate_evaluation_feedback", "attributes": {"verdict": "incorrect", "rule_evaluation_id": "2c9c8b63-6a3f-4c66-8e3b-7d8a0f9b2e02", "comment": "Monitor fired due to a planned load test rather than a deployment regression.", "notification_kind": "blocking"}}}
    When the request is sent
    Then the response status is 409 Conflict
