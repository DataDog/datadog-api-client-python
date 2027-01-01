@endpoint(experiments) @endpoint(experiments-v2)
Feature: Experiments
  Create and manage experiments, metrics, subject types, SQL models, and
  protocols.

  Background:
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "Experiments" API

  @generated @skip @team:ddoghq/experimentation
  Scenario: Archive experiment protocol returns "Invalid request or protocol settings." response
    Given new "ArchiveExperimentProtocol" request
    And request contains "protocol_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Invalid request or protocol settings.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Archive experiment protocol returns "No protocol with this ID exists in the organization." response
    Given new "ArchiveExperimentProtocol" request
    And request contains "protocol_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 No protocol with this ID exists in the organization.

  @team:ddoghq/experimentation
  Scenario: Archive experiment protocol returns "OK" response
    Given new "ArchiveExperimentProtocol" request
    And there is a valid "experiment_protocol" in the system
    And request contains "protocol_id" parameter from "experiment_protocol.data.id"
    And request contains "expected_updated_at" parameter from "experiment_protocol.data.attributes.updated_at"
    When the request is sent
    Then the response status is 200 OK
    And the response "data.attributes.status" is equal to "ARCHIVED"
    And the response "data.attributes.experiment_count" is equal to 0
    And the response "data.attributes" has field "created_at"
    And the response "data.attributes" has field "archived_at"

  @generated @skip @team:ddoghq/experimentation
  Scenario: Archive experiment protocol returns "The protocol is already archived or expected_updated_at is stale." response
    Given new "ArchiveExperimentProtocol" request
    And request contains "protocol_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 409 The protocol is already archived or expected_updated_at is stale.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Archive exposure SQL model returns "Malformed exposure SQL model ID (not a valid UUID)." response
    Given new "ArchiveExposureSQLModel" request
    And request contains "exposure_sql_model_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Malformed exposure SQL model ID (not a valid UUID).

  @generated @skip @team:ddoghq/experimentation
  Scenario: Archive exposure SQL model returns "No exposure SQL model with this ID exists for the organization." response
    Given new "ArchiveExposureSQLModel" request
    And request contains "exposure_sql_model_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 No exposure SQL model with this ID exists for the organization.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Archive exposure SQL model returns "The exposure SQL model was archived. Archiving an already-archived model succeeds and leaves the original archive time in place." response
    Given new "ArchiveExposureSQLModel" request
    And request contains "exposure_sql_model_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 204 The exposure SQL model was archived. Archiving an already-archived model succeeds and leaves the original archive time in place.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Attach a holdout to an experiment returns "Invalid membership change, malformed ID, or invalid request body. For a managed holdout on a started experiment, the detail is `Holdouts can only be added or removed from draft experiments.`" response
    Given new "AttachExperimentHoldout" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    And body with value {"data": {"id": "f1f2f3f4-0000-0000-0000-000000000000", "type": "experiment-holdouts"}}
    When the request is sent
    Then the response status is 400 Invalid membership change, malformed ID, or invalid request body. For a managed holdout on a started experiment, the detail is `Holdouts can only be added or removed from draft experiments.`

  @generated @skip @team:ddoghq/experimentation
  Scenario: Attach a holdout to an experiment returns "Request body sent with a media type other than `application/json` or `application/vnd.api+json`." response
    Given new "AttachExperimentHoldout" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    And body with value {"data": {"id": "f1f2f3f4-0000-0000-0000-000000000000", "type": "experiment-holdouts"}}
    When the request is sent
    Then the response status is 415 Request body sent with a media type other than `application/json` or `application/vnd.api+json`.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Attach a holdout to an experiment returns "The experiment or holdout was not found." response
    Given new "AttachExperimentHoldout" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    And body with value {"data": {"id": "f1f2f3f4-0000-0000-0000-000000000000", "type": "experiment-holdouts"}}
    When the request is sent
    Then the response status is 404 The experiment or holdout was not found.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Attach a holdout to an experiment returns "The holdout is already attached or conflicts with the current experiment configuration." response
    Given new "AttachExperimentHoldout" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    And body with value {"data": {"id": "f1f2f3f4-0000-0000-0000-000000000000", "type": "experiment-holdouts"}}
    When the request is sent
    Then the response status is 409 The holdout is already attached or conflicts with the current experiment configuration.

  @team:ddoghq/experimentation
  Scenario: Attach a holdout to an experiment returns "The holdout was attached." response
    Given there is a valid "feature_flag" in the system
    And there is a valid "environment" in the system
    And there is a valid "experiment_subject_type" in the system
    And there is a valid "experiment_metric" in the system
    And there is a valid "configured_experiment" in the system
    And there is a valid "holdout" in the system
    And new "AttachExperimentHoldout" request
    And request contains "experiment_id" parameter from "configured_experiment.data.id"
    And body with value {"data": {"id": "{{ holdout.data.id }}", "type": "experiment-holdouts"}}
    When the request is sent
    Then the response status is 204 The holdout was attached.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Cancel experiment returns "Malformed experiment ID, malformed request body, or a missing/blank reason." response
    Given new "CancelExperiment" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"reason": "Experiment configuration was incorrect"}, "type": "cancel-experiment-request"}}
    When the request is sent
    Then the response status is 400 Malformed experiment ID, malformed request body, or a missing/blank reason.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Cancel experiment returns "No experiment with this ID exists for the organization." response
    Given new "CancelExperiment" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"reason": "Experiment configuration was incorrect"}, "type": "cancel-experiment-request"}}
    When the request is sent
    Then the response status is 404 No experiment with this ID exists for the organization.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Cancel experiment returns "The experiment cannot be canceled in its current state." response
    Given new "CancelExperiment" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"reason": "Experiment configuration was incorrect"}, "type": "cancel-experiment-request"}}
    When the request is sent
    Then the response status is 409 The experiment cannot be canceled in its current state.

  @team:ddoghq/experimentation
  Scenario: Cancel experiment returns "The experiment was canceled and unlinked from its feature flag allocations." response
    Given new "CancelExperiment" request
    And there is a valid "experiment" in the system
    And request contains "experiment_id" parameter from "experiment.data.id"
    And body with value {"data": {"type": "cancel-experiment-request", "attributes": {"reason": "Cancel the test experiment"}}}
    When the request is sent
    Then the response status is 204 The experiment was canceled and unlinked from its feature flag allocations.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Cancel holdout run returns "Malformed holdout ID (not a valid UUID)." response
    Given new "CancelHoldoutRun" request
    And request contains "holdout_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Malformed holdout ID (not a valid UUID).

  @generated @skip @team:ddoghq/experimentation
  Scenario: Cancel holdout run returns "The analysis run was canceled." response
    Given new "CancelHoldoutRun" request
    And request contains "holdout_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 204 The analysis run was canceled.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Cancel holdout run returns "The holdout or analysis run does not exist." response
    Given new "CancelHoldoutRun" request
    And request contains "holdout_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 The holdout or analysis run does not exist.

  @team:ddoghq/experimentation
  Scenario: Cancel holdout run returns "The latest run has already ended, a newly triggered run is still starting, or the current state does not permit cancellation." response
    Given there is a valid "experiment_subject_type" in the system
    And there is a valid "experiment_metric" in the system
    And there is a valid "holdout" in the system
    And new "CancelHoldoutRun" request
    And request contains "holdout_id" parameter from "holdout.data.id"
    When the request is sent
    Then the response status is 409 The latest run has already ended, a newly triggered run is still starting, or the current state does not permit cancellation.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Conclude experiment returns "Malformed experiment ID, malformed request body, or a missing decision_variant_key." response
    Given new "ConcludeExperiment" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"decision_variant_key": "treatment"}, "type": "conclude-experiment-request"}}
    When the request is sent
    Then the response status is 400 Malformed experiment ID, malformed request body, or a missing decision_variant_key.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Conclude experiment returns "No experiment with this ID exists for the organization." response
    Given new "ConcludeExperiment" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"decision_variant_key": "treatment"}, "type": "conclude-experiment-request"}}
    When the request is sent
    Then the response status is 404 No experiment with this ID exists for the organization.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Conclude experiment returns "The experiment is not running or ready for a decision, its linked feature flag environment requires an approval for the rollout this would perform, or that flag has a pending suggestion for its allocations." response
    Given new "ConcludeExperiment" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"decision_variant_key": "treatment"}, "type": "conclude-experiment-request"}}
    When the request is sent
    Then the response status is 409 The experiment is not running or ready for a decision, its linked feature flag environment requires an approval for the rollout this would perform, or that flag has a pending suggestion for its allocations.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Conclude experiment returns "The experiment was concluded and the winning variant was rolled out to its linked feature flag allocation." response
    Given new "ConcludeExperiment" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"decision_variant_key": "treatment"}, "type": "conclude-experiment-request"}}
    When the request is sent
    Then the response status is 204 The experiment was concluded and the winning variant was rolled out to its linked feature flag allocation.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Create a holdout returns "A global holdout overlaps the requested window for this subject type, or an external holdout key collides with an existing record." response
    Given new "CreateHoldout" request
    And body with value {"data": {"attributes": {"analysis_end": "2027-03-01T00:00:00Z", "analysis_start": "2027-02-01T00:00:00Z", "decision_metrics": [{"is_primary": true, "metric_id": "c7e18c21-9fd4-4634-8282-028cacc45f0b"}], "experiment_inclusion_end": "2027-02-01T00:00:00Z", "experiment_inclusion_start": "2027-01-01T00:00:00Z", "holdout_type": "SELECTIVE", "uses_datadog_feature_flags": true, "name": "Checkout holdout", "subject_type_id": "35e3a1ae-1ded-461c-b389-80e1acf78af9", "traffic_allocation": 0.05}, "type": "holdouts"}}
    When the request is sent
    Then the response status is 409 A global holdout overlaps the requested window for this subject type, or an external holdout key collides with an existing record.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Create a holdout returns "A referenced subject type, metric, exposure SQL model, or experiment was not found." response
    Given new "CreateHoldout" request
    And body with value {"data": {"attributes": {"analysis_end": "2027-03-01T00:00:00Z", "analysis_start": "2027-02-01T00:00:00Z", "decision_metrics": [{"is_primary": true, "metric_id": "c7e18c21-9fd4-4634-8282-028cacc45f0b"}], "experiment_inclusion_end": "2027-02-01T00:00:00Z", "experiment_inclusion_start": "2027-01-01T00:00:00Z", "holdout_type": "SELECTIVE", "uses_datadog_feature_flags": true, "name": "Checkout holdout", "subject_type_id": "35e3a1ae-1ded-461c-b389-80e1acf78af9", "traffic_allocation": 0.05}, "type": "holdouts"}}
    When the request is sent
    Then the response status is 404 A referenced subject type, metric, exposure SQL model, or experiment was not found.

  @team:ddoghq/experimentation
  Scenario: Create a holdout returns "Created" response
    Given there is a valid "experiment_subject_type" in the system
    And there is a valid "experiment_metric" in the system
    And new "CreateHoldout" request
    And body with value {"data": {"attributes": {"analysis_end": "{{ timeISO('now + 14d') }}", "analysis_start": "{{ timeISO('now + 7d') }}", "decision_metrics": [{"is_primary": true, "metric_id": "{{ experiment_metric.data.id }}"}], "experiment_inclusion_end": "{{ timeISO('now + 7d') }}", "experiment_inclusion_start": "{{ timeISO('now + 1d') }}", "holdout_type": "SELECTIVE", "uses_datadog_feature_flags": true, "name": "holdout-{{ unique_hash }}", "subject_type_id": "{{ experiment_subject_type.data.id }}", "traffic_allocation": 0.05}, "type": "holdouts"}}
    When the request is sent
    Then the response status is 201 Created
    And the response "data.type" is equal to "holdouts"
    And the response "data.attributes.uses_datadog_feature_flags" is equal to true
    And the response "data.attributes.holdout_type" is equal to "SELECTIVE"
    And the response "data.attributes.state" is equal to "PENDING"

  @generated @skip @team:ddoghq/experimentation
  Scenario: Create a holdout returns "Malformed body, client-supplied ID, or validation failure." response
    Given new "CreateHoldout" request
    And body with value {"data": {"attributes": {"analysis_end": "2027-03-01T00:00:00Z", "analysis_start": "2027-02-01T00:00:00Z", "decision_metrics": [{"is_primary": true, "metric_id": "c7e18c21-9fd4-4634-8282-028cacc45f0b"}], "experiment_inclusion_end": "2027-02-01T00:00:00Z", "experiment_inclusion_start": "2027-01-01T00:00:00Z", "holdout_type": "SELECTIVE", "uses_datadog_feature_flags": true, "name": "Checkout holdout", "subject_type_id": "35e3a1ae-1ded-461c-b389-80e1acf78af9", "traffic_allocation": 0.05}, "type": "holdouts"}}
    When the request is sent
    Then the response status is 400 Malformed body, client-supplied ID, or validation failure.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Create a holdout returns "Request body sent with a media type other than `application/json` or `application/vnd.api+json`." response
    Given new "CreateHoldout" request
    And body with value {"data": {"attributes": {"analysis_end": "2027-03-01T00:00:00Z", "analysis_start": "2027-02-01T00:00:00Z", "decision_metrics": [{"is_primary": true, "metric_id": "c7e18c21-9fd4-4634-8282-028cacc45f0b"}], "experiment_inclusion_end": "2027-02-01T00:00:00Z", "experiment_inclusion_start": "2027-01-01T00:00:00Z", "holdout_type": "SELECTIVE", "uses_datadog_feature_flags": true, "name": "Checkout holdout", "subject_type_id": "35e3a1ae-1ded-461c-b389-80e1acf78af9", "traffic_allocation": 0.05}, "type": "holdouts"}}
    When the request is sent
    Then the response status is 415 Request body sent with a media type other than `application/json` or `application/vnd.api+json`.

  @team:ddoghq/experimentation
  Scenario: Create bandit returns "Created" response
    Given operation "CreateBandit" enabled
    And there is a valid "feature_flag" in the system
    And there is a valid "environment" in the system
    And there is a valid "experiment_subject_type" in the system
    And new "CreateBandit" request
    And body with value {"data": {"type": "bandits", "attributes": {"name": "bandit-{{ unique_hash }}", "datadog_flag_configuration": {"feature_flag_id": "{{ feature_flag.data.id }}", "environment_id": "{{ environment.data.id }}", "targeting_rules": []}, "variants": [{"feature_flag_variant_id": "{{ feature_flag.data.attributes.variants[0].id }}", "is_fallback": true}, {"feature_flag_variant_id": "{{ feature_flag.data.attributes.variants[1].id }}"}], "subject_type_id": "{{ experiment_subject_type.data.id }}", "tags": ["bdd"]}}}
    When the request is sent
    Then the response status is 201 Created
    And the response "data.attributes.status" is equal to "DRAFT"
    And the response "data.attributes.variants" has item with field "is_fallback" with value true

  @generated @skip @team:ddoghq/experimentation
  Scenario: Create bandit returns "Invalid request body: a missing name, a malformed or unknown attribute, a read-only attribute, invalid variants or prior, or a referenced flag, variant, environment, metric, subject type, exposure SQL model, or schedule that doesn't exist for the organization. May return several errors." response
    Given operation "CreateBandit" enabled
    And new "CreateBandit" request
    And body with value {"data": {"attributes": {"aggregation_window_seconds": 3600, "bayesian_prior": {"arm_standard_deviation": 100, "grand_mean": 0, "grand_mean_standard_deviation": 10000}, "datadog_flag_configuration": {"environment_id": "660e8400-e29b-41d4-a716-446655440000", "feature_flag_id": "550e8400-e29b-41d4-a716-446655440000", "targeting_rules": []}, "description": "Find the button color that maximizes checkout revenue.", "exposure_sql_model_id": "aa0e8400-e29b-41d4-a716-446655440000", "lookback_seconds": 2592000, "metric_id": "990e8400-e29b-41d4-a716-446655440000", "name": "Checkout button color", "refresh_schedule_id": "cc0e8400-e29b-41d4-a716-446655440000", "scheduled_end_at": "2026-12-01T00:00:00Z", "subject_type_id": "880e8400-e29b-41d4-a716-446655440000", "tags": ["checkout"], "teams": ["growth"], "variants": [{"feature_flag_variant_id": "770e8400-e29b-41d4-a716-446655440001", "is_active": true, "is_fallback": true}], "warmup_seconds": 86400}, "type": "bandits"}}
    When the request is sent
    Then the response status is 400 Invalid request body: a missing name, a malformed or unknown attribute, a read-only attribute, invalid variants or prior, or a referenced flag, variant, environment, metric, subject type, exposure SQL model, or schedule that doesn't exist for the organization. May return several errors.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Create bandit returns "Request body sent with a media type other than application/json or application/vnd.api+json." response
    Given operation "CreateBandit" enabled
    And new "CreateBandit" request
    And body with value {"data": {"attributes": {"aggregation_window_seconds": 3600, "bayesian_prior": {"arm_standard_deviation": 100, "grand_mean": 0, "grand_mean_standard_deviation": 10000}, "datadog_flag_configuration": {"environment_id": "660e8400-e29b-41d4-a716-446655440000", "feature_flag_id": "550e8400-e29b-41d4-a716-446655440000", "targeting_rules": []}, "description": "Find the button color that maximizes checkout revenue.", "exposure_sql_model_id": "aa0e8400-e29b-41d4-a716-446655440000", "lookback_seconds": 2592000, "metric_id": "990e8400-e29b-41d4-a716-446655440000", "name": "Checkout button color", "refresh_schedule_id": "cc0e8400-e29b-41d4-a716-446655440000", "scheduled_end_at": "2026-12-01T00:00:00Z", "subject_type_id": "880e8400-e29b-41d4-a716-446655440000", "tags": ["checkout"], "teams": ["growth"], "variants": [{"feature_flag_variant_id": "770e8400-e29b-41d4-a716-446655440001", "is_active": true, "is_fallback": true}], "warmup_seconds": 86400}, "type": "bandits"}}
    When the request is sent
    Then the response status is 415 Request body sent with a media type other than application/json or application/vnd.api+json.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Create bandit returns "The request conflicts with the flag's current state; for example, a pending change request touches its targeting rules." response
    Given operation "CreateBandit" enabled
    And new "CreateBandit" request
    And body with value {"data": {"attributes": {"aggregation_window_seconds": 3600, "bayesian_prior": {"arm_standard_deviation": 100, "grand_mean": 0, "grand_mean_standard_deviation": 10000}, "datadog_flag_configuration": {"environment_id": "660e8400-e29b-41d4-a716-446655440000", "feature_flag_id": "550e8400-e29b-41d4-a716-446655440000", "targeting_rules": []}, "description": "Find the button color that maximizes checkout revenue.", "exposure_sql_model_id": "aa0e8400-e29b-41d4-a716-446655440000", "lookback_seconds": 2592000, "metric_id": "990e8400-e29b-41d4-a716-446655440000", "name": "Checkout button color", "refresh_schedule_id": "cc0e8400-e29b-41d4-a716-446655440000", "scheduled_end_at": "2026-12-01T00:00:00Z", "subject_type_id": "880e8400-e29b-41d4-a716-446655440000", "tags": ["checkout"], "teams": ["growth"], "variants": [{"feature_flag_variant_id": "770e8400-e29b-41d4-a716-446655440001", "is_active": true, "is_fallback": true}], "warmup_seconds": 86400}, "type": "bandits"}}
    When the request is sent
    Then the response status is 409 The request conflicts with the flag's current state; for example, a pending change request touches its targeting rules.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Create experiment metric group from collection returns "Bad Request" response
    Given new "CreateExperimentMetricGroupFromCollection" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    And request contains "metric_collection_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/experimentation
  Scenario: Create experiment metric group from collection returns "Conflict" response
    Given new "CreateExperimentMetricGroupFromCollection" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    And request contains "metric_collection_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 409 Conflict

  @team:ddoghq/experimentation
  Scenario: Create experiment metric group from collection returns "Created" response
    Given new "CreateExperimentMetricGroupFromCollection" request
    And there is a valid "experiment_metric" in the system
    And there is a valid "experiment_metric_collection_with_metric" in the system
    And there is a valid "experiment" in the system
    And request contains "experiment_id" parameter from "experiment.data.id"
    And request contains "metric_collection_id" parameter from "experiment_metric_collection_with_metric.data.id"
    When the request is sent
    Then the response status is 201 Created
    And the response "data.attributes.metrics" has length 1

  @generated @skip @team:ddoghq/experimentation
  Scenario: Create experiment metric group from collection returns "Not Found" response
    Given new "CreateExperimentMetricGroupFromCollection" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    And request contains "metric_collection_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/experimentation
  Scenario: Create experiment metric group returns "Bad Request" response
    Given new "CreateExperimentMetricGroup" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"metrics": [{"metric_id": "550e8400-e29b-41d4-a716-446655440021"}], "name": "Diagnostics"}, "type": "experiment-metric-groups"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/experimentation
  Scenario: Create experiment metric group returns "Conflict" response
    Given new "CreateExperimentMetricGroup" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"metrics": [{"metric_id": "550e8400-e29b-41d4-a716-446655440021"}], "name": "Diagnostics"}, "type": "experiment-metric-groups"}}
    When the request is sent
    Then the response status is 409 Conflict

  @team:ddoghq/experimentation
  Scenario: Create experiment metric group returns "Created" response
    Given new "CreateExperimentMetricGroup" request
    And there is a valid "experiment_metric" in the system
    And there is a valid "experiment" in the system
    And request contains "experiment_id" parameter from "experiment.data.id"
    And body with value {"data": {"type": "experiment-metric-groups", "attributes": {"name": "ex-{{ unique_hash }}", "metrics": [{"metric_id": "{{ experiment_metric.data.id }}"}]}}}
    When the request is sent
    Then the response status is 201 Created
    And the response "data.attributes.metrics" has length 1

  @generated @skip @team:ddoghq/experimentation
  Scenario: Create experiment metric group returns "Not Found" response
    Given new "CreateExperimentMetricGroup" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"metrics": [{"metric_id": "550e8400-e29b-41d4-a716-446655440021"}], "name": "Diagnostics"}, "type": "experiment-metric-groups"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/experimentation
  Scenario: Create experiment metric group returns "Request body sent with a media type other than application/json or application/vnd.api+json." response
    Given new "CreateExperimentMetricGroup" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"metrics": [{"metric_id": "550e8400-e29b-41d4-a716-446655440021"}], "name": "Diagnostics"}, "type": "experiment-metric-groups"}}
    When the request is sent
    Then the response status is 415 Request body sent with a media type other than application/json or application/vnd.api+json.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Create experiment protocol returns "A protocol with this name already exists." response
    Given new "CreateExperimentProtocol" request
    And body with value {"data": {"attributes": {"description": null, "migration_metadata": null, "name": "Checkout conversion"}, "type": "protocols"}}
    When the request is sent
    Then the response status is 409 A protocol with this name already exists.

  @team:ddoghq/experimentation
  Scenario: Create experiment protocol returns "Created" response
    Given new "CreateExperimentProtocol" request
    And body with value {"data": {"type": "protocols", "attributes": {"name": "ex-protocol-{{ unique_hash }}", "description": "Protocol created by the API test."}}}
    When the request is sent
    Then the response status is 201 Created
    And the response "data.attributes.status" is equal to "DRAFT"
    And the response "data.attributes.experiment_count" is equal to 0
    And the response "data.attributes" has field "created_at"
    And the response "data.attributes" does not have field "archived_at"

  @generated @skip @team:ddoghq/experimentation
  Scenario: Create experiment protocol returns "Invalid request or protocol settings." response
    Given new "CreateExperimentProtocol" request
    And body with value {"data": {"attributes": {"description": null, "migration_metadata": null, "name": "Checkout conversion"}, "type": "protocols"}}
    When the request is sent
    Then the response status is 400 Invalid request or protocol settings.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Create experiment protocol returns "Unsupported request content type." response
    Given new "CreateExperimentProtocol" request
    And body with value {"data": {"attributes": {"description": null, "migration_metadata": null, "name": "Checkout conversion"}, "type": "protocols"}}
    When the request is sent
    Then the response status is 415 Unsupported request content type.

  @team:ddoghq/experimentation
  Scenario: Create experiment returns "Created" response
    Given new "CreateExperiment" request
    And body with value {"data": {"type": "experiments", "attributes": {"name": "ex-{{ unique_hash }}"}}}
    When the request is sent
    Then the response status is 201 Created
    And the response "data.attributes.experiment_type" is equal to "STANDARD"

  @generated @skip @team:ddoghq/experimentation
  Scenario: Create experiment returns "Invalid request body: missing required field, malformed variants or decision_metrics, or an unresolvable analysis configuration." response
    Given new "CreateExperiment" request
    And body with value {"data": {"attributes": {"assignments_end_date": "2026-08-15T00:00:00Z", "assignments_start_date": "2026-08-01T00:00:00Z", "datadog_flag_configuration": {"entry_point": null, "environment_id": "550e8400-e29b-41d4-a716-446655440005", "feature_flag_id": "550e8400-e29b-41d4-a716-446655440004", "targeting_rules": []}, "decision_metrics": [{"is_primary": true, "metric_id": "b1a2c3d4-0000-0000-0000-000000000000"}], "events_end_date": "2026-08-22T00:00:00Z", "events_start_date": "2026-08-01T00:00:00Z", "name": "Checkout button test", "structured_metadata": [{"enum_values": ["beta"], "field_key": "launch_stage"}, {"field_key": "notes", "freetext_value": "Checkout redesign"}], "subject_type_id": "c2b3d4e5-0000-0000-0000-000000000000", "traffic_exposure": {"fraction": 1, "mode": "STATIC"}, "variants": [{"feature_flag_variant_id": "550e8400-e29b-41d4-a716-446655440010", "is_active": true, "is_control": true, "key": "control", "weight": 50}, {"feature_flag_variant_id": "550e8400-e29b-41d4-a716-446655440011", "is_active": true, "is_control": false, "key": "treatment", "weight": 50}]}, "type": "experiments"}}
    When the request is sent
    Then the response status is 400 Invalid request body: missing required field, malformed variants or decision_metrics, or an unresolvable analysis configuration.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Create experiment returns "Request body sent with a media type other than application/json or application/vnd.api+json." response
    Given new "CreateExperiment" request
    And body with value {"data": {"attributes": {"assignments_end_date": "2026-08-15T00:00:00Z", "assignments_start_date": "2026-08-01T00:00:00Z", "datadog_flag_configuration": {"entry_point": null, "environment_id": "550e8400-e29b-41d4-a716-446655440005", "feature_flag_id": "550e8400-e29b-41d4-a716-446655440004", "targeting_rules": []}, "decision_metrics": [{"is_primary": true, "metric_id": "b1a2c3d4-0000-0000-0000-000000000000"}], "events_end_date": "2026-08-22T00:00:00Z", "events_start_date": "2026-08-01T00:00:00Z", "name": "Checkout button test", "structured_metadata": [{"enum_values": ["beta"], "field_key": "launch_stage"}, {"field_key": "notes", "freetext_value": "Checkout redesign"}], "subject_type_id": "c2b3d4e5-0000-0000-0000-000000000000", "traffic_exposure": {"fraction": 1, "mode": "STATIC"}, "variants": [{"feature_flag_variant_id": "550e8400-e29b-41d4-a716-446655440010", "is_active": true, "is_control": true, "key": "control", "weight": 50}, {"feature_flag_variant_id": "550e8400-e29b-41d4-a716-446655440011", "is_active": true, "is_control": false, "key": "treatment", "weight": 50}]}, "type": "experiments"}}
    When the request is sent
    Then the response status is 415 Request body sent with a media type other than application/json or application/vnd.api+json.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Create experiment returns "The requested configuration is incompatible with the experiment (code: unsupported_configuration)." response
    Given new "CreateExperiment" request
    And body with value {"data": {"attributes": {"assignments_end_date": "2026-08-15T00:00:00Z", "assignments_start_date": "2026-08-01T00:00:00Z", "datadog_flag_configuration": {"entry_point": null, "environment_id": "550e8400-e29b-41d4-a716-446655440005", "feature_flag_id": "550e8400-e29b-41d4-a716-446655440004", "targeting_rules": []}, "decision_metrics": [{"is_primary": true, "metric_id": "b1a2c3d4-0000-0000-0000-000000000000"}], "events_end_date": "2026-08-22T00:00:00Z", "events_start_date": "2026-08-01T00:00:00Z", "name": "Checkout button test", "structured_metadata": [{"enum_values": ["beta"], "field_key": "launch_stage"}, {"field_key": "notes", "freetext_value": "Checkout redesign"}], "subject_type_id": "c2b3d4e5-0000-0000-0000-000000000000", "traffic_exposure": {"fraction": 1, "mode": "STATIC"}, "variants": [{"feature_flag_variant_id": "550e8400-e29b-41d4-a716-446655440010", "is_active": true, "is_control": true, "key": "control", "weight": 50}, {"feature_flag_variant_id": "550e8400-e29b-41d4-a716-446655440011", "is_active": true, "is_control": false, "key": "treatment", "weight": 50}]}, "type": "experiments"}}
    When the request is sent
    Then the response status is 409 The requested configuration is incompatible with the experiment (code: unsupported_configuration).

  @generated @skip @team:ddoghq/experimentation
  Scenario: Create experiment returns "The supplied protocol is a draft or archived protocol and cannot be applied to a new experiment." response
    Given new "CreateExperiment" request
    And body with value {"data": {"attributes": {"assignments_end_date": "2026-08-15T00:00:00Z", "assignments_start_date": "2026-08-01T00:00:00Z", "datadog_flag_configuration": {"entry_point": null, "environment_id": "550e8400-e29b-41d4-a716-446655440005", "feature_flag_id": "550e8400-e29b-41d4-a716-446655440004", "targeting_rules": []}, "decision_metrics": [{"is_primary": true, "metric_id": "b1a2c3d4-0000-0000-0000-000000000000"}], "events_end_date": "2026-08-22T00:00:00Z", "events_start_date": "2026-08-01T00:00:00Z", "name": "Checkout button test", "structured_metadata": [{"enum_values": ["beta"], "field_key": "launch_stage"}, {"field_key": "notes", "freetext_value": "Checkout redesign"}], "subject_type_id": "c2b3d4e5-0000-0000-0000-000000000000", "traffic_exposure": {"fraction": 1, "mode": "STATIC"}, "variants": [{"feature_flag_variant_id": "550e8400-e29b-41d4-a716-446655440010", "is_active": true, "is_control": true, "key": "control", "weight": 50}, {"feature_flag_variant_id": "550e8400-e29b-41d4-a716-446655440011", "is_active": true, "is_control": false, "key": "treatment", "weight": 50}]}, "type": "experiments"}}
    When the request is sent
    Then the response status is 422 The supplied protocol is a draft or archived protocol and cannot be applied to a new experiment.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Create experiment returns "The supplied protocol_id does not identify a protocol in this organization." response
    Given new "CreateExperiment" request
    And body with value {"data": {"attributes": {"assignments_end_date": "2026-08-15T00:00:00Z", "assignments_start_date": "2026-08-01T00:00:00Z", "datadog_flag_configuration": {"entry_point": null, "environment_id": "550e8400-e29b-41d4-a716-446655440005", "feature_flag_id": "550e8400-e29b-41d4-a716-446655440004", "targeting_rules": []}, "decision_metrics": [{"is_primary": true, "metric_id": "b1a2c3d4-0000-0000-0000-000000000000"}], "events_end_date": "2026-08-22T00:00:00Z", "events_start_date": "2026-08-01T00:00:00Z", "name": "Checkout button test", "structured_metadata": [{"enum_values": ["beta"], "field_key": "launch_stage"}, {"field_key": "notes", "freetext_value": "Checkout redesign"}], "subject_type_id": "c2b3d4e5-0000-0000-0000-000000000000", "traffic_exposure": {"fraction": 1, "mode": "STATIC"}, "variants": [{"feature_flag_variant_id": "550e8400-e29b-41d4-a716-446655440010", "is_active": true, "is_control": true, "key": "control", "weight": 50}, {"feature_flag_variant_id": "550e8400-e29b-41d4-a716-446655440011", "is_active": true, "is_control": false, "key": "treatment", "weight": 50}]}, "type": "experiments"}}
    When the request is sent
    Then the response status is 404 The supplied protocol_id does not identify a protocol in this organization.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Create exposure SQL model returns "Created" response
    Given new "CreateExposureSQLModel" request
    And body with value {"data": {"attributes": {"date_partition_column": null, "experiment_column": "experiment_id", "name": "Exposure events", "properties": [{"column_name": "country", "column_type": "STRING", "description": null, "name": "country"}], "sql": "SELECT user_id, experiment_id, variant, exposed_at, country FROM analytics.exposures", "subject_types": [{"column_name": "user_id", "subject_type_id": "550e8400-e29b-41d4-a716-446655440010"}], "timestamp_column": "exposed_at", "variant_column": "variant"}, "type": "exposure-sql-models"}}
    When the request is sent
    Then the response status is 201 Created

  @generated @skip @team:ddoghq/experimentation
  Scenario: Create exposure SQL model returns "Malformed body, validation failure, or the SQL was rejected by the warehouse validator." response
    Given new "CreateExposureSQLModel" request
    And body with value {"data": {"attributes": {"date_partition_column": null, "experiment_column": "experiment_id", "name": "Exposure events", "properties": [{"column_name": "country", "column_type": "STRING", "description": null, "name": "country"}], "sql": "SELECT user_id, experiment_id, variant, exposed_at, country FROM analytics.exposures", "subject_types": [{"column_name": "user_id", "subject_type_id": "550e8400-e29b-41d4-a716-446655440010"}], "timestamp_column": "exposed_at", "variant_column": "variant"}, "type": "exposure-sql-models"}}
    When the request is sent
    Then the response status is 400 Malformed body, validation failure, or the SQL was rejected by the warehouse validator.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Create exposure SQL model returns "Request body sent with a media type other than application/json or application/vnd.api+json." response
    Given new "CreateExposureSQLModel" request
    And body with value {"data": {"attributes": {"date_partition_column": null, "experiment_column": "experiment_id", "name": "Exposure events", "properties": [{"column_name": "country", "column_type": "STRING", "description": null, "name": "country"}], "sql": "SELECT user_id, experiment_id, variant, exposed_at, country FROM analytics.exposures", "subject_types": [{"column_name": "user_id", "subject_type_id": "550e8400-e29b-41d4-a716-446655440010"}], "timestamp_column": "exposed_at", "variant_column": "variant"}, "type": "exposure-sql-models"}}
    When the request is sent
    Then the response status is 415 Request body sent with a media type other than application/json or application/vnd.api+json.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Create exposure SQL model returns "The write collided with an existing record for the organization." response
    Given new "CreateExposureSQLModel" request
    And body with value {"data": {"attributes": {"date_partition_column": null, "experiment_column": "experiment_id", "name": "Exposure events", "properties": [{"column_name": "country", "column_type": "STRING", "description": null, "name": "country"}], "sql": "SELECT user_id, experiment_id, variant, exposed_at, country FROM analytics.exposures", "subject_types": [{"column_name": "user_id", "subject_type_id": "550e8400-e29b-41d4-a716-446655440010"}], "timestamp_column": "exposed_at", "variant_column": "variant"}, "type": "exposure-sql-models"}}
    When the request is sent
    Then the response status is 409 The write collided with an existing record for the organization.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Create metric SQL model returns "Another metric SQL model in this organization already uses one of these values." response
    Given new "CreateMetricSQLModel" request
    And body with value {"data": {"attributes": {"date_partition_column": null, "description": null, "measures": [{"column_name": "revenue", "column_type": "FLOAT", "description": null, "name": null}], "name": "Order facts", "properties": [{"column_name": "item_type", "column_type": "STRING", "description": null, "name": "item_type"}], "sql": "SELECT user_id, order_id, item_type, revenue, created_at FROM analytics.orders", "subject_types": [{"column_name": "user_id", "subject_type_id": "550e8400-e29b-41d4-a716-446655440010"}], "timestamp_column": "created_at"}, "type": "metric-sql-models"}}
    When the request is sent
    Then the response status is 409 Another metric SQL model in this organization already uses one of these values.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Create metric SQL model returns "Created" response
    Given new "CreateMetricSQLModel" request
    And body with value {"data": {"attributes": {"date_partition_column": null, "description": null, "measures": [{"column_name": "revenue", "column_type": "FLOAT", "description": null, "name": null}], "name": "Order facts", "properties": [{"column_name": "item_type", "column_type": "STRING", "description": null, "name": "item_type"}], "sql": "SELECT user_id, order_id, item_type, revenue, created_at FROM analytics.orders", "subject_types": [{"column_name": "user_id", "subject_type_id": "550e8400-e29b-41d4-a716-446655440010"}], "timestamp_column": "created_at"}, "type": "metric-sql-models"}}
    When the request is sent
    Then the response status is 201 Created

  @generated @skip @team:ddoghq/experimentation
  Scenario: Create metric SQL model returns "Malformed body, validation failure, the SQL was rejected by the warehouse validator, or the organization has no warehouse connection." response
    Given new "CreateMetricSQLModel" request
    And body with value {"data": {"attributes": {"date_partition_column": null, "description": null, "measures": [{"column_name": "revenue", "column_type": "FLOAT", "description": null, "name": null}], "name": "Order facts", "properties": [{"column_name": "item_type", "column_type": "STRING", "description": null, "name": "item_type"}], "sql": "SELECT user_id, order_id, item_type, revenue, created_at FROM analytics.orders", "subject_types": [{"column_name": "user_id", "subject_type_id": "550e8400-e29b-41d4-a716-446655440010"}], "timestamp_column": "created_at"}, "type": "metric-sql-models"}}
    When the request is sent
    Then the response status is 400 Malformed body, validation failure, the SQL was rejected by the warehouse validator, or the organization has no warehouse connection.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Create metric collection returns "Bad Request" response
    Given new "CreateMetricCollection" request
    And body with value {"data": {"attributes": {"name": "Activation"}, "type": "metric-collections"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/experimentation
  Scenario: Create metric collection returns "Conflict" response
    Given new "CreateMetricCollection" request
    And body with value {"data": {"attributes": {"name": "Activation"}, "type": "metric-collections"}}
    When the request is sent
    Then the response status is 409 Conflict

  @team:ddoghq/experimentation
  Scenario: Create metric collection returns "Created" response
    Given new "CreateMetricCollection" request
    And body with value {"data": {"type": "metric-collections", "attributes": {"name": "ex-{{ unique_hash }}"}}}
    When the request is sent
    Then the response status is 201 Created

  @generated @skip @team:ddoghq/experimentation
  Scenario: Create metric collection returns "Request body sent with a media type other than application/json or application/vnd.api+json." response
    Given new "CreateMetricCollection" request
    And body with value {"data": {"attributes": {"name": "Activation"}, "type": "metric-collections"}}
    When the request is sent
    Then the response status is 415 Request body sent with a media type other than application/json or application/vnd.api+json.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Create metric returns "Another metric in this organization already uses one of these values." response
    Given new "CreateMetric" request
    And body with value {"data": {"attributes": {"data_source_type": "CUSTOMER_WAREHOUSE", "description": null, "desired_change": "METRIC_INCREASES", "format_as_percent": true, "guardrail_cutoff_threshold": null, "name": "Checkout conversion", "numerator_aggregation": {"operation": "sum", "property_filters": [[{"operation": "IS", "property_id": "550e8400-e29b-41d4-a716-446655440023", "values": ["US"]}]], "timeframe_start_value": 0, "warehouse_metric_measure": {"id": "550e8400-e29b-41d4-a716-446655440021"}}}, "type": "metrics"}}
    When the request is sent
    Then the response status is 409 Another metric in this organization already uses one of these values.

  @team:ddoghq/experimentation
  Scenario: Create metric returns "Created" response
    Given new "CreateMetric" request
    And body with value {"data": {"type": "metrics", "attributes": {"name": "ex-{{ unique_hash }}", "data_source_type": "DATADOG", "desired_change": "METRIC_INCREASES", "numerator_aggregation": {"operation": "sum", "datadog_metric_measure": {"name": "ex-{{ unique_hash }} view duration", "source_type": "PRODUCT_ANALYTICS", "source_subtype": "RUM_VIEWS", "column_type": "double", "column_name": "@view.time_spent"}}}}}
    When the request is sent
    Then the response status is 201 Created
    And the response "data.attributes.metric_type" is equal to "SIMPLE"

  @generated @skip @team:ddoghq/experimentation
  Scenario: Create metric returns "Malformed body, validation failure, or an aggregation that does not match metric_type." response
    Given new "CreateMetric" request
    And body with value {"data": {"attributes": {"data_source_type": "CUSTOMER_WAREHOUSE", "description": null, "desired_change": "METRIC_INCREASES", "format_as_percent": true, "guardrail_cutoff_threshold": null, "name": "Checkout conversion", "numerator_aggregation": {"operation": "sum", "property_filters": [[{"operation": "IS", "property_id": "550e8400-e29b-41d4-a716-446655440023", "values": ["US"]}]], "timeframe_start_value": 0, "warehouse_metric_measure": {"id": "550e8400-e29b-41d4-a716-446655440021"}}}, "type": "metrics"}}
    When the request is sent
    Then the response status is 400 Malformed body, validation failure, or an aggregation that does not match metric_type.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Create metric returns "Request body sent with a media type other than application/json or application/vnd.api+json." response
    Given new "CreateMetric" request
    And body with value {"data": {"attributes": {"data_source_type": "CUSTOMER_WAREHOUSE", "description": null, "desired_change": "METRIC_INCREASES", "format_as_percent": true, "guardrail_cutoff_threshold": null, "name": "Checkout conversion", "numerator_aggregation": {"operation": "sum", "property_filters": [[{"operation": "IS", "property_id": "550e8400-e29b-41d4-a716-446655440023", "values": ["US"]}]], "timeframe_start_value": 0, "warehouse_metric_measure": {"id": "550e8400-e29b-41d4-a716-446655440021"}}}, "type": "metrics"}}
    When the request is sent
    Then the response status is 415 Request body sent with a media type other than application/json or application/vnd.api+json.

  @team:ddoghq/experimentation
  Scenario: Create subject type returns "Created" response
    Given new "CreateSubjectType" request
    And body with value {"data": {"type": "subject-types", "attributes": {"name": "ex-{{ unique_hash }}", "product_analytics_attribute": "@account.id", "warehouse_column_names": ["account_id"]}}}
    When the request is sent
    Then the response status is 201 Created

  @generated @skip @team:ddoghq/experimentation
  Scenario: Create subject type returns "Malformed body, or validation failure on name, product_analytics_attribute, or warehouse_column_names." response
    Given new "CreateSubjectType" request
    And body with value {"data": {"attributes": {"name": "User", "product_analytics_attribute": "@usr.id", "warehouse_column_names": ["user_id", "customer_id"]}, "type": "subject-types"}}
    When the request is sent
    Then the response status is 400 Malformed body, or validation failure on name, product_analytics_attribute, or warehouse_column_names.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Delete a holdout returns "Malformed holdout ID (not a valid UUID)." response
    Given new "DeleteHoldout" request
    And request contains "holdout_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Malformed holdout ID (not a valid UUID).

  @generated @skip @team:ddoghq/experimentation
  Scenario: Delete a holdout returns "No holdout with this ID exists for the organization." response
    Given new "DeleteHoldout" request
    And request contains "holdout_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 No holdout with this ID exists for the organization.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Delete a holdout returns "The holdout cannot be deleted due to active traffic, dependency, or approval guards." response
    Given new "DeleteHoldout" request
    And request contains "holdout_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 409 The holdout cannot be deleted due to active traffic, dependency, or approval guards.

  @team:ddoghq/experimentation
  Scenario: Delete a holdout returns "The holdout was deleted." response
    Given there is a valid "experiment_subject_type" in the system
    And there is a valid "experiment_metric" in the system
    And there is a valid "holdout" in the system
    And new "DeleteHoldout" request
    And request contains "holdout_id" parameter from "holdout.data.id"
    When the request is sent
    Then the response status is 204 The holdout was deleted.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Delete bandit returns "Malformed bandit ID (not a valid UUID)." response
    Given operation "DeleteBandit" enabled
    And new "DeleteBandit" request
    And request contains "bandit_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Malformed bandit ID (not a valid UUID).

  @generated @skip @team:ddoghq/experimentation
  Scenario: Delete bandit returns "No bandit with this ID exists for the organization." response
    Given operation "DeleteBandit" enabled
    And new "DeleteBandit" request
    And request contains "bandit_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 No bandit with this ID exists for the organization.

  @team:ddoghq/experimentation
  Scenario: Delete bandit returns "The bandit was deleted." response
    Given operation "DeleteBandit" enabled
    And operation "CreateBandit" enabled
    And there is a valid "feature_flag" in the system
    And there is a valid "environment" in the system
    And there is a valid "bandit" in the system
    And new "DeleteBandit" request
    And request contains "bandit_id" parameter from "bandit.data.id"
    When the request is sent
    Then the response status is 204 The bandit was deleted.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Delete bandit returns "The bandit's rule is live on a flag environment that requires approvals, a pending change request touches the flag's targeting rules, the flag is archived, or the bandit moved to another flag during the delete. Nothing was deleted." response
    Given operation "DeleteBandit" enabled
    And new "DeleteBandit" request
    And request contains "bandit_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 409 The bandit's rule is live on a flag environment that requires approvals, a pending change request touches the flag's targeting rules, the flag is archived, or the bandit moved to another flag during the delete. Nothing was deleted.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Delete experiment metric group returns "Bad Request" response
    Given new "DeleteExperimentMetricGroup" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    And request contains "metric_group_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/experimentation
  Scenario: Delete experiment metric group returns "Conflict" response
    Given new "DeleteExperimentMetricGroup" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    And request contains "metric_group_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 409 Conflict

  @team:ddoghq/experimentation
  Scenario: Delete experiment metric group returns "No Content" response
    Given new "DeleteExperimentMetricGroup" request
    And there is a valid "experiment_metric" in the system
    And there is a valid "experiment" in the system
    And there is a valid "experiment_metric_group" in the system
    And request contains "experiment_id" parameter from "experiment.data.id"
    And request contains "metric_group_id" parameter from "experiment_metric_group.data.id"
    When the request is sent
    Then the response status is 204 No Content

  @generated @skip @team:ddoghq/experimentation
  Scenario: Delete experiment metric group returns "Not Found" response
    Given new "DeleteExperimentMetricGroup" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    And request contains "metric_group_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/experimentation
  Scenario: Delete experiment protocol returns "Invalid request or protocol settings." response
    Given new "DeleteExperimentProtocol" request
    And request contains "protocol_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Invalid request or protocol settings.

  @team:ddoghq/experimentation
  Scenario: Delete experiment protocol returns "No Content" response
    Given new "DeleteExperimentProtocol" request
    And there is a valid "experiment_protocol" in the system
    And request contains "protocol_id" parameter from "experiment_protocol.data.id"
    And request contains "expected_updated_at" parameter from "experiment_protocol.data.attributes.updated_at"
    When the request is sent
    Then the response status is 204 No Content

  @generated @skip @team:ddoghq/experimentation
  Scenario: Delete experiment protocol returns "No protocol with this ID exists in the organization." response
    Given new "DeleteExperimentProtocol" request
    And request contains "protocol_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 No protocol with this ID exists in the organization.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Delete experiment protocol returns "The protocol has linked experiments or expected_updated_at is stale." response
    Given new "DeleteExperimentProtocol" request
    And request contains "protocol_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 409 The protocol has linked experiments or expected_updated_at is stale.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Delete experiment returns "Malformed experiment ID (not a valid UUID)." response
    Given new "DeleteExperiment" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Malformed experiment ID (not a valid UUID).

  @team:ddoghq/experimentation
  Scenario: Delete experiment returns "No Content" response
    Given new "DeleteExperiment" request
    And there is a valid "experiment" in the system
    And request contains "experiment_id" parameter from "experiment.data.id"
    When the request is sent
    Then the response status is 204 No Content

  @generated @skip @team:ddoghq/experimentation
  Scenario: Delete experiment returns "No experiment with this ID exists for the organization." response
    Given new "DeleteExperiment" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 No experiment with this ID exists for the organization.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Delete experiment returns "The experiment has a published allocation on an archived flag, must be retained for selective holdout analysis, or its linked allocations changed during authorization. Nothing was deleted." response
    Given new "DeleteExperiment" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 409 The experiment has a published allocation on an archived flag, must be retained for selective holdout analysis, or its linked allocations changed during authorization. Nothing was deleted.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Delete experiment returns "The experiment was deleted." response
    Given new "DeleteExperiment" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 204 The experiment was deleted.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Delete metric collection returns "Bad Request" response
    Given new "DeleteMetricCollection" request
    And request contains "metric_collection_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/experimentation
  Scenario: Delete metric collection returns "No Content" response
    Given new "DeleteMetricCollection" request
    And there is a valid "experiment_metric_collection" in the system
    And request contains "metric_collection_id" parameter from "experiment_metric_collection.data.id"
    When the request is sent
    Then the response status is 204 No Content

  @generated @skip @team:ddoghq/experimentation
  Scenario: Delete metric collection returns "Not Found" response
    Given new "DeleteMetricCollection" request
    And request contains "metric_collection_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/experimentation
  Scenario: Delete metric returns "Malformed metric ID (not a valid UUID)." response
    Given new "DeleteMetric" request
    And request contains "metric_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Malformed metric ID (not a valid UUID).

  @generated @skip @team:ddoghq/experimentation
  Scenario: Delete metric returns "No metric with this ID exists for the organization." response
    Given new "DeleteMetric" request
    And request contains "metric_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 No metric with this ID exists for the organization.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Delete metric returns "The metric is imported, certified, managed by metric sync, or still referenced by one or more experiments and cannot be deleted." response
    Given new "DeleteMetric" request
    And request contains "metric_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 409 The metric is imported, certified, managed by metric sync, or still referenced by one or more experiments and cannot be deleted.

  @team:ddoghq/experimentation
  Scenario: Delete metric returns "The metric was deleted." response
    Given new "DeleteMetric" request
    And there is a valid "experiment_metric" in the system
    And request contains "metric_id" parameter from "experiment_metric.data.id"
    When the request is sent
    Then the response status is 204 The metric was deleted.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Delete subject type returns "Either this subject type is the organization's default, or experiments, exposure SQL models, metric SQL models or protocols still reference it. When something references it, meta.blockers names them (capped per kind, with truncated set when more exist)." response
    Given new "DeleteSubjectType" request
    And request contains "subject_type_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 409 Either this subject type is the organization's default, or experiments, exposure SQL models, metric SQL models or protocols still reference it. When something references it, meta.blockers names them (capped per kind, with truncated set when more exist).

  @generated @skip @team:ddoghq/experimentation
  Scenario: Delete subject type returns "Malformed subject type ID (not a valid UUID)." response
    Given new "DeleteSubjectType" request
    And request contains "subject_type_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Malformed subject type ID (not a valid UUID).

  @team:ddoghq/experimentation
  Scenario: Delete subject type returns "No Content" response
    Given new "DeleteSubjectType" request
    And there is a valid "experiment_subject_type" in the system
    And request contains "subject_type_id" parameter from "experiment_subject_type.data.id"
    When the request is sent
    Then the response status is 204 No Content

  @generated @skip @team:ddoghq/experimentation
  Scenario: Delete subject type returns "No subject type with this ID exists for the organization." response
    Given new "DeleteSubjectType" request
    And request contains "subject_type_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 No subject type with this ID exists for the organization.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Delete subject type returns "The subject type was deleted." response
    Given new "DeleteSubjectType" request
    And request contains "subject_type_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 204 The subject type was deleted.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Detach a holdout from an experiment returns "Invalid membership change or malformed ID. For a managed holdout on a started experiment, the detail is `Holdouts can only be added or removed from draft experiments.`" response
    Given new "DetachExperimentHoldout" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    And request contains "holdout_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Invalid membership change or malformed ID. For a managed holdout on a started experiment, the detail is `Holdouts can only be added or removed from draft experiments.`

  @generated @skip @team:ddoghq/experimentation
  Scenario: Detach a holdout from an experiment returns "The detach conflicts with the current experiment configuration." response
    Given new "DetachExperimentHoldout" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    And request contains "holdout_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 409 The detach conflicts with the current experiment configuration.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Detach a holdout from an experiment returns "The experiment, holdout, or named membership was not found." response
    Given new "DetachExperimentHoldout" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    And request contains "holdout_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 The experiment, holdout, or named membership was not found.

  @team:ddoghq/experimentation
  Scenario: Detach a holdout from an experiment returns "The holdout was detached." response
    Given there is a valid "feature_flag" in the system
    And there is a valid "environment" in the system
    And there is a valid "experiment_subject_type" in the system
    And there is a valid "experiment_metric" in the system
    And there is a valid "configured_experiment" in the system
    And there is a valid "holdout_with_experiment" in the system
    And new "DetachExperimentHoldout" request
    And request contains "experiment_id" parameter from "configured_experiment.data.id"
    And request contains "holdout_id" parameter from "holdout_with_experiment.data.id"
    When the request is sent
    Then the response status is 204 The holdout was detached.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Get a holdout returns "Malformed holdout ID or invalid `include` parameter." response
    Given new "GetHoldout" request
    And request contains "holdout_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Malformed holdout ID or invalid `include` parameter.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Get a holdout returns "No holdout with this ID exists for the organization." response
    Given new "GetHoldout" request
    And request contains "holdout_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 No holdout with this ID exists for the organization.

  @team:ddoghq/experimentation
  Scenario: Get a holdout returns "OK" response
    Given there is a valid "experiment_subject_type" in the system
    And there is a valid "experiment_metric" in the system
    And there is a valid "holdout" in the system
    And new "GetHoldout" request
    And request contains "holdout_id" parameter from "holdout.data.id"
    And request contains "include" parameter with value "configuration"
    When the request is sent
    Then the response status is 200 OK
    And the response "data.id" has the same value as "holdout.data.id"
    And the response "data.attributes.uses_datadog_feature_flags" is equal to true
    And the response "data.attributes" has field "configuration"

  @generated @skip @team:ddoghq/experimentation
  Scenario: Get a holdout returns "The primary analysis is unavailable or its decision group has bindings without a primary metric." response
    Given new "GetHoldout" request
    And request contains "holdout_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 409 The primary analysis is unavailable or its decision group has bindings without a primary metric.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Get bandit results returns "Malformed bandit ID (not a valid UUID), or filter[from] or filter[to] isn't an RFC3339 timestamp, or filter[from] isn't before filter[to]." response
    Given operation "GetBanditResults" enabled
    And new "GetBanditResults" request
    And request contains "bandit_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Malformed bandit ID (not a valid UUID), or filter[from] or filter[to] isn't an RFC3339 timestamp, or filter[from] isn't before filter[to].

  @team:ddoghq/experimentation
  Scenario: Get bandit results returns "No bandit with this ID exists for the organization." response
    Given operation "GetBanditResults" enabled
    And new "GetBanditResults" request
    And request contains "bandit_id" parameter with value "00000000-0000-4000-8000-000000000000"
    When the request is sent
    Then the response status is 404 No bandit with this ID exists for the organization.

  @team:ddoghq/experimentation
  Scenario: Get bandit results returns "OK" response
    Given operation "GetBanditResults" enabled
    And operation "CreateBandit" enabled
    And there is a valid "feature_flag" in the system
    And there is a valid "environment" in the system
    And there is a valid "bandit" in the system
    And new "GetBanditResults" request
    And request contains "bandit_id" parameter from "bandit.data.id"
    When the request is sent
    Then the response status is 200 OK
    And the response "data.attributes.state" is equal to "WAITING_FOR_FIRST_REFRESH"

  @generated @skip @team:ddoghq/experimentation
  Scenario: Get bandit returns "Malformed bandit ID (not a valid UUID)." response
    Given operation "GetBandit" enabled
    And new "GetBandit" request
    And request contains "bandit_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Malformed bandit ID (not a valid UUID).

  @team:ddoghq/experimentation
  Scenario: Get bandit returns "No bandit with this ID exists for the organization." response
    Given operation "GetBandit" enabled
    And new "GetBandit" request
    And request contains "bandit_id" parameter with value "00000000-0000-4000-8000-000000000000"
    When the request is sent
    Then the response status is 404 No bandit with this ID exists for the organization.

  @team:ddoghq/experimentation
  Scenario: Get bandit returns "OK" response
    Given operation "GetBandit" enabled
    And operation "CreateBandit" enabled
    And there is a valid "feature_flag" in the system
    And there is a valid "environment" in the system
    And there is a valid "bandit" in the system
    And new "GetBandit" request
    And request contains "bandit_id" parameter from "bandit.data.id"
    When the request is sent
    Then the response status is 200 OK
    And the response "data.attributes.status" is equal to "DRAFT"

  @generated @skip @team:ddoghq/experimentation
  Scenario: Get bandit traffic summary returns "Malformed bandit ID (not a valid UUID), or filter[from] or filter[to] isn't an RFC3339 timestamp, or filter[from] isn't before filter[to]." response
    Given operation "GetBanditTrafficSummary" enabled
    And new "GetBanditTrafficSummary" request
    And request contains "bandit_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Malformed bandit ID (not a valid UUID), or filter[from] or filter[to] isn't an RFC3339 timestamp, or filter[from] isn't before filter[to].

  @team:ddoghq/experimentation
  Scenario: Get bandit traffic summary returns "No bandit with this ID exists for the organization." response
    Given operation "GetBanditTrafficSummary" enabled
    And new "GetBanditTrafficSummary" request
    And request contains "bandit_id" parameter with value "00000000-0000-4000-8000-000000000000"
    When the request is sent
    Then the response status is 404 No bandit with this ID exists for the organization.

  @team:ddoghq/experimentation
  Scenario: Get bandit traffic summary returns "OK" response
    Given operation "GetBanditTrafficSummary" enabled
    And operation "CreateBandit" enabled
    And there is a valid "feature_flag" in the system
    And there is a valid "environment" in the system
    And there is a valid "bandit" in the system
    And new "GetBanditTrafficSummary" request
    And request contains "bandit_id" parameter from "bandit.data.id"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/experimentation
  Scenario: Get experiment analysis plan returns "Malformed experiment ID." response
    Given new "GetExperimentAnalysisPlan" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Malformed experiment ID.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Get experiment analysis plan returns "Not Found" response
    Given new "GetExperimentAnalysisPlan" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/experimentation
  Scenario: Get experiment analysis plan returns "OK" response
    Given new "GetExperimentAnalysisPlan" request
    And there is a valid "experiment" in the system
    And request contains "experiment_id" parameter from "experiment.data.id"
    When the request is sent
    Then the response status is 200 OK
    And the response "data.id" has the same value as "experiment.data.id"
    And the response "data.type" is equal to "analysis-plans"

  @generated @skip @team:ddoghq/experimentation
  Scenario: Get experiment diagnostics returns "Malformed experiment ID (not a valid UUID)." response
    Given new "GetExperimentDiagnostics" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Malformed experiment ID (not a valid UUID).

  @generated @skip @team:ddoghq/experimentation
  Scenario: Get experiment diagnostics returns "No experiment with this ID exists for the organization. Lifecycle statuses in a successful response explain whether analysis has started, is running, or completed without diagnostics." response
    Given new "GetExperimentDiagnostics" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 No experiment with this ID exists for the organization. Lifecycle statuses in a successful response explain whether analysis has started, is running, or completed without diagnostics.

  @team:ddoghq/experimentation
  Scenario: Get experiment diagnostics returns "OK" response
    Given new "GetExperimentDiagnostics" request
    And there is a valid "experiment" in the system
    And request contains "experiment_id" parameter from "experiment.data.id"
    When the request is sent
    Then the response status is 200 OK
    And the response "data.attributes.state" is equal to "NOT_STARTED"
    And the response "data.attributes.diagnostics" has length 0

  @generated @skip @team:ddoghq/experimentation
  Scenario: Get experiment protocol returns "Bad Request" response
    Given new "GetExperimentProtocol" request
    And request contains "protocol_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/experimentation
  Scenario: Get experiment protocol returns "Not Found" response
    Given new "GetExperimentProtocol" request
    And request contains "protocol_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/experimentation
  Scenario: Get experiment protocol returns "OK" response
    Given new "GetExperimentProtocol" request
    And there is a valid "experiment_protocol" in the system
    And request contains "protocol_id" parameter from "experiment_protocol.data.id"
    When the request is sent
    Then the response status is 200 OK
    And the response "data.id" has the same value as "experiment_protocol.data.id"
    And the response "data.attributes.status" is equal to "DRAFT"

  @generated @skip @team:ddoghq/experimentation
  Scenario: Get experiment results returns "Malformed experiment ID (not a valid UUID), or the experiment is not configured for analysis." response
    Given new "GetExperimentResults" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Malformed experiment ID (not a valid UUID), or the experiment is not configured for analysis.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Get experiment results returns "No experiment with this ID exists, or results are not available for it yet." response
    Given new "GetExperimentResults" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 No experiment with this ID exists, or results are not available for it yet.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Get experiment results returns "OK" response
    Given new "GetExperimentResults" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/experimentation
  Scenario: Get experiment results returns "The experiment's metrics are incompatible with analysis." response
    Given new "GetExperimentResults" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 409 The experiment's metrics are incompatible with analysis.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Get experiment returns "Malformed experiment ID (not a valid UUID)." response
    Given new "GetExperiment" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Malformed experiment ID (not a valid UUID).

  @generated @skip @team:ddoghq/experimentation
  Scenario: Get experiment returns "No experiment with this ID exists for the organization." response
    Given new "GetExperiment" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 No experiment with this ID exists for the organization.

  @team:ddoghq/experimentation
  Scenario: Get experiment returns "OK" response
    Given new "GetExperiment" request
    And there is a valid "experiment" in the system
    And request contains "experiment_id" parameter from "experiment.data.id"
    When the request is sent
    Then the response status is 200 OK
    And the response "data.attributes.experiment_type" is equal to "STANDARD"

  @generated @skip @team:ddoghq/experimentation
  Scenario: Get experiment returns "The stored assignment configuration cannot be represented losslessly by this API (unsupported_configuration)." response
    Given new "GetExperiment" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 409 The stored assignment configuration cannot be represented losslessly by this API (unsupported_configuration).

  @generated @skip @team:ddoghq/experimentation
  Scenario: Get experiment traffic summary returns "Malformed experiment ID (not a valid UUID), or the experiment is not configured for analysis." response
    Given new "GetExperimentTrafficSummary" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Malformed experiment ID (not a valid UUID), or the experiment is not configured for analysis.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Get experiment traffic summary returns "No experiment with this ID exists for the organization." response
    Given new "GetExperimentTrafficSummary" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 No experiment with this ID exists for the organization.

  @team:ddoghq/experimentation
  Scenario: Get experiment traffic summary returns "OK" response
    Given new "GetExperimentTrafficSummary" request
    And there is a valid "experiment" in the system
    And request contains "experiment_id" parameter from "experiment.data.id"
    When the request is sent
    Then the response status is 200 OK
    And the response "data.attributes.total_subjects" is equal to 0
    And the response "data.attributes.variants" has length 0

  @generated @skip @team:ddoghq/experimentation
  Scenario: Get experiment traffic summary returns "The experiment's metrics are incompatible with analysis." response
    Given new "GetExperimentTrafficSummary" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 409 The experiment's metrics are incompatible with analysis.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Get exposure SQL model returns "Malformed exposure SQL model ID (not a valid UUID), or unknown include value." response
    Given new "GetExposureSQLModel" request
    And request contains "exposure_sql_model_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Malformed exposure SQL model ID (not a valid UUID), or unknown include value.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Get exposure SQL model returns "No exposure SQL model with this ID exists for the organization." response
    Given new "GetExposureSQLModel" request
    And request contains "exposure_sql_model_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 No exposure SQL model with this ID exists for the organization.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Get exposure SQL model returns "OK" response
    Given new "GetExposureSQLModel" request
    And request contains "exposure_sql_model_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/experimentation
  Scenario: Get holdout analysis plan returns "Malformed holdout ID (not a valid UUID)." response
    Given new "GetHoldoutAnalysisPlan" request
    And request contains "holdout_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Malformed holdout ID (not a valid UUID).

  @generated @skip @team:ddoghq/experimentation
  Scenario: Get holdout analysis plan returns "No holdout with this ID exists for the organization." response
    Given new "GetHoldoutAnalysisPlan" request
    And request contains "holdout_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 No holdout with this ID exists for the organization.

  @team:ddoghq/experimentation
  Scenario: Get holdout analysis plan returns "OK" response
    Given there is a valid "experiment_subject_type" in the system
    And there is a valid "experiment_metric" in the system
    And there is a valid "holdout" in the system
    And new "GetHoldoutAnalysisPlan" request
    And request contains "holdout_id" parameter from "holdout.data.id"
    When the request is sent
    Then the response status is 200 OK
    And the response "data.id" has the same value as "holdout.data.id"
    And the response "data.type" is equal to "analysis-plans"

  @generated @skip @team:ddoghq/experimentation
  Scenario: Get holdout analysis plan returns "The primary analysis is unavailable." response
    Given new "GetHoldoutAnalysisPlan" request
    And request contains "holdout_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 409 The primary analysis is unavailable.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Get holdout results returns "Missing, repeated, or invalid `phase`, or a malformed holdout ID." response
    Given new "GetHoldoutResults" request
    And request contains "holdout_id" parameter from "REPLACE.ME"
    And request contains "phase" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Missing, repeated, or invalid `phase`, or a malformed holdout ID.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Get holdout results returns "OK" response
    Given new "GetHoldoutResults" request
    And request contains "holdout_id" parameter from "REPLACE.ME"
    And request contains "phase" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @team:ddoghq/experimentation
  Scenario: Get holdout results returns "The holdout does not exist or the requested phase has no successful results yet." response
    Given there is a valid "experiment_subject_type" in the system
    And there is a valid "experiment_metric" in the system
    And there is a valid "holdout" in the system
    And new "GetHoldoutResults" request
    And request contains "holdout_id" parameter from "holdout.data.id"
    And request contains "phase" parameter with value "primary"
    When the request is sent
    Then the response status is 404 The holdout does not exist or the requested phase has no successful results yet.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Get holdout results returns "The requested analysis phase is unavailable." response
    Given new "GetHoldoutResults" request
    And request contains "holdout_id" parameter from "REPLACE.ME"
    And request contains "phase" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 409 The requested analysis phase is unavailable.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Get metric SQL model returns "Malformed metric SQL model ID (not a valid UUID), or unknown include value." response
    Given new "GetMetricSQLModel" request
    And request contains "metric_sql_model_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Malformed metric SQL model ID (not a valid UUID), or unknown include value.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Get metric SQL model returns "No metric SQL model with this ID exists for the organization." response
    Given new "GetMetricSQLModel" request
    And request contains "metric_sql_model_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 No metric SQL model with this ID exists for the organization.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Get metric SQL model returns "OK" response
    Given new "GetMetricSQLModel" request
    And request contains "metric_sql_model_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/experimentation
  Scenario: Get metric collection returns "Bad Request" response
    Given new "GetMetricCollection" request
    And request contains "metric_collection_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/experimentation
  Scenario: Get metric collection returns "Not Found" response
    Given new "GetMetricCollection" request
    And request contains "metric_collection_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/experimentation
  Scenario: Get metric collection returns "OK" response
    Given new "GetMetricCollection" request
    And there is a valid "experiment_metric_collection" in the system
    And request contains "metric_collection_id" parameter from "experiment_metric_collection.data.id"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/experimentation
  Scenario: Get metric returns "Malformed metric ID (not a valid UUID)." response
    Given new "GetMetric" request
    And request contains "metric_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Malformed metric ID (not a valid UUID).

  @generated @skip @team:ddoghq/experimentation
  Scenario: Get metric returns "No metric with this ID exists for the organization." response
    Given new "GetMetric" request
    And request contains "metric_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 No metric with this ID exists for the organization.

  @team:ddoghq/experimentation
  Scenario: Get metric returns "OK" response
    Given new "GetMetric" request
    And there is a valid "experiment_metric" in the system
    And request contains "metric_id" parameter from "experiment_metric.data.id"
    When the request is sent
    Then the response status is 200 OK
    And the response "data.id" has the same value as "experiment_metric.data.id"
    And the response "data.attributes.metric_type" is equal to "SIMPLE"

  @generated @skip @team:ddoghq/experimentation
  Scenario: Get subject type returns "Malformed subject type ID (not a valid UUID), or an unsupported include value." response
    Given new "GetSubjectType" request
    And request contains "subject_type_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Malformed subject type ID (not a valid UUID), or an unsupported include value.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Get subject type returns "No subject type with this ID exists for the organization." response
    Given new "GetSubjectType" request
    And request contains "subject_type_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 No subject type with this ID exists for the organization.

  @team:ddoghq/experimentation
  Scenario: Get subject type returns "OK" response
    Given new "GetSubjectType" request
    And there is a valid "experiment_subject_type" in the system
    And request contains "subject_type_id" parameter from "experiment_subject_type.data.id"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/experimentation
  Scenario: List bandit policies returns "Malformed bandit ID (not a valid UUID), a sort other than `applied_at` or `-applied_at`, a malformed page parameter, `filter[from]` or `filter[to]` isn't an RFC 3339 time, or `filter[from]` isn't before `filter[to]`." response
    Given operation "ListBanditPolicies" enabled
    And new "ListBanditPolicies" request
    And request contains "bandit_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Malformed bandit ID (not a valid UUID), a sort other than `applied_at` or `-applied_at`, a malformed page parameter, `filter[from]` or `filter[to]` isn't an RFC 3339 time, or `filter[from]` isn't before `filter[to]`.

  @team:ddoghq/experimentation
  Scenario: List bandit policies returns "No bandit with this ID exists for the organization." response
    Given operation "ListBanditPolicies" enabled
    And new "ListBanditPolicies" request
    And request contains "bandit_id" parameter with value "00000000-0000-4000-8000-000000000000"
    When the request is sent
    Then the response status is 404 No bandit with this ID exists for the organization.

  @team:ddoghq/experimentation
  Scenario: List bandit policies returns "OK" response
    Given operation "ListBanditPolicies" enabled
    And operation "CreateBandit" enabled
    And there is a valid "feature_flag" in the system
    And there is a valid "environment" in the system
    And there is a valid "bandit" in the system
    And new "ListBanditPolicies" request
    And request contains "bandit_id" parameter from "bandit.data.id"
    When the request is sent
    Then the response status is 200 OK
    And the response "data" has length 0

  @generated @skip @team:ddoghq/experimentation
  Scenario: List bandits returns "Invalid query parameter: an unknown filter[status] or sort field, a filter[subject_type_id] that isn't a UUID, a filter[query] over 1024 characters, or a malformed page parameter." response
    Given operation "ListBandits" enabled
    And new "ListBandits" request
    When the request is sent
    Then the response status is 400 Invalid query parameter: an unknown filter[status] or sort field, a filter[subject_type_id] that isn't a UUID, a filter[query] over 1024 characters, or a malformed page parameter.

  @team:ddoghq/experimentation
  Scenario: List bandits returns "OK" response
    Given operation "ListBandits" enabled
    And new "ListBandits" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/experimentation
  Scenario: List experiment holdouts returns "Malformed experiment ID (not a valid UUID)." response
    Given new "ListExperimentHoldouts" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Malformed experiment ID (not a valid UUID).

  @generated @skip @team:ddoghq/experimentation
  Scenario: List experiment holdouts returns "No experiment with this ID exists for the organization." response
    Given new "ListExperimentHoldouts" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 No experiment with this ID exists for the organization.

  @team:ddoghq/experimentation
  Scenario: List experiment holdouts returns "OK" response
    Given new "ListExperimentHoldouts" request
    And there is a valid "experiment" in the system
    And request contains "experiment_id" parameter from "experiment.data.id"
    When the request is sent
    Then the response status is 200 OK
    And the response "data" has length 0

  @generated @skip @team:ddoghq/experimentation
  Scenario: List experiment metric groups returns "Malformed experiment ID." response
    Given new "ListExperimentMetricGroups" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Malformed experiment ID.

  @generated @skip @team:ddoghq/experimentation
  Scenario: List experiment metric groups returns "No experiment with this ID exists for the organization." response
    Given new "ListExperimentMetricGroups" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 No experiment with this ID exists for the organization.

  @team:ddoghq/experimentation
  Scenario: List experiment metric groups returns "OK" response
    Given new "ListExperimentMetricGroups" request
    And there is a valid "experiment" in the system
    And request contains "experiment_id" parameter from "experiment.data.id"
    When the request is sent
    Then the response status is 200 OK
    And the response "data" has length 0

  @generated @skip @team:ddoghq/experimentation
  Scenario: List experiment protocols returns "Bad Request" response
    Given new "ListExperimentProtocols" request
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/experimentation
  Scenario: List experiment protocols returns "OK" response
    Given new "ListExperimentProtocols" request
    And there is a valid "experiment_protocol" in the system
    And request contains "filter[status]" parameter with value ["DRAFT"]
    And request contains "filter[query]" parameter from "experiment_protocol.data.attributes.name"
    When the request is sent
    Then the response status is 200 OK
    And the response "data[0].id" has the same value as "experiment_protocol.data.id"
    And the response "data[0].attributes.status" is equal to "DRAFT"

  @generated @skip @team:ddoghq/experimentation
  Scenario: List experiments returns "Invalid query parameter: bad page[offset]/page[limit], unknown sort field, invalid status, malformed protocol_id UUID, invalid result timestamp range, or a timestamp filter that is not RFC3339." response
    Given new "ListExperiments" request
    When the request is sent
    Then the response status is 400 Invalid query parameter: bad page[offset]/page[limit], unknown sort field, invalid status, malformed protocol_id UUID, invalid result timestamp range, or a timestamp filter that is not RFC3339.

  @team:ddoghq/experimentation
  Scenario: List experiments returns "OK" response
    Given new "ListExperiments" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/experimentation
  Scenario: List exposure SQL models returns "Invalid query parameter: bad page[offset]/page[limit], search longer than 1024 bytes, unknown sort field, non-boolean include_archived, or unknown include value." response
    Given new "ListExposureSQLModels" request
    When the request is sent
    Then the response status is 400 Invalid query parameter: bad page[offset]/page[limit], search longer than 1024 bytes, unknown sort field, non-boolean include_archived, or unknown include value.

  @team:ddoghq/experimentation
  Scenario: List exposure SQL models returns "OK" response
    Given new "ListExposureSQLModels" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/experimentation
  Scenario: List holdout experiments returns "Malformed holdout ID or invalid pagination parameter." response
    Given new "ListHoldoutExperiments" request
    And request contains "holdout_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Malformed holdout ID or invalid pagination parameter.

  @generated @skip @team:ddoghq/experimentation
  Scenario: List holdout experiments returns "No holdout with this ID exists for the organization." response
    Given new "ListHoldoutExperiments" request
    And request contains "holdout_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 No holdout with this ID exists for the organization.

  @team:ddoghq/experimentation
  Scenario: List holdout experiments returns "OK" response
    Given there is a valid "experiment_subject_type" in the system
    And there is a valid "experiment_metric" in the system
    And there is a valid "holdout" in the system
    And new "ListHoldoutExperiments" request
    And request contains "holdout_id" parameter from "holdout.data.id"
    When the request is sent
    Then the response status is 200 OK
    And the response "meta.page.total" is equal to 0

  @generated @skip @team:ddoghq/experimentation
  Scenario: List holdouts returns "Invalid query parameter or pagination value." response
    Given new "ListHoldouts" request
    When the request is sent
    Then the response status is 400 Invalid query parameter or pagination value.

  @team:ddoghq/experimentation
  Scenario: List holdouts returns "OK" response
    Given there is a valid "experiment_subject_type" in the system
    And there is a valid "experiment_metric" in the system
    And there is a valid "holdout" in the system
    And new "ListHoldouts" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/experimentation
  Scenario: List holdouts returns "The experiment specified by `eligible_for_experiment_id` does not exist for the organization." response
    Given new "ListHoldouts" request
    When the request is sent
    Then the response status is 404 The experiment specified by `eligible_for_experiment_id` does not exist for the organization.

  @generated @skip @team:ddoghq/experimentation
  Scenario: List metric SQL models returns "Invalid query parameter: bad page[offset]/page[limit], unknown sort field, or unknown include value." response
    Given new "ListMetricSQLModels" request
    When the request is sent
    Then the response status is 400 Invalid query parameter: bad page[offset]/page[limit], unknown sort field, or unknown include value.

  @team:ddoghq/experimentation
  Scenario: List metric SQL models returns "OK" response
    Given new "ListMetricSQLModels" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/experimentation
  Scenario: List metric collections returns "Bad Request" response
    Given new "ListMetricCollections" request
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/experimentation
  Scenario: List metric collections returns "OK" response
    Given new "ListMetricCollections" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/experimentation
  Scenario: List metrics returns "Invalid query parameter: bad page[offset]/page[limit], or unknown sort field." response
    Given new "ListMetrics" request
    When the request is sent
    Then the response status is 400 Invalid query parameter: bad page[offset]/page[limit], or unknown sort field.

  @team:ddoghq/experimentation
  Scenario: List metrics returns "OK" response
    Given new "ListMetrics" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/experimentation
  Scenario: List subject types returns "Invalid query parameter: bad page[offset]/page[limit], or unknown sort field." response
    Given new "ListSubjectTypes" request
    When the request is sent
    Then the response status is 400 Invalid query parameter: bad page[offset]/page[limit], or unknown sort field.

  @team:ddoghq/experimentation
  Scenario: List subject types returns "OK" response
    Given new "ListSubjectTypes" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/experimentation
  Scenario: Patch experiment returns "Invalid request: malformed field, a read-only attribute was sent, a referenced ID doesn't exist, an allocation change is not supported after start, or the resulting analysis configuration is invalid. May return multiple errors." response
    Given new "PatchExperiment" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"datadog_flag_configuration": {"entry_point": null, "environment_id": "550e8400-e29b-41d4-a716-446655440005", "feature_flag_id": "550e8400-e29b-41d4-a716-446655440014", "reset_on_feature_flag_change": true, "targeting_rules": []}, "structured_metadata": [{"enum_values": ["general_availability"], "field_key": "launch_stage"}], "traffic_exposure": {"fraction": 1, "mode": "STATIC"}, "variants": [{"feature_flag_variant_id": "550e8400-e29b-41d4-a716-446655440020", "is_active": true, "is_control": true, "key": "control", "weight": 50}, {"feature_flag_variant_id": "550e8400-e29b-41d4-a716-446655440021", "is_active": true, "is_control": false, "key": "treatment", "weight": 50}]}, "type": "experiments"}}
    When the request is sent
    Then the response status is 400 Invalid request: malformed field, a read-only attribute was sent, a referenced ID doesn't exist, an allocation change is not supported after start, or the resulting analysis configuration is invalid. May return multiple errors.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Patch experiment returns "No experiment with this ID exists for the organization." response
    Given new "PatchExperiment" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"datadog_flag_configuration": {"entry_point": null, "environment_id": "550e8400-e29b-41d4-a716-446655440005", "feature_flag_id": "550e8400-e29b-41d4-a716-446655440014", "reset_on_feature_flag_change": true, "targeting_rules": []}, "structured_metadata": [{"enum_values": ["general_availability"], "field_key": "launch_stage"}], "traffic_exposure": {"fraction": 1, "mode": "STATIC"}, "variants": [{"feature_flag_variant_id": "550e8400-e29b-41d4-a716-446655440020", "is_active": true, "is_control": true, "key": "control", "weight": 50}, {"feature_flag_variant_id": "550e8400-e29b-41d4-a716-446655440021", "is_active": true, "is_control": false, "key": "treatment", "weight": 50}]}, "type": "experiments"}}
    When the request is sent
    Then the response status is 404 No experiment with this ID exists for the organization.

  @team:ddoghq/experimentation
  Scenario: Patch experiment returns "OK" response
    Given new "PatchExperiment" request
    And there is a valid "experiment" in the system
    And request contains "experiment_id" parameter from "experiment.data.id"
    And body with value {"data": {"type": "experiments", "attributes": {"name": "ex-{{ unique_hash }} updated"}}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.attributes.experiment_type" is equal to "STANDARD"

  @generated @skip @team:ddoghq/experimentation
  Scenario: Patch experiment returns "Request body sent with a media type other than application/json or application/vnd.api+json." response
    Given new "PatchExperiment" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"datadog_flag_configuration": {"entry_point": null, "environment_id": "550e8400-e29b-41d4-a716-446655440005", "feature_flag_id": "550e8400-e29b-41d4-a716-446655440014", "reset_on_feature_flag_change": true, "targeting_rules": []}, "structured_metadata": [{"enum_values": ["general_availability"], "field_key": "launch_stage"}], "traffic_exposure": {"fraction": 1, "mode": "STATIC"}, "variants": [{"feature_flag_variant_id": "550e8400-e29b-41d4-a716-446655440020", "is_active": true, "is_control": true, "key": "control", "weight": 50}, {"feature_flag_variant_id": "550e8400-e29b-41d4-a716-446655440021", "is_active": true, "is_control": false, "key": "treatment", "weight": 50}]}, "type": "experiments"}}
    When the request is sent
    Then the response status is 415 Request body sent with a media type other than application/json or application/vnd.api+json.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Patch experiment returns "The requested configuration is incompatible with the experiment, or a feature flag change requires explicit reset consent and a complete target configuration (codes: unsupported_configuration, feature_flag_change_requires_reset, or feature_flag_change_requires_complete_configuration)." response
    Given new "PatchExperiment" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"datadog_flag_configuration": {"entry_point": null, "environment_id": "550e8400-e29b-41d4-a716-446655440005", "feature_flag_id": "550e8400-e29b-41d4-a716-446655440014", "reset_on_feature_flag_change": true, "targeting_rules": []}, "structured_metadata": [{"enum_values": ["general_availability"], "field_key": "launch_stage"}], "traffic_exposure": {"fraction": 1, "mode": "STATIC"}, "variants": [{"feature_flag_variant_id": "550e8400-e29b-41d4-a716-446655440020", "is_active": true, "is_control": true, "key": "control", "weight": 50}, {"feature_flag_variant_id": "550e8400-e29b-41d4-a716-446655440021", "is_active": true, "is_control": false, "key": "treatment", "weight": 50}]}, "type": "experiments"}}
    When the request is sent
    Then the response status is 409 The requested configuration is incompatible with the experiment, or a feature flag change requires explicit reset consent and a complete target configuration (codes: unsupported_configuration, feature_flag_change_requires_reset, or feature_flag_change_requires_complete_configuration).

  @generated @skip @team:ddoghq/experimentation
  Scenario: Patch subject type returns "Malformed subject type ID, malformed body, or no updatable field supplied." response
    Given new "PatchSubjectType" request
    And request contains "subject_type_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"name": "Updated User", "product_analytics_attribute": "@usr.id", "warehouse_column_names": ["user_id"]}, "type": "subject-types"}}
    When the request is sent
    Then the response status is 400 Malformed subject type ID, malformed body, or no updatable field supplied.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Patch subject type returns "No subject type with this ID exists for the organization." response
    Given new "PatchSubjectType" request
    And request contains "subject_type_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"name": "Updated User", "product_analytics_attribute": "@usr.id", "warehouse_column_names": ["user_id"]}, "type": "subject-types"}}
    When the request is sent
    Then the response status is 404 No subject type with this ID exists for the organization.

  @team:ddoghq/experimentation
  Scenario: Patch subject type returns "OK" response
    Given new "PatchSubjectType" request
    And there is a valid "experiment_subject_type" in the system
    And request contains "subject_type_id" parameter from "experiment_subject_type.data.id"
    And body with value {"data": {"type": "subject-types", "attributes": {"name": "ex-{{ unique_hash }} updated"}}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/experimentation
  Scenario: Pause bandit returns "Malformed bandit ID (not a valid UUID)." response
    Given operation "PauseBandit" enabled
    And new "PauseBandit" request
    And request contains "bandit_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Malformed bandit ID (not a valid UUID).

  @generated @skip @team:ddoghq/experimentation
  Scenario: Pause bandit returns "No bandit with this ID exists for the organization." response
    Given operation "PauseBandit" enabled
    And new "PauseBandit" request
    And request contains "bandit_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 No bandit with this ID exists for the organization.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Pause bandit returns "The bandit is paused." response
    Given operation "PauseBandit" enabled
    And new "PauseBandit" request
    And request contains "bandit_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 204 The bandit is paused.

  @team:ddoghq/experimentation
  Scenario: Pause bandit returns "The bandit isn't running, or another change to it happened at the same time." response
    Given operation "PauseBandit" enabled
    And operation "CreateBandit" enabled
    And there is a valid "feature_flag" in the system
    And there is a valid "environment" in the system
    And there is a valid "bandit" in the system
    And new "PauseBandit" request
    And request contains "bandit_id" parameter from "bandit.data.id"
    When the request is sent
    Then the response status is 409 The bandit isn't running, or another change to it happened at the same time.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Publish experiment protocol returns "Invalid request or protocol settings." response
    Given new "PublishExperimentProtocol" request
    And request contains "protocol_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Invalid request or protocol settings.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Publish experiment protocol returns "No protocol with this ID exists in the organization." response
    Given new "PublishExperimentProtocol" request
    And request contains "protocol_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 No protocol with this ID exists in the organization.

  @team:ddoghq/experimentation
  Scenario: Publish experiment protocol returns "OK" response
    Given new "PublishExperimentProtocol" request
    And there is a valid "experiment_subject_type" in the system
    And there is a valid "experiment_protocol" in the system
    And there is a valid "configured_experiment_protocol" in the system
    And request contains "protocol_id" parameter from "configured_experiment_protocol.data.id"
    When the request is sent
    Then the response status is 200 OK
    And the response "data.attributes.status" is equal to "PUBLISHED"

  @generated @skip @team:ddoghq/experimentation
  Scenario: Publish experiment protocol returns "Only draft protocols can be published." response
    Given new "PublishExperimentProtocol" request
    And request contains "protocol_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 409 Only draft protocols can be published.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Refresh bandit returns "Accepted" response
    Given operation "RefreshBandit" enabled
    And new "RefreshBandit" request
    And request contains "bandit_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 202 Accepted

  @generated @skip @team:ddoghq/experimentation
  Scenario: Refresh bandit returns "Malformed bandit ID (not a valid UUID), or `full_refresh` is not a valid boolean." response
    Given operation "RefreshBandit" enabled
    And new "RefreshBandit" request
    And request contains "bandit_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Malformed bandit ID (not a valid UUID), or `full_refresh` is not a valid boolean.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Refresh bandit returns "No bandit with this ID exists for the organization." response
    Given operation "RefreshBandit" enabled
    And new "RefreshBandit" request
    And request contains "bandit_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 No bandit with this ID exists for the organization.

  @team:ddoghq/experimentation
  Scenario: Refresh bandit returns "The bandit isn't running, or a refresh of it is already running." response
    Given operation "RefreshBandit" enabled
    And operation "CreateBandit" enabled
    And there is a valid "feature_flag" in the system
    And there is a valid "environment" in the system
    And there is a valid "bandit" in the system
    And new "RefreshBandit" request
    And request contains "bandit_id" parameter from "bandit.data.id"
    When the request is sent
    Then the response status is 409 The bandit isn't running, or a refresh of it is already running.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Refresh experiment results for org returns "Accepted" response
    Given new "RefreshExperimentResultsForOrg" request
    When the request is sent
    Then the response status is 202 Accepted

  @generated @skip @team:ddoghq/experimentation
  Scenario: Refresh experiment results for org returns "The full_refresh query parameter is not a valid boolean." response
    Given new "RefreshExperimentResultsForOrg" request
    When the request is sent
    Then the response status is 400 The full_refresh query parameter is not a valid boolean.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Refresh experiment results returns "A refresh is already queued or running for this experiment." response
    Given new "RefreshExperimentResults" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 409 A refresh is already queued or running for this experiment.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Refresh experiment results returns "Accepted" response
    Given new "RefreshExperimentResults" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 202 Accepted

  @generated @skip @team:ddoghq/experimentation
  Scenario: Refresh experiment results returns "Malformed experiment ID (not a valid UUID), or full_refresh is not a valid boolean." response
    Given new "RefreshExperimentResults" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Malformed experiment ID (not a valid UUID), or full_refresh is not a valid boolean.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Refresh experiment results returns "No experiment with this ID exists for the organization." response
    Given new "RefreshExperimentResults" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 No experiment with this ID exists for the organization.

  @team:ddoghq/experimentation
  Scenario: Refresh holdout results returns "A refresh is already queued or running, or the current holdout state does not permit a refresh." response
    Given there is a valid "experiment_subject_type" in the system
    And there is a valid "experiment_metric" in the system
    And there is a valid "holdout" in the system
    And new "RefreshHoldoutResults" request
    And request contains "holdout_id" parameter from "holdout.data.id"
    When the request is sent
    Then the response status is 409 A refresh is already queued or running, or the current holdout state does not permit a refresh.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Refresh holdout results returns "Accepted" response
    Given new "RefreshHoldoutResults" request
    And request contains "holdout_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 202 Accepted

  @generated @skip @team:ddoghq/experimentation
  Scenario: Refresh holdout results returns "Invalid holdout ID or `full_refresh` value." response
    Given new "RefreshHoldoutResults" request
    And request contains "holdout_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Invalid holdout ID or `full_refresh` value.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Refresh holdout results returns "No holdout with this ID exists for the organization." response
    Given new "RefreshHoldoutResults" request
    And request contains "holdout_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 No holdout with this ID exists for the organization.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Replace experiment protocol returns "Invalid request or protocol settings." response
    Given new "ReplaceExperimentProtocol" request
    And request contains "protocol_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"analysis_plan": {"compute_cuped": null, "confidence_level": null, "multiple_testing_correction_method": null}, "assignment_source_default_properties": [{}], "assignment_source_id": "550e8400-e29b-41d4-a716-446655440000", "default_duration_days": null, "enforcement": {"confidence_interval_method": "LOCKED", "confidence_level": "EDITABLE", "cuped_calculation": "EDITABLE", "default_duration": "EDITABLE", "environment": "EDITABLE", "flag_source": "LOCKED", "multiple_testing_correction": "EDITABLE", "notifications": "EDITABLE", "primary_metric": "EDITABLE", "secondary_metrics": "EDITABLE", "split_by_exploration_dimensions": "EDITABLE", "subject_type": "LOCKED", "targeting_rules": "EDITABLE", "traffic_exposure": "EDITABLE", "warehouse_exposure_source": "EDITABLE"}, "environment_id": "550e8400-e29b-41d4-a716-446655440000", "exposure_schedule": {"guardrail_triggered_action": null, "rollout_steps": [{"grouped_step_index": null, "interval_ms": null}], "selection_interval_ms": null}, "is_duration_required_to_start": false, "is_equal_split_enforced": false, "is_metric_limit_enabled": false, "is_minimum_duration_enabled": false, "metric_groups": [], "metric_limit": null, "migration_metadata": null, "minimum_duration_unit": null, "minimum_duration_value": null, "primary_metric_id": "550e8400-e29b-41d4-a716-446655440000", "subject_type_id": "550e8400-e29b-41d4-a716-446655440000", "targeting_rules": [{"conditions": [{"saved_filter_id": null, "value": []}]}]}, "id": "550e8400-e29b-41d4-a716-446655440000", "type": "protocols"}}
    When the request is sent
    Then the response status is 400 Invalid request or protocol settings.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Replace experiment protocol returns "No protocol with this ID exists in the organization." response
    Given new "ReplaceExperimentProtocol" request
    And request contains "protocol_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"analysis_plan": {"compute_cuped": null, "confidence_level": null, "multiple_testing_correction_method": null}, "assignment_source_default_properties": [{}], "assignment_source_id": "550e8400-e29b-41d4-a716-446655440000", "default_duration_days": null, "enforcement": {"confidence_interval_method": "LOCKED", "confidence_level": "EDITABLE", "cuped_calculation": "EDITABLE", "default_duration": "EDITABLE", "environment": "EDITABLE", "flag_source": "LOCKED", "multiple_testing_correction": "EDITABLE", "notifications": "EDITABLE", "primary_metric": "EDITABLE", "secondary_metrics": "EDITABLE", "split_by_exploration_dimensions": "EDITABLE", "subject_type": "LOCKED", "targeting_rules": "EDITABLE", "traffic_exposure": "EDITABLE", "warehouse_exposure_source": "EDITABLE"}, "environment_id": "550e8400-e29b-41d4-a716-446655440000", "exposure_schedule": {"guardrail_triggered_action": null, "rollout_steps": [{"grouped_step_index": null, "interval_ms": null}], "selection_interval_ms": null}, "is_duration_required_to_start": false, "is_equal_split_enforced": false, "is_metric_limit_enabled": false, "is_minimum_duration_enabled": false, "metric_groups": [], "metric_limit": null, "migration_metadata": null, "minimum_duration_unit": null, "minimum_duration_value": null, "primary_metric_id": "550e8400-e29b-41d4-a716-446655440000", "subject_type_id": "550e8400-e29b-41d4-a716-446655440000", "targeting_rules": [{"conditions": [{"saved_filter_id": null, "value": []}]}]}, "id": "550e8400-e29b-41d4-a716-446655440000", "type": "protocols"}}
    When the request is sent
    Then the response status is 404 No protocol with this ID exists in the organization.

  @team:ddoghq/experimentation
  Scenario: Replace experiment protocol returns "OK" response
    Given new "ReplaceExperimentProtocol" request
    And there is a valid "experiment_subject_type" in the system
    And there is a valid "experiment_protocol" in the system
    And there is a valid "configured_experiment_protocol" in the system
    And there is a valid "published_protocol" in the system
    And request contains "protocol_id" parameter from "published_protocol.data.id"
    And request contains "expected_updated_at" parameter from "published_protocol.data.attributes.updated_at"
    And body with value {"data": {"type": "protocols", "id": "{{ published_protocol.data.id }}", "attributes": {"subject_type_id": "{{ experiment_subject_type.data.id }}", "is_equal_split_enforced": false, "is_minimum_duration_enabled": false, "is_duration_required_to_start": false, "is_metric_limit_enabled": false, "metric_groups": [], "default_duration_days": 14}}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.attributes.status" is equal to "PUBLISHED"
    And the response "data.attributes.default_duration_days" is equal to 14

  @generated @skip @team:ddoghq/experimentation
  Scenario: Replace experiment protocol returns "The protocol is not published or expected_updated_at is stale." response
    Given new "ReplaceExperimentProtocol" request
    And request contains "protocol_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"analysis_plan": {"compute_cuped": null, "confidence_level": null, "multiple_testing_correction_method": null}, "assignment_source_default_properties": [{}], "assignment_source_id": "550e8400-e29b-41d4-a716-446655440000", "default_duration_days": null, "enforcement": {"confidence_interval_method": "LOCKED", "confidence_level": "EDITABLE", "cuped_calculation": "EDITABLE", "default_duration": "EDITABLE", "environment": "EDITABLE", "flag_source": "LOCKED", "multiple_testing_correction": "EDITABLE", "notifications": "EDITABLE", "primary_metric": "EDITABLE", "secondary_metrics": "EDITABLE", "split_by_exploration_dimensions": "EDITABLE", "subject_type": "LOCKED", "targeting_rules": "EDITABLE", "traffic_exposure": "EDITABLE", "warehouse_exposure_source": "EDITABLE"}, "environment_id": "550e8400-e29b-41d4-a716-446655440000", "exposure_schedule": {"guardrail_triggered_action": null, "rollout_steps": [{"grouped_step_index": null, "interval_ms": null}], "selection_interval_ms": null}, "is_duration_required_to_start": false, "is_equal_split_enforced": false, "is_metric_limit_enabled": false, "is_minimum_duration_enabled": false, "metric_groups": [], "metric_limit": null, "migration_metadata": null, "minimum_duration_unit": null, "minimum_duration_value": null, "primary_metric_id": "550e8400-e29b-41d4-a716-446655440000", "subject_type_id": "550e8400-e29b-41d4-a716-446655440000", "targeting_rules": [{"conditions": [{"saved_filter_id": null, "value": []}]}]}, "id": "550e8400-e29b-41d4-a716-446655440000", "type": "protocols"}}
    When the request is sent
    Then the response status is 409 The protocol is not published or expected_updated_at is stale.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Replace experiment protocol returns "Unsupported request content type." response
    Given new "ReplaceExperimentProtocol" request
    And request contains "protocol_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"analysis_plan": {"compute_cuped": null, "confidence_level": null, "multiple_testing_correction_method": null}, "assignment_source_default_properties": [{}], "assignment_source_id": "550e8400-e29b-41d4-a716-446655440000", "default_duration_days": null, "enforcement": {"confidence_interval_method": "LOCKED", "confidence_level": "EDITABLE", "cuped_calculation": "EDITABLE", "default_duration": "EDITABLE", "environment": "EDITABLE", "flag_source": "LOCKED", "multiple_testing_correction": "EDITABLE", "notifications": "EDITABLE", "primary_metric": "EDITABLE", "secondary_metrics": "EDITABLE", "split_by_exploration_dimensions": "EDITABLE", "subject_type": "LOCKED", "targeting_rules": "EDITABLE", "traffic_exposure": "EDITABLE", "warehouse_exposure_source": "EDITABLE"}, "environment_id": "550e8400-e29b-41d4-a716-446655440000", "exposure_schedule": {"guardrail_triggered_action": null, "rollout_steps": [{"grouped_step_index": null, "interval_ms": null}], "selection_interval_ms": null}, "is_duration_required_to_start": false, "is_equal_split_enforced": false, "is_metric_limit_enabled": false, "is_minimum_duration_enabled": false, "metric_groups": [], "metric_limit": null, "migration_metadata": null, "minimum_duration_unit": null, "minimum_duration_value": null, "primary_metric_id": "550e8400-e29b-41d4-a716-446655440000", "subject_type_id": "550e8400-e29b-41d4-a716-446655440000", "targeting_rules": [{"conditions": [{"saved_filter_id": null, "value": []}]}]}, "id": "550e8400-e29b-41d4-a716-446655440000", "type": "protocols"}}
    When the request is sent
    Then the response status is 415 Unsupported request content type.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Resume bandit returns "Malformed bandit ID (not a valid UUID)." response
    Given operation "ResumeBandit" enabled
    And new "ResumeBandit" request
    And request contains "bandit_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Malformed bandit ID (not a valid UUID).

  @generated @skip @team:ddoghq/experimentation
  Scenario: Resume bandit returns "No bandit with this ID exists for the organization." response
    Given operation "ResumeBandit" enabled
    And new "ResumeBandit" request
    And request contains "bandit_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 No bandit with this ID exists for the organization.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Resume bandit returns "The bandit is running." response
    Given operation "ResumeBandit" enabled
    And new "ResumeBandit" request
    And request contains "bandit_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 204 The bandit is running.

  @team:ddoghq/experimentation
  Scenario: Resume bandit returns "The bandit isn't paused, or another change to it happened at the same time." response
    Given operation "ResumeBandit" enabled
    And operation "CreateBandit" enabled
    And there is a valid "feature_flag" in the system
    And there is a valid "environment" in the system
    And there is a valid "bandit" in the system
    And new "ResumeBandit" request
    And request contains "bandit_id" parameter from "bandit.data.id"
    When the request is sent
    Then the response status is 409 The bandit isn't paused, or another change to it happened at the same time.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Set default subject type returns "Malformed subject type ID (not a valid UUID)." response
    Given new "SetDefaultSubjectType" request
    And request contains "subject_type_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Malformed subject type ID (not a valid UUID).

  @generated @skip @team:ddoghq/experimentation
  Scenario: Set default subject type returns "No subject type with this ID exists for the organization." response
    Given new "SetDefaultSubjectType" request
    And request contains "subject_type_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 No subject type with this ID exists for the organization.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Set default subject type returns "The subject type is now the organization's default." response
    Given new "SetDefaultSubjectType" request
    And request contains "subject_type_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 204 The subject type is now the organization's default.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Start bandit returns "Malformed bandit ID (not a valid UUID)." response
    Given operation "StartBandit" enabled
    And new "StartBandit" request
    And request contains "bandit_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Malformed bandit ID (not a valid UUID).

  @generated @skip @team:ddoghq/experimentation
  Scenario: Start bandit returns "No bandit with this ID exists for the organization." response
    Given operation "StartBandit" enabled
    And new "StartBandit" request
    And request contains "bandit_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 No bandit with this ID exists for the organization.

  @team:ddoghq/experimentation
  Scenario: Start bandit returns "The bandit is paused or has ended, its setup is incomplete, or an approval or a pending change request blocks the start." response
    Given operation "StartBandit" enabled
    And operation "CreateBandit" enabled
    And there is a valid "feature_flag" in the system
    And there is a valid "environment" in the system
    And there is a valid "bandit" in the system
    And new "StartBandit" request
    And request contains "bandit_id" parameter from "bandit.data.id"
    When the request is sent
    Then the response status is 409 The bandit is paused or has ended, its setup is incomplete, or an approval or a pending change request blocks the start.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Start bandit returns "The bandit is running. Get the bandit to read its status and active policy." response
    Given operation "StartBandit" enabled
    And new "StartBandit" request
    And request contains "bandit_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 204 The bandit is running. Get the bandit to read its status and active policy.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Start experiment returns "Malformed experiment ID, a request body carrying attributes this endpoint does not accept, or an experiment managed by a specialized workflow that cannot use this start endpoint." response
    Given new "StartExperiment" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    And body with value {"data": {"type": "start-experiment-request"}}
    When the request is sent
    Then the response status is 400 Malformed experiment ID, a request body carrying attributes this endpoint does not accept, or an experiment managed by a specialized workflow that cannot use this start endpoint.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Start experiment returns "No experiment with this ID exists for the organization." response
    Given new "StartExperiment" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    And body with value {"data": {"type": "start-experiment-request"}}
    When the request is sent
    Then the response status is 404 No experiment with this ID exists for the organization.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Start experiment returns "The experiment cannot be started from its current state, its stored setup is incomplete (missing subject type, primary metric, variants, assignment source, or run window), its linked feature flag environment requires an approval, or that flag has a pending suggestion for a property this would change (environment status, override variant, rollout, or allocations)." response
    Given new "StartExperiment" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    And body with value {"data": {"type": "start-experiment-request"}}
    When the request is sent
    Then the response status is 409 The experiment cannot be started from its current state, its stored setup is incomplete (missing subject type, primary metric, variants, assignment source, or run window), its linked feature flag environment requires an approval, or that flag has a pending suggestion for a property this would change (environment status, override variant, rollout, or allocations).

  @team:ddoghq/experimentation
  Scenario: Start experiment returns "The experiment was started." response
    Given new "StartExperiment" request
    And there is a valid "environment" in the system
    And there is a valid "feature_flag" in the system
    And there is a valid "experiment_subject_type" in the system
    And there is a valid "experiment_metric" in the system
    And there is a valid "configured_experiment" in the system
    And there is a valid "experiment_start_analysis_plan" in the system
    And request contains "experiment_id" parameter from "configured_experiment.data.id"
    When the request is sent
    Then the response status is 204 The experiment was started.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Stop bandit returns "Malformed bandit ID, a malformed request body, a missing `served_variant_key`, or a `served_variant_key` that isn't a variant of the bandit's flag." response
    Given operation "StopBandit" enabled
    And new "StopBandit" request
    And request contains "bandit_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"served_variant_key": "green"}, "type": "stop-bandit-request"}}
    When the request is sent
    Then the response status is 400 Malformed bandit ID, a malformed request body, a missing `served_variant_key`, or a `served_variant_key` that isn't a variant of the bandit's flag.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Stop bandit returns "No bandit with this ID exists for the organization." response
    Given operation "StopBandit" enabled
    And new "StopBandit" request
    And request contains "bandit_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"served_variant_key": "green"}, "type": "stop-bandit-request"}}
    When the request is sent
    Then the response status is 404 No bandit with this ID exists for the organization.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Stop bandit returns "Request body sent with a media type other than application/json or application/vnd.api+json." response
    Given operation "StopBandit" enabled
    And new "StopBandit" request
    And request contains "bandit_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"served_variant_key": "green"}, "type": "stop-bandit-request"}}
    When the request is sent
    Then the response status is 415 Request body sent with a media type other than application/json or application/vnd.api+json.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Stop bandit returns "The bandit is stopped and serves the chosen variant." response
    Given operation "StopBandit" enabled
    And new "StopBandit" request
    And request contains "bandit_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"served_variant_key": "green"}, "type": "stop-bandit-request"}}
    When the request is sent
    Then the response status is 204 The bandit is stopped and serves the chosen variant.

  @team:ddoghq/experimentation
  Scenario: Stop bandit returns "The bandit isn't running or paused, its flag environment requires an approval, or a pending change request touches the flag's targeting rules. Retrying alone does not resolve an approval requirement." response
    Given operation "StopBandit" enabled
    And operation "CreateBandit" enabled
    And there is a valid "feature_flag" in the system
    And there is a valid "environment" in the system
    And there is a valid "bandit" in the system
    And new "StopBandit" request
    And request contains "bandit_id" parameter from "bandit.data.id"
    And body with value {"data": {"type": "stop-bandit-request", "attributes": {"served_variant_key": "{{ feature_flag.data.attributes.variants[1].key }}"}}}
    When the request is sent
    Then the response status is 409 The bandit isn't running or paused, its flag environment requires an approval, or a pending change request touches the flag's targeting rules. Retrying alone does not resolve an approval requirement.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Unarchive exposure SQL model returns "Malformed exposure SQL model ID (not a valid UUID)." response
    Given new "UnarchiveExposureSQLModel" request
    And request contains "exposure_sql_model_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Malformed exposure SQL model ID (not a valid UUID).

  @generated @skip @team:ddoghq/experimentation
  Scenario: Unarchive exposure SQL model returns "No exposure SQL model with this ID exists for the organization." response
    Given new "UnarchiveExposureSQLModel" request
    And request contains "exposure_sql_model_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 No exposure SQL model with this ID exists for the organization.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Unarchive exposure SQL model returns "The exposure SQL model was unarchived. Unarchiving a model that is not archived succeeds and changes nothing." response
    Given new "UnarchiveExposureSQLModel" request
    And request contains "exposure_sql_model_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 204 The exposure SQL model was unarchived. Unarchiving a model that is not archived succeeds and changes nothing.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Update a holdout returns "Malformed holdout ID, mismatched body ID, null or unknown field, or validation failure." response
    Given new "UpdateHoldout" request
    And request contains "holdout_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"additional_metric_groups": [{"metrics": [{"guardrail_cutoff": 0.05, "metric_id": "c7e18c21-9fd4-4634-8282-028cacc45f0b"}], "name": "Guardrail metrics"}], "decision_metrics": [{"is_primary": true, "metric_id": "b1a2c3d4-0000-0000-0000-000000000000"}], "name": "Updated checkout holdout", "split_by_properties": [{"column_name": "column name", "column_type": "varchar"}]}, "id": "f1f2f3f4-0000-0000-0000-000000000000", "type": "holdouts"}}
    When the request is sent
    Then the response status is 400 Malformed holdout ID, mismatched body ID, null or unknown field, or validation failure.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Update a holdout returns "No holdout with this ID exists for the organization, or a referenced metric was not found." response
    Given new "UpdateHoldout" request
    And request contains "holdout_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"additional_metric_groups": [{"metrics": [{"guardrail_cutoff": 0.05, "metric_id": "c7e18c21-9fd4-4634-8282-028cacc45f0b"}], "name": "Guardrail metrics"}], "decision_metrics": [{"is_primary": true, "metric_id": "b1a2c3d4-0000-0000-0000-000000000000"}], "name": "Updated checkout holdout", "split_by_properties": [{"column_name": "column name", "column_type": "varchar"}]}, "id": "f1f2f3f4-0000-0000-0000-000000000000", "type": "holdouts"}}
    When the request is sent
    Then the response status is 404 No holdout with this ID exists for the organization, or a referenced metric was not found.

  @team:ddoghq/experimentation
  Scenario: Update a holdout returns "OK" response
    Given there is a valid "experiment_subject_type" in the system
    And there is a valid "experiment_metric" in the system
    And there is a valid "holdout" in the system
    And new "UpdateHoldout" request
    And request contains "holdout_id" parameter from "holdout.data.id"
    And body with value {"data": {"attributes": {"name": "holdout-{{ unique_hash }}-updated"}, "id": "{{ holdout.data.id }}", "type": "holdouts"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.id" has the same value as "holdout.data.id"
    And the response "data.attributes.name" is equal to "holdout-{{ unique_hash }}-updated"
    And the response "meta.needs_pipeline_refresh" is equal to false

  @generated @skip @team:ddoghq/experimentation
  Scenario: Update a holdout returns "Request body sent with a media type other than `application/json` or `application/vnd.api+json`." response
    Given new "UpdateHoldout" request
    And request contains "holdout_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"additional_metric_groups": [{"metrics": [{"guardrail_cutoff": 0.05, "metric_id": "c7e18c21-9fd4-4634-8282-028cacc45f0b"}], "name": "Guardrail metrics"}], "decision_metrics": [{"is_primary": true, "metric_id": "b1a2c3d4-0000-0000-0000-000000000000"}], "name": "Updated checkout holdout", "split_by_properties": [{"column_name": "column name", "column_type": "varchar"}]}, "id": "f1f2f3f4-0000-0000-0000-000000000000", "type": "holdouts"}}
    When the request is sent
    Then the response status is 415 Request body sent with a media type other than `application/json` or `application/vnd.api+json`.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Update a holdout returns "The update conflicts with the current holdout state." response
    Given new "UpdateHoldout" request
    And request contains "holdout_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"additional_metric_groups": [{"metrics": [{"guardrail_cutoff": 0.05, "metric_id": "c7e18c21-9fd4-4634-8282-028cacc45f0b"}], "name": "Guardrail metrics"}], "decision_metrics": [{"is_primary": true, "metric_id": "b1a2c3d4-0000-0000-0000-000000000000"}], "name": "Updated checkout holdout", "split_by_properties": [{"column_name": "column name", "column_type": "varchar"}]}, "id": "f1f2f3f4-0000-0000-0000-000000000000", "type": "holdouts"}}
    When the request is sent
    Then the response status is 409 The update conflicts with the current holdout state.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Update bandit returns "Malformed bandit ID, or an invalid request body: a malformed, unknown, read-only, or wrongly `null` attribute, invalid variants or prior, `data.id` not matching the path, or a referenced record that doesn't exist for the organization. May return several errors." response
    Given operation "PatchBandit" enabled
    And new "PatchBandit" request
    And request contains "bandit_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"aggregation_window_seconds": 3600, "bayesian_prior": {"arm_standard_deviation": 100, "grand_mean": 0, "grand_mean_standard_deviation": 10000}, "datadog_flag_configuration": {"environment_id": "660e8400-e29b-41d4-a716-446655440000", "feature_flag_id": "550e8400-e29b-41d4-a716-446655440000", "targeting_rules": []}, "description": "Find the button color that maximizes checkout revenue.", "exposure_sql_model_id": "aa0e8400-e29b-41d4-a716-446655440000", "lookback_seconds": 2592000, "metric_id": "990e8400-e29b-41d4-a716-446655440000", "name": "Checkout button color", "refresh_schedule_id": "cc0e8400-e29b-41d4-a716-446655440000", "scheduled_end_at": "2026-12-08T00:00:00Z", "subject_type_id": "880e8400-e29b-41d4-a716-446655440000", "tags": ["checkout"], "teams": ["growth"], "variants": [{"feature_flag_variant_id": "770e8400-e29b-41d4-a716-446655440001", "is_active": true, "is_fallback": true}], "warmup_seconds": 86400}, "id": "4b1f3c2e-8d5a-4f6b-9c7e-1a2b3c4d5e6f", "type": "bandits"}}
    When the request is sent
    Then the response status is 400 Malformed bandit ID, or an invalid request body: a malformed, unknown, read-only, or wrongly `null` attribute, invalid variants or prior, `data.id` not matching the path, or a referenced record that doesn't exist for the organization. May return several errors.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Update bandit returns "No bandit with this ID exists for the organization." response
    Given operation "PatchBandit" enabled
    And new "PatchBandit" request
    And request contains "bandit_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"aggregation_window_seconds": 3600, "bayesian_prior": {"arm_standard_deviation": 100, "grand_mean": 0, "grand_mean_standard_deviation": 10000}, "datadog_flag_configuration": {"environment_id": "660e8400-e29b-41d4-a716-446655440000", "feature_flag_id": "550e8400-e29b-41d4-a716-446655440000", "targeting_rules": []}, "description": "Find the button color that maximizes checkout revenue.", "exposure_sql_model_id": "aa0e8400-e29b-41d4-a716-446655440000", "lookback_seconds": 2592000, "metric_id": "990e8400-e29b-41d4-a716-446655440000", "name": "Checkout button color", "refresh_schedule_id": "cc0e8400-e29b-41d4-a716-446655440000", "scheduled_end_at": "2026-12-08T00:00:00Z", "subject_type_id": "880e8400-e29b-41d4-a716-446655440000", "tags": ["checkout"], "teams": ["growth"], "variants": [{"feature_flag_variant_id": "770e8400-e29b-41d4-a716-446655440001", "is_active": true, "is_fallback": true}], "warmup_seconds": 86400}, "id": "4b1f3c2e-8d5a-4f6b-9c7e-1a2b3c4d5e6f", "type": "bandits"}}
    When the request is sent
    Then the response status is 404 No bandit with this ID exists for the organization.

  @team:ddoghq/experimentation
  Scenario: Update bandit returns "OK" response
    Given operation "PatchBandit" enabled
    And operation "CreateBandit" enabled
    And there is a valid "feature_flag" in the system
    And there is a valid "environment" in the system
    And there is a valid "bandit" in the system
    And new "PatchBandit" request
    And request contains "bandit_id" parameter from "bandit.data.id"
    And body with value {"data": {"type": "bandits", "id": "{{ bandit.data.id }}", "attributes": {"name": "bandit-{{ unique_hash }}-renamed", "variants": [{"feature_flag_variant_id": "{{ feature_flag.data.attributes.variants[0].id }}"}, {"feature_flag_variant_id": "{{ feature_flag.data.attributes.variants[1].id }}", "is_fallback": true}]}}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.attributes.name" is equal to "bandit-{{ unique_hash }}-renamed"
    And the response "data.attributes.variants" has item with field "is_fallback" with value true

  @generated @skip @team:ddoghq/experimentation
  Scenario: Update bandit returns "Request body sent with a media type other than application/json or application/vnd.api+json." response
    Given operation "PatchBandit" enabled
    And new "PatchBandit" request
    And request contains "bandit_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"aggregation_window_seconds": 3600, "bayesian_prior": {"arm_standard_deviation": 100, "grand_mean": 0, "grand_mean_standard_deviation": 10000}, "datadog_flag_configuration": {"environment_id": "660e8400-e29b-41d4-a716-446655440000", "feature_flag_id": "550e8400-e29b-41d4-a716-446655440000", "targeting_rules": []}, "description": "Find the button color that maximizes checkout revenue.", "exposure_sql_model_id": "aa0e8400-e29b-41d4-a716-446655440000", "lookback_seconds": 2592000, "metric_id": "990e8400-e29b-41d4-a716-446655440000", "name": "Checkout button color", "refresh_schedule_id": "cc0e8400-e29b-41d4-a716-446655440000", "scheduled_end_at": "2026-12-08T00:00:00Z", "subject_type_id": "880e8400-e29b-41d4-a716-446655440000", "tags": ["checkout"], "teams": ["growth"], "variants": [{"feature_flag_variant_id": "770e8400-e29b-41d4-a716-446655440001", "is_active": true, "is_fallback": true}], "warmup_seconds": 86400}, "id": "4b1f3c2e-8d5a-4f6b-9c7e-1a2b3c4d5e6f", "type": "bandits"}}
    When the request is sent
    Then the response status is 415 Request body sent with a media type other than application/json or application/vnd.api+json.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Update bandit returns "The bandit's status doesn't let a requested attribute change (one error per attribute), the bandit moved to another flag during the edit, or a pending change request touches the flag's targeting rules." response
    Given operation "PatchBandit" enabled
    And new "PatchBandit" request
    And request contains "bandit_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"aggregation_window_seconds": 3600, "bayesian_prior": {"arm_standard_deviation": 100, "grand_mean": 0, "grand_mean_standard_deviation": 10000}, "datadog_flag_configuration": {"environment_id": "660e8400-e29b-41d4-a716-446655440000", "feature_flag_id": "550e8400-e29b-41d4-a716-446655440000", "targeting_rules": []}, "description": "Find the button color that maximizes checkout revenue.", "exposure_sql_model_id": "aa0e8400-e29b-41d4-a716-446655440000", "lookback_seconds": 2592000, "metric_id": "990e8400-e29b-41d4-a716-446655440000", "name": "Checkout button color", "refresh_schedule_id": "cc0e8400-e29b-41d4-a716-446655440000", "scheduled_end_at": "2026-12-08T00:00:00Z", "subject_type_id": "880e8400-e29b-41d4-a716-446655440000", "tags": ["checkout"], "teams": ["growth"], "variants": [{"feature_flag_variant_id": "770e8400-e29b-41d4-a716-446655440001", "is_active": true, "is_fallback": true}], "warmup_seconds": 86400}, "id": "4b1f3c2e-8d5a-4f6b-9c7e-1a2b3c4d5e6f", "type": "bandits"}}
    When the request is sent
    Then the response status is 409 The bandit's status doesn't let a requested attribute change (one error per attribute), the bandit moved to another flag during the edit, or a pending change request touches the flag's targeting rules.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Update experiment analysis plan attributes returns "Bad Request" response
    Given new "UpdateExperimentAnalysisPlanAttributes" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"bayesian_prior": {"degrees_of_freedom": null, "standard_deviation": 0.05}, "confidence_interval_method": "Bayesian", "confidence_level": 0.95, "cuped_lookback_period_days": 30, "experiment_auto_end_days": 0, "experiment_min_duration": 0, "experiment_min_sample_size": 0, "is_cuped_enabled": true, "is_multiple_testing_correction_enabled": false, "preferential_bonferroni_primary_metric_weight": 0.5, "target_duration_days": 14}, "id": "550e8400-e29b-41d4-a716-446655440000", "type": "analysis-plans"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/experimentation
  Scenario: Update experiment analysis plan attributes returns "Not Found" response
    Given new "UpdateExperimentAnalysisPlanAttributes" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"bayesian_prior": {"degrees_of_freedom": null, "standard_deviation": 0.05}, "confidence_interval_method": "Bayesian", "confidence_level": 0.95, "cuped_lookback_period_days": 30, "experiment_auto_end_days": 0, "experiment_min_duration": 0, "experiment_min_sample_size": 0, "is_cuped_enabled": true, "is_multiple_testing_correction_enabled": false, "preferential_bonferroni_primary_metric_weight": 0.5, "target_duration_days": 14}, "id": "550e8400-e29b-41d4-a716-446655440000", "type": "analysis-plans"}}
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/experimentation
  Scenario: Update experiment analysis plan attributes returns "OK" response
    Given new "UpdateExperimentAnalysisPlanAttributes" request
    And there is a valid "experiment" in the system
    And request contains "experiment_id" parameter from "experiment.data.id"
    And body with value {"data": {"type": "analysis-plans", "id": "{{ experiment.data.id }}", "attributes": {"confidence_level": 0.9}}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.id" has the same value as "experiment.data.id"
    And the response "data.attributes.confidence_level" is equal to 0.9

  @generated @skip @team:ddoghq/experimentation
  Scenario: Update experiment analysis plan attributes returns "Request body sent with a media type other than application/json or application/vnd.api+json." response
    Given new "UpdateExperimentAnalysisPlanAttributes" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"bayesian_prior": {"degrees_of_freedom": null, "standard_deviation": 0.05}, "confidence_interval_method": "Bayesian", "confidence_level": 0.95, "cuped_lookback_period_days": 30, "experiment_auto_end_days": 0, "experiment_min_duration": 0, "experiment_min_sample_size": 0, "is_cuped_enabled": true, "is_multiple_testing_correction_enabled": false, "preferential_bonferroni_primary_metric_weight": 0.5, "target_duration_days": 14}, "id": "550e8400-e29b-41d4-a716-446655440000", "type": "analysis-plans"}}
    When the request is sent
    Then the response status is 415 Request body sent with a media type other than application/json or application/vnd.api+json.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Update experiment analysis plan attributes returns "The requested change conflicts with settings locked by the experiment protocol." response
    Given new "UpdateExperimentAnalysisPlanAttributes" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"bayesian_prior": {"degrees_of_freedom": null, "standard_deviation": 0.05}, "confidence_interval_method": "Bayesian", "confidence_level": 0.95, "cuped_lookback_period_days": 30, "experiment_auto_end_days": 0, "experiment_min_duration": 0, "experiment_min_sample_size": 0, "is_cuped_enabled": true, "is_multiple_testing_correction_enabled": false, "preferential_bonferroni_primary_metric_weight": 0.5, "target_duration_days": 14}, "id": "550e8400-e29b-41d4-a716-446655440000", "type": "analysis-plans"}}
    When the request is sent
    Then the response status is 409 The requested change conflicts with settings locked by the experiment protocol.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Update experiment holdout evaluation order returns "Invalid order. Supply a non-empty list of distinct UUIDs for the complete managed selective set." response
    Given new "UpdateExperimentHoldoutOrder" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"holdout_ids": ["f1f2f3f4-0000-0000-0000-000000000000", "f2f3f4f5-0000-0000-0000-000000000000"]}, "type": "experiment-holdout-orders"}}
    When the request is sent
    Then the response status is 400 Invalid order. Supply a non-empty list of distinct UUIDs for the complete managed selective set.

  @team:ddoghq/experimentation
  Scenario: Update experiment holdout evaluation order returns "OK" response
    Given there is a valid "feature_flag" in the system
    And there is a valid "environment" in the system
    And there is a valid "experiment_subject_type" in the system
    And there is a valid "experiment_metric" in the system
    And there is a valid "configured_experiment" in the system
    And there is a valid "holdout_with_experiment" in the system
    And new "UpdateExperimentHoldoutOrder" request
    And request contains "experiment_id" parameter from "configured_experiment.data.id"
    And body with value {"data": {"attributes": {"holdout_ids": ["{{ holdout_with_experiment.data.id }}"]}, "type": "experiment-holdout-orders"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data[0].type" is equal to "experiment-holdouts"

  @generated @skip @team:ddoghq/experimentation
  Scenario: Update experiment holdout evaluation order returns "Request body sent with a media type other than `application/json` or `application/vnd.api+json`." response
    Given new "UpdateExperimentHoldoutOrder" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"holdout_ids": ["f1f2f3f4-0000-0000-0000-000000000000", "f2f3f4f5-0000-0000-0000-000000000000"]}, "type": "experiment-holdout-orders"}}
    When the request is sent
    Then the response status is 415 Request body sent with a media type other than `application/json` or `application/vnd.api+json`.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Update experiment holdout evaluation order returns "The experiment or a referenced holdout was not found." response
    Given new "UpdateExperimentHoldoutOrder" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"holdout_ids": ["f1f2f3f4-0000-0000-0000-000000000000", "f2f3f4f5-0000-0000-0000-000000000000"]}, "type": "experiment-holdout-orders"}}
    When the request is sent
    Then the response status is 404 The experiment or a referenced holdout was not found.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Update experiment holdout evaluation order returns "The requested order conflicts with the current experiment state or membership set." response
    Given new "UpdateExperimentHoldoutOrder" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"holdout_ids": ["f1f2f3f4-0000-0000-0000-000000000000", "f2f3f4f5-0000-0000-0000-000000000000"]}, "type": "experiment-holdout-orders"}}
    When the request is sent
    Then the response status is 409 The requested order conflicts with the current experiment state or membership set.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Update experiment metric group returns "Bad Request" response
    Given new "UpdateExperimentMetricGroup" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    And request contains "metric_group_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"metrics": [{"metric_id": "550e8400-e29b-41d4-a716-446655440021"}], "name": "Reliability"}, "id": "550e8400-e29b-41d4-a716-446655440022", "type": "experiment-metric-groups"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/experimentation
  Scenario: Update experiment metric group returns "Conflict" response
    Given new "UpdateExperimentMetricGroup" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    And request contains "metric_group_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"metrics": [{"metric_id": "550e8400-e29b-41d4-a716-446655440021"}], "name": "Reliability"}, "id": "550e8400-e29b-41d4-a716-446655440022", "type": "experiment-metric-groups"}}
    When the request is sent
    Then the response status is 409 Conflict

  @generated @skip @team:ddoghq/experimentation
  Scenario: Update experiment metric group returns "Not Found" response
    Given new "UpdateExperimentMetricGroup" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    And request contains "metric_group_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"metrics": [{"metric_id": "550e8400-e29b-41d4-a716-446655440021"}], "name": "Reliability"}, "id": "550e8400-e29b-41d4-a716-446655440022", "type": "experiment-metric-groups"}}
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/experimentation
  Scenario: Update experiment metric group returns "OK" response
    Given new "UpdateExperimentMetricGroup" request
    And there is a valid "experiment_metric" in the system
    And there is a valid "experiment" in the system
    And there is a valid "experiment_metric_group" in the system
    And request contains "experiment_id" parameter from "experiment.data.id"
    And request contains "metric_group_id" parameter from "experiment_metric_group.data.id"
    And body with value {"data": {"type": "experiment-metric-groups", "id": "{{ experiment_metric_group.data.id }}", "attributes": {"name": "ex-{{ unique_hash }} updated"}}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.attributes.name" is equal to "ex-{{ unique_hash }} updated"

  @generated @skip @team:ddoghq/experimentation
  Scenario: Update experiment metric group returns "Request body sent with a media type other than application/json or application/vnd.api+json." response
    Given new "UpdateExperimentMetricGroup" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    And request contains "metric_group_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"metrics": [{"metric_id": "550e8400-e29b-41d4-a716-446655440021"}], "name": "Reliability"}, "id": "550e8400-e29b-41d4-a716-446655440022", "type": "experiment-metric-groups"}}
    When the request is sent
    Then the response status is 415 Request body sent with a media type other than application/json or application/vnd.api+json.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Update experiment protocol returns "Invalid request or protocol settings." response
    Given new "PatchExperimentProtocol" request
    And request contains "protocol_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"analysis_plan": {"compute_cuped": null, "confidence_interval_method": null, "confidence_level": null, "multiple_testing_correction_method": null}, "assignment_source_default_properties": [{}], "assignment_source_id": null, "default_duration_days": null, "description": null, "enforcement": {"confidence_interval_method": null, "confidence_level": null, "cuped_calculation": null, "default_duration": null, "environment": null, "flag_source": null, "multiple_testing_correction": null, "notifications": null, "primary_metric": null, "secondary_metrics": null, "split_by_exploration_dimensions": null, "subject_type": null, "targeting_rules": null, "traffic_exposure": null, "warehouse_exposure_source": null}, "environment_id": null, "exposure_schedule": {"autostart": null, "guardrail_triggered_action": null, "rollout_steps": [{"grouped_step_index": null, "interval_ms": null}], "selection_interval_ms": null, "strategy": null}, "is_duration_required_to_start": false, "is_equal_split_enforced": false, "is_metric_limit_enabled": false, "is_minimum_duration_enabled": false, "metric_groups": [{"metrics": [{"metric_id": "550e8400-e29b-41d4-a716-446655440000"}]}], "metric_limit": null, "migration_metadata": null, "minimum_duration_unit": null, "minimum_duration_value": null, "name": "Checkout conversion", "primary_metric_id": null, "subject_type_id": null, "targeting_rules": [{"conditions": [{"saved_filter_id": null, "value": []}]}]}, "id": "550e8400-e29b-41d4-a716-446655440000", "type": "protocols"}}
    When the request is sent
    Then the response status is 400 Invalid request or protocol settings.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Update experiment protocol returns "No protocol with this ID exists in the organization." response
    Given new "PatchExperimentProtocol" request
    And request contains "protocol_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"analysis_plan": {"compute_cuped": null, "confidence_interval_method": null, "confidence_level": null, "multiple_testing_correction_method": null}, "assignment_source_default_properties": [{}], "assignment_source_id": null, "default_duration_days": null, "description": null, "enforcement": {"confidence_interval_method": null, "confidence_level": null, "cuped_calculation": null, "default_duration": null, "environment": null, "flag_source": null, "multiple_testing_correction": null, "notifications": null, "primary_metric": null, "secondary_metrics": null, "split_by_exploration_dimensions": null, "subject_type": null, "targeting_rules": null, "traffic_exposure": null, "warehouse_exposure_source": null}, "environment_id": null, "exposure_schedule": {"autostart": null, "guardrail_triggered_action": null, "rollout_steps": [{"grouped_step_index": null, "interval_ms": null}], "selection_interval_ms": null, "strategy": null}, "is_duration_required_to_start": false, "is_equal_split_enforced": false, "is_metric_limit_enabled": false, "is_minimum_duration_enabled": false, "metric_groups": [{"metrics": [{"metric_id": "550e8400-e29b-41d4-a716-446655440000"}]}], "metric_limit": null, "migration_metadata": null, "minimum_duration_unit": null, "minimum_duration_value": null, "name": "Checkout conversion", "primary_metric_id": null, "subject_type_id": null, "targeting_rules": [{"conditions": [{"saved_filter_id": null, "value": []}]}]}, "id": "550e8400-e29b-41d4-a716-446655440000", "type": "protocols"}}
    When the request is sent
    Then the response status is 404 No protocol with this ID exists in the organization.

  @team:ddoghq/experimentation
  Scenario: Update experiment protocol returns "OK" response
    Given new "PatchExperimentProtocol" request
    And there is a valid "experiment_protocol" in the system
    And request contains "protocol_id" parameter from "experiment_protocol.data.id"
    And body with value {"data": {"type": "protocols", "id": "{{ experiment_protocol.data.id }}", "attributes": {"description": "Updated protocol description."}}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.attributes.description" is equal to "Updated protocol description."
    And the response "data.attributes.status" is equal to "DRAFT"

  @generated @skip @team:ddoghq/experimentation
  Scenario: Update experiment protocol returns "The protocol is archived, a published protocol receives settings changes, or the name is already in use." response
    Given new "PatchExperimentProtocol" request
    And request contains "protocol_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"analysis_plan": {"compute_cuped": null, "confidence_interval_method": null, "confidence_level": null, "multiple_testing_correction_method": null}, "assignment_source_default_properties": [{}], "assignment_source_id": null, "default_duration_days": null, "description": null, "enforcement": {"confidence_interval_method": null, "confidence_level": null, "cuped_calculation": null, "default_duration": null, "environment": null, "flag_source": null, "multiple_testing_correction": null, "notifications": null, "primary_metric": null, "secondary_metrics": null, "split_by_exploration_dimensions": null, "subject_type": null, "targeting_rules": null, "traffic_exposure": null, "warehouse_exposure_source": null}, "environment_id": null, "exposure_schedule": {"autostart": null, "guardrail_triggered_action": null, "rollout_steps": [{"grouped_step_index": null, "interval_ms": null}], "selection_interval_ms": null, "strategy": null}, "is_duration_required_to_start": false, "is_equal_split_enforced": false, "is_metric_limit_enabled": false, "is_minimum_duration_enabled": false, "metric_groups": [{"metrics": [{"metric_id": "550e8400-e29b-41d4-a716-446655440000"}]}], "metric_limit": null, "migration_metadata": null, "minimum_duration_unit": null, "minimum_duration_value": null, "name": "Checkout conversion", "primary_metric_id": null, "subject_type_id": null, "targeting_rules": [{"conditions": [{"saved_filter_id": null, "value": []}]}]}, "id": "550e8400-e29b-41d4-a716-446655440000", "type": "protocols"}}
    When the request is sent
    Then the response status is 409 The protocol is archived, a published protocol receives settings changes, or the name is already in use.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Update experiment protocol returns "Unsupported request content type." response
    Given new "PatchExperimentProtocol" request
    And request contains "protocol_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"analysis_plan": {"compute_cuped": null, "confidence_interval_method": null, "confidence_level": null, "multiple_testing_correction_method": null}, "assignment_source_default_properties": [{}], "assignment_source_id": null, "default_duration_days": null, "description": null, "enforcement": {"confidence_interval_method": null, "confidence_level": null, "cuped_calculation": null, "default_duration": null, "environment": null, "flag_source": null, "multiple_testing_correction": null, "notifications": null, "primary_metric": null, "secondary_metrics": null, "split_by_exploration_dimensions": null, "subject_type": null, "targeting_rules": null, "traffic_exposure": null, "warehouse_exposure_source": null}, "environment_id": null, "exposure_schedule": {"autostart": null, "guardrail_triggered_action": null, "rollout_steps": [{"grouped_step_index": null, "interval_ms": null}], "selection_interval_ms": null, "strategy": null}, "is_duration_required_to_start": false, "is_equal_split_enforced": false, "is_metric_limit_enabled": false, "is_minimum_duration_enabled": false, "metric_groups": [{"metrics": [{"metric_id": "550e8400-e29b-41d4-a716-446655440000"}]}], "metric_limit": null, "migration_metadata": null, "minimum_duration_unit": null, "minimum_duration_value": null, "name": "Checkout conversion", "primary_metric_id": null, "subject_type_id": null, "targeting_rules": [{"conditions": [{"saved_filter_id": null, "value": []}]}]}, "id": "550e8400-e29b-41d4-a716-446655440000", "type": "protocols"}}
    When the request is sent
    Then the response status is 415 Unsupported request content type.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Update exposure SQL model returns "Malformed exposure SQL model ID, malformed body, validation failure, or the SQL was rejected by the warehouse validator." response
    Given new "UpdateExposureSQLModel" request
    And request contains "exposure_sql_model_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"date_partition_column": null, "experiment_column": "experiment_id", "name": "Exposure events", "properties": [{"column_name": "country", "column_type": "STRING", "description": null, "name": "country"}], "sql": "SELECT user_id, experiment_id, variant, exposed_at, country FROM analytics.exposures", "subject_types": [{"column_name": "user_id", "subject_type_id": "550e8400-e29b-41d4-a716-446655440010"}], "timestamp_column": "exposed_at", "variant_column": "variant"}, "type": "exposure-sql-models"}}
    When the request is sent
    Then the response status is 400 Malformed exposure SQL model ID, malformed body, validation failure, or the SQL was rejected by the warehouse validator.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Update exposure SQL model returns "No exposure SQL model with this ID exists for the organization." response
    Given new "UpdateExposureSQLModel" request
    And request contains "exposure_sql_model_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"date_partition_column": null, "experiment_column": "experiment_id", "name": "Exposure events", "properties": [{"column_name": "country", "column_type": "STRING", "description": null, "name": "country"}], "sql": "SELECT user_id, experiment_id, variant, exposed_at, country FROM analytics.exposures", "subject_types": [{"column_name": "user_id", "subject_type_id": "550e8400-e29b-41d4-a716-446655440010"}], "timestamp_column": "exposed_at", "variant_column": "variant"}, "type": "exposure-sql-models"}}
    When the request is sent
    Then the response status is 404 No exposure SQL model with this ID exists for the organization.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Update exposure SQL model returns "OK" response
    Given new "UpdateExposureSQLModel" request
    And request contains "exposure_sql_model_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"date_partition_column": null, "experiment_column": "experiment_id", "name": "Exposure events", "properties": [{"column_name": "country", "column_type": "STRING", "description": null, "name": "country"}], "sql": "SELECT user_id, experiment_id, variant, exposed_at, country FROM analytics.exposures", "subject_types": [{"column_name": "user_id", "subject_type_id": "550e8400-e29b-41d4-a716-446655440010"}], "timestamp_column": "exposed_at", "variant_column": "variant"}, "type": "exposure-sql-models"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/experimentation
  Scenario: Update exposure SQL model returns "Request body sent with a media type other than application/json or application/vnd.api+json." response
    Given new "UpdateExposureSQLModel" request
    And request contains "exposure_sql_model_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"date_partition_column": null, "experiment_column": "experiment_id", "name": "Exposure events", "properties": [{"column_name": "country", "column_type": "STRING", "description": null, "name": "country"}], "sql": "SELECT user_id, experiment_id, variant, exposed_at, country FROM analytics.exposures", "subject_types": [{"column_name": "user_id", "subject_type_id": "550e8400-e29b-41d4-a716-446655440010"}], "timestamp_column": "exposed_at", "variant_column": "variant"}, "type": "exposure-sql-models"}}
    When the request is sent
    Then the response status is 415 Request body sent with a media type other than application/json or application/vnd.api+json.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Update exposure SQL model returns "The write collided with an existing record for the organization." response
    Given new "UpdateExposureSQLModel" request
    And request contains "exposure_sql_model_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"date_partition_column": null, "experiment_column": "experiment_id", "name": "Exposure events", "properties": [{"column_name": "country", "column_type": "STRING", "description": null, "name": "country"}], "sql": "SELECT user_id, experiment_id, variant, exposed_at, country FROM analytics.exposures", "subject_types": [{"column_name": "user_id", "subject_type_id": "550e8400-e29b-41d4-a716-446655440010"}], "timestamp_column": "exposed_at", "variant_column": "variant"}, "type": "exposure-sql-models"}}
    When the request is sent
    Then the response status is 409 The write collided with an existing record for the organization.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Update holdout analysis plan returns "A required analysis phase is unavailable." response
    Given new "UpdateHoldoutAnalysisPlan" request
    And request contains "holdout_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"bayesian_prior": {"degrees_of_freedom": null, "standard_deviation": 0.05}, "confidence_interval_method": "Bayesian", "confidence_level": 0.95, "is_cuped_enabled": true, "is_multiple_testing_correction_enabled": false, "preferential_bonferroni_primary_metric_weight": 0.5}, "id": "f1f2f3f4-0000-0000-0000-000000000000", "type": "analysis-plans"}}
    When the request is sent
    Then the response status is 409 A required analysis phase is unavailable.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Update holdout analysis plan returns "Invalid setting, empty patch, or request body ID mismatch (`data.id` must match `holdout_id`)." response
    Given new "UpdateHoldoutAnalysisPlan" request
    And request contains "holdout_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"bayesian_prior": {"degrees_of_freedom": null, "standard_deviation": 0.05}, "confidence_interval_method": "Bayesian", "confidence_level": 0.95, "is_cuped_enabled": true, "is_multiple_testing_correction_enabled": false, "preferential_bonferroni_primary_metric_weight": 0.5}, "id": "f1f2f3f4-0000-0000-0000-000000000000", "type": "analysis-plans"}}
    When the request is sent
    Then the response status is 400 Invalid setting, empty patch, or request body ID mismatch (`data.id` must match `holdout_id`).

  @generated @skip @team:ddoghq/experimentation
  Scenario: Update holdout analysis plan returns "No holdout with this ID exists for the organization." response
    Given new "UpdateHoldoutAnalysisPlan" request
    And request contains "holdout_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"bayesian_prior": {"degrees_of_freedom": null, "standard_deviation": 0.05}, "confidence_interval_method": "Bayesian", "confidence_level": 0.95, "is_cuped_enabled": true, "is_multiple_testing_correction_enabled": false, "preferential_bonferroni_primary_metric_weight": 0.5}, "id": "f1f2f3f4-0000-0000-0000-000000000000", "type": "analysis-plans"}}
    When the request is sent
    Then the response status is 404 No holdout with this ID exists for the organization.

  @team:ddoghq/experimentation
  Scenario: Update holdout analysis plan returns "OK" response
    Given there is a valid "experiment_subject_type" in the system
    And there is a valid "experiment_metric" in the system
    And there is a valid "holdout" in the system
    And new "UpdateHoldoutAnalysisPlan" request
    And request contains "holdout_id" parameter from "holdout.data.id"
    And body with value {"data": {"attributes": {"confidence_level": 0.9, "is_cuped_enabled": true}, "id": "{{ holdout.data.id }}", "type": "analysis-plans"}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.id" has the same value as "holdout.data.id"
    And the response "data.attributes.confidence_level" is equal to 0.9

  @generated @skip @team:ddoghq/experimentation
  Scenario: Update holdout analysis plan returns "Request body sent with a media type other than `application/json` or `application/vnd.api+json`." response
    Given new "UpdateHoldoutAnalysisPlan" request
    And request contains "holdout_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"bayesian_prior": {"degrees_of_freedom": null, "standard_deviation": 0.05}, "confidence_interval_method": "Bayesian", "confidence_level": 0.95, "is_cuped_enabled": true, "is_multiple_testing_correction_enabled": false, "preferential_bonferroni_primary_metric_weight": 0.5}, "id": "f1f2f3f4-0000-0000-0000-000000000000", "type": "analysis-plans"}}
    When the request is sent
    Then the response status is 415 Request body sent with a media type other than `application/json` or `application/vnd.api+json`.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Update metric SQL model returns "Malformed ID or body, validation failure, or the SQL was rejected by the warehouse validator." response
    Given new "UpdateMetricSQLModel" request
    And request contains "metric_sql_model_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"date_partition_column": null, "description": null, "measures": [{"column_name": "revenue", "column_type": "FLOAT", "description": null, "name": null}], "name": "Order facts", "properties": [{"column_name": "item_type", "column_type": "STRING", "description": null, "name": "item_type"}], "sql": "SELECT user_id, order_id, item_type, revenue, created_at FROM analytics.orders", "subject_types": [{"column_name": "user_id", "subject_type_id": "550e8400-e29b-41d4-a716-446655440010"}], "timestamp_column": "created_at"}, "type": "metric-sql-models"}}
    When the request is sent
    Then the response status is 400 Malformed ID or body, validation failure, or the SQL was rejected by the warehouse validator.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Update metric SQL model returns "No metric SQL model with this ID exists for the organization." response
    Given new "UpdateMetricSQLModel" request
    And request contains "metric_sql_model_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"date_partition_column": null, "description": null, "measures": [{"column_name": "revenue", "column_type": "FLOAT", "description": null, "name": null}], "name": "Order facts", "properties": [{"column_name": "item_type", "column_type": "STRING", "description": null, "name": "item_type"}], "sql": "SELECT user_id, order_id, item_type, revenue, created_at FROM analytics.orders", "subject_types": [{"column_name": "user_id", "subject_type_id": "550e8400-e29b-41d4-a716-446655440010"}], "timestamp_column": "created_at"}, "type": "metric-sql-models"}}
    When the request is sent
    Then the response status is 404 No metric SQL model with this ID exists for the organization.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Update metric SQL model returns "OK" response
    Given new "UpdateMetricSQLModel" request
    And request contains "metric_sql_model_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"date_partition_column": null, "description": null, "measures": [{"column_name": "revenue", "column_type": "FLOAT", "description": null, "name": null}], "name": "Order facts", "properties": [{"column_name": "item_type", "column_type": "STRING", "description": null, "name": "item_type"}], "sql": "SELECT user_id, order_id, item_type, revenue, created_at FROM analytics.orders", "subject_types": [{"column_name": "user_id", "subject_type_id": "550e8400-e29b-41d4-a716-446655440010"}], "timestamp_column": "created_at"}, "type": "metric-sql-models"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/experimentation
  Scenario: Update metric SQL model returns "The model is certified or managed by metric sync, or the update would remove a measure or property still used by an active metric." response
    Given new "UpdateMetricSQLModel" request
    And request contains "metric_sql_model_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"date_partition_column": null, "description": null, "measures": [{"column_name": "revenue", "column_type": "FLOAT", "description": null, "name": null}], "name": "Order facts", "properties": [{"column_name": "item_type", "column_type": "STRING", "description": null, "name": "item_type"}], "sql": "SELECT user_id, order_id, item_type, revenue, created_at FROM analytics.orders", "subject_types": [{"column_name": "user_id", "subject_type_id": "550e8400-e29b-41d4-a716-446655440010"}], "timestamp_column": "created_at"}, "type": "metric-sql-models"}}
    When the request is sent
    Then the response status is 409 The model is certified or managed by metric sync, or the update would remove a measure or property still used by an active metric.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Update metric collection returns "Bad Request" response
    Given new "UpdateMetricCollection" request
    And request contains "metric_collection_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"metrics": []}, "type": "metric-collections"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/experimentation
  Scenario: Update metric collection returns "Conflict" response
    Given new "UpdateMetricCollection" request
    And request contains "metric_collection_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"metrics": []}, "type": "metric-collections"}}
    When the request is sent
    Then the response status is 409 Conflict

  @generated @skip @team:ddoghq/experimentation
  Scenario: Update metric collection returns "Not Found" response
    Given new "UpdateMetricCollection" request
    And request contains "metric_collection_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"metrics": []}, "type": "metric-collections"}}
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/experimentation
  Scenario: Update metric collection returns "OK" response
    Given new "UpdateMetricCollection" request
    And there is a valid "experiment_metric_collection" in the system
    And request contains "metric_collection_id" parameter from "experiment_metric_collection.data.id"
    And body with value {"data": {"type": "metric-collections", "attributes": {"name": "ex-{{ unique_hash }} updated"}}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/experimentation
  Scenario: Update metric collection returns "Request body sent with a media type other than application/json or application/vnd.api+json." response
    Given new "UpdateMetricCollection" request
    And request contains "metric_collection_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"metrics": []}, "type": "metric-collections"}}
    When the request is sent
    Then the response status is 415 Request body sent with a media type other than application/json or application/vnd.api+json.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Update metric returns "Malformed ID or body, or validation failure." response
    Given new "UpdateMetric" request
    And request contains "metric_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"name": "Checkout conversion"}, "id": "550e8400-e29b-41d4-a716-446655440020", "type": "metrics"}}
    When the request is sent
    Then the response status is 400 Malformed ID or body, or validation failure.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Update metric returns "No metric with this ID exists for the organization." response
    Given new "UpdateMetric" request
    And request contains "metric_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"name": "Checkout conversion"}, "id": "550e8400-e29b-41d4-a716-446655440020", "type": "metrics"}}
    When the request is sent
    Then the response status is 404 No metric with this ID exists for the organization.

  @team:ddoghq/experimentation
  Scenario: Update metric returns "OK" response
    Given new "UpdateMetric" request
    And there is a valid "experiment_metric" in the system
    And request contains "metric_id" parameter from "experiment_metric.data.id"
    And body with value {"data": {"type": "metrics", "id": "{{ experiment_metric.data.id }}", "attributes": {"name": "ex-{{ unique_hash }} updated"}}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.attributes.name" is equal to "ex-{{ unique_hash }} updated"

  @generated @skip @team:ddoghq/experimentation
  Scenario: Update metric returns "Request body sent with a media type other than application/json or application/vnd.api+json." response
    Given new "UpdateMetric" request
    And request contains "metric_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"name": "Checkout conversion"}, "id": "550e8400-e29b-41d4-a716-446655440020", "type": "metrics"}}
    When the request is sent
    Then the response status is 415 Request body sent with a media type other than application/json or application/vnd.api+json.

  @generated @skip @team:ddoghq/experimentation
  Scenario: Update metric returns "The metric is imported, certified, or managed by metric sync, or another metric in this organization already uses one of these values." response
    Given new "UpdateMetric" request
    And request contains "metric_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"name": "Checkout conversion"}, "id": "550e8400-e29b-41d4-a716-446655440020", "type": "metrics"}}
    When the request is sent
    Then the response status is 409 The metric is imported, certified, or managed by metric sync, or another metric in this organization already uses one of these values.

  @generated @skip @team:ddoghq/experimentation
  Scenario: List metric SQL model property values returns "Malformed metric SQL model ID or property ID (not a valid UUID)." response
    Given new "ListMetricSQLModelPropertyValues" request
    And request contains "metric_sql_model_id" parameter from "REPLACE.ME"
    And request contains "property_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Malformed metric SQL model ID or property ID (not a valid UUID).

  @generated @skip @team:ddoghq/experimentation
  Scenario: List metric SQL model property values returns "No metric SQL model with this ID exists for the organization, or the property does not belong to it." response
    Given new "ListMetricSQLModelPropertyValues" request
    And request contains "metric_sql_model_id" parameter from "REPLACE.ME"
    And request contains "property_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 No metric SQL model with this ID exists for the organization, or the property does not belong to it.

  @generated @skip @team:ddoghq/experimentation
  Scenario: List metric SQL model property values returns "OK" response
    Given new "ListMetricSQLModelPropertyValues" request
    And request contains "metric_sql_model_id" parameter from "REPLACE.ME"
    And request contains "property_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK
