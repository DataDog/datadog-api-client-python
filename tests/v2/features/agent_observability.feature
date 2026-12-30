@endpoint(agent-observability) @endpoint(agent-observability-v2)
Feature: Agent Observability
  Manage Agent Observability spans, data, projects, datasets, dataset
  records, experiments, prompts, and annotations.

  Background:
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "AgentObservability" API

  @skip @team:ddoghq/ml-observability
  Scenario: Add a display_block interaction returns "Created" response
    Given new "CreateLLMObsAnnotationQueueInteractions" request
    And request contains "queue_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"interactions": [{"type": "display_block", "display_block": [{"type": "markdown", "content": "## Triage Instructions"}]}]}, "type": "interactions"}}
    When the request is sent
    Then the response status is 201 Created

  @skip @team:ddoghq/ml-observability
  Scenario: Add a display_block interaction with an image block missing url returns "Bad Request" response
    Given new "CreateLLMObsAnnotationQueueInteractions" request
    And request contains "queue_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"interactions": [{"type": "display_block", "display_block": [{"type": "image"}]}]}, "type": "interactions"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Add annotation queue interactions returns "Bad Request" response
    Given new "CreateLLMObsAnnotationQueueInteractions" request
    And request contains "queue_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"interactions": [{"content_id": "trace-abc-123", "type": "trace"}]}, "type": "interactions"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Add annotation queue interactions returns "Created" response
    Given new "CreateLLMObsAnnotationQueueInteractions" request
    And request contains "queue_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"interactions": [{"content_id": "trace-abc-123", "type": "trace"}]}, "type": "interactions"}}
    When the request is sent
    Then the response status is 201 Created

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Add annotation queue interactions returns "Not Found" response
    Given new "CreateLLMObsAnnotationQueueInteractions" request
    And request contains "queue_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"interactions": [{"content_id": "trace-abc-123", "type": "trace"}]}, "type": "interactions"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Aggregate Agent Observability experimentation returns "Bad Request" response
    Given new "AggregateLLMObsExperimentation" request
    And body with value {"data": {"attributes": {"aggregate": {"compute": [{"metric": "score_value", "name": "avg_faithfulness"}], "dataset_version": null, "group_by": [{"field": "span_id"}], "indexes": ["experiment-evals"], "limit": 1000, "search": {"query": "@experiment_id:3fd6b5e0-8910-4b1c-a7d0-5b84de329012"}, "time": {"from": 1705312200000, "to": 1705315800000}}}, "type": "experimentation"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Aggregate Agent Observability experimentation returns "OK" response
    Given new "AggregateLLMObsExperimentation" request
    And body with value {"data": {"attributes": {"aggregate": {"compute": [{"metric": "score_value", "name": "avg_faithfulness"}], "dataset_version": null, "group_by": [{"field": "span_id"}], "indexes": ["experiment-evals"], "limit": 1000, "search": {"query": "@experiment_id:3fd6b5e0-8910-4b1c-a7d0-5b84de329012"}, "time": {"from": 1705312200000, "to": 1705315800000}}}, "type": "experimentation"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Append records to an Agent Observability dataset returns "Bad Request" response
    Given new "CreateLLMObsDatasetRecords" request
    And request contains "project_id" parameter from "REPLACE.ME"
    And request contains "dataset_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"records": [{"expected_output": null, "input": null}]}, "type": "datasets"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Append records to an Agent Observability dataset returns "Created" response
    Given new "CreateLLMObsDatasetRecords" request
    And request contains "project_id" parameter from "REPLACE.ME"
    And request contains "dataset_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"records": [{"expected_output": null, "input": null}]}, "type": "datasets"}}
    When the request is sent
    Then the response status is 201 Created

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Append records to an Agent Observability dataset returns "Not Found" response
    Given new "CreateLLMObsDatasetRecords" request
    And request contains "project_id" parameter from "REPLACE.ME"
    And request contains "dataset_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"records": [{"expected_output": null, "input": null}]}, "type": "datasets"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Append records to an Agent Observability dataset returns "OK" response
    Given new "CreateLLMObsDatasetRecords" request
    And request contains "project_id" parameter from "REPLACE.ME"
    And request contains "dataset_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"records": [{"expected_output": null, "input": null}]}, "type": "datasets"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Batch update Agent Observability dataset records returns "Bad Request" response
    Given new "BatchUpdateLLMObsDataset" request
    And request contains "project_id" parameter from "REPLACE.ME"
    And request contains "dataset_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"create_new_version": true, "delete_records": [], "insert_records": [{"expected_output": null, "id": "rec-7c3f5a1b-9e2d-4f8a-b1c6-3d7e9f0a2b4c", "input": null, "tag_operations": {"add": [], "remove": [], "set": []}, "tags": []}], "tags": [], "update_records": [{"expected_output": null, "id": "rec-7c3f5a1b-9e2d-4f8a-b1c6-3d7e9f0a2b4c", "input": null, "tag_operations": {"add": [], "remove": [], "set": []}}]}, "id": "9f64e5c7-dc5a-45c8-a17c-1b85f0bec97d", "type": "datasets"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Batch update Agent Observability dataset records returns "Not Found" response
    Given new "BatchUpdateLLMObsDataset" request
    And request contains "project_id" parameter from "REPLACE.ME"
    And request contains "dataset_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"create_new_version": true, "delete_records": [], "insert_records": [{"expected_output": null, "id": "rec-7c3f5a1b-9e2d-4f8a-b1c6-3d7e9f0a2b4c", "input": null, "tag_operations": {"add": [], "remove": [], "set": []}, "tags": []}], "tags": [], "update_records": [{"expected_output": null, "id": "rec-7c3f5a1b-9e2d-4f8a-b1c6-3d7e9f0a2b4c", "input": null, "tag_operations": {"add": [], "remove": [], "set": []}}]}, "id": "9f64e5c7-dc5a-45c8-a17c-1b85f0bec97d", "type": "datasets"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Batch update Agent Observability dataset records returns "OK" response
    Given new "BatchUpdateLLMObsDataset" request
    And request contains "project_id" parameter from "REPLACE.ME"
    And request contains "dataset_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"create_new_version": true, "delete_records": [], "insert_records": [{"expected_output": null, "id": "rec-7c3f5a1b-9e2d-4f8a-b1c6-3d7e9f0a2b4c", "input": null, "tag_operations": {"add": [], "remove": [], "set": []}, "tags": []}], "tags": [], "update_records": [{"expected_output": null, "id": "rec-7c3f5a1b-9e2d-4f8a-b1c6-3d7e9f0a2b4c", "input": null, "tag_operations": {"add": [], "remove": [], "set": []}}]}, "id": "9f64e5c7-dc5a-45c8-a17c-1b85f0bec97d", "type": "datasets"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Batch update Agent Observability dataset records returns "Payload Too Large" response
    Given new "BatchUpdateLLMObsDataset" request
    And request contains "project_id" parameter from "REPLACE.ME"
    And request contains "dataset_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"create_new_version": true, "delete_records": [], "insert_records": [{"expected_output": null, "id": "rec-7c3f5a1b-9e2d-4f8a-b1c6-3d7e9f0a2b4c", "input": null, "tag_operations": {"add": [], "remove": [], "set": []}, "tags": []}], "tags": [], "update_records": [{"expected_output": null, "id": "rec-7c3f5a1b-9e2d-4f8a-b1c6-3d7e9f0a2b4c", "input": null, "tag_operations": {"add": [], "remove": [], "set": []}}]}, "id": "9f64e5c7-dc5a-45c8-a17c-1b85f0bec97d", "type": "datasets"}}
    When the request is sent
    Then the response status is 413 Payload Too Large

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Create a new Agent Observability prompt version returns "Bad Request" response
    Given new "CreateLLMObsPromptVersion" request
    And request contains "prompt_id" parameter from "REPLACE.ME"
    And body with value {% raw %}{"data": {"type": "prompt-template-versions", "attributes": {"template": "You are a helpful assistant for {{audience}}.", "config": {"model": "provider-model", "temperature": 0.2, "response_format": {"type": "json_object"}}, "labels": ["production"], "env_ids": []}}}{% endraw %}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Create a new Agent Observability prompt version returns "Not Found" response
    Given new "CreateLLMObsPromptVersion" request
    And request contains "prompt_id" parameter from "REPLACE.ME"
    And body with value {% raw %}{"data": {"type": "prompt-template-versions", "attributes": {"template": "You are a helpful assistant for {{audience}}.", "config": {"model": "provider-model", "temperature": 0.2, "response_format": {"type": "json_object"}}, "labels": ["production"], "env_ids": []}}}{% endraw %}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Create a new Agent Observability prompt version returns "OK" response
    Given new "CreateLLMObsPromptVersion" request
    And request contains "prompt_id" parameter from "REPLACE.ME"
    And body with value {% raw %}{"data": {"type": "prompt-template-versions", "attributes": {"template": "You are a helpful assistant for {{audience}}.", "config": {"model": "provider-model", "temperature": 0.2, "response_format": {"type": "json_object"}}, "labels": ["production"], "env_ids": []}}}{% endraw %}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Create an Agent Observability annotation queue returns "Bad Request" response
    Given new "CreateLLMObsAnnotationQueue" request
    And body with value {"data": {"attributes": {"annotation_schema": {"label_schemas": [{"description": "Rating of the response quality.", "has_assessment": false, "has_reasoning": false, "id": "abc-123", "is_assessment": false, "is_integer": false, "is_required": true, "max": 5.0, "min": 0.0, "name": "quality", "type": "score", "values": ["good", "bad", "neutral"]}]}, "description": "Queue for annotating customer support traces", "name": "My annotation queue", "project_id": "00000000-0000-0000-0000-000000000002", "restrict_to_assignees": false, "restrict_to_reviewers": true, "reviewer_emails": ["reviewer@example.com"]}, "type": "queues"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Create an Agent Observability annotation queue returns "Created" response
    Given new "CreateLLMObsAnnotationQueue" request
    And body with value {"data": {"attributes": {"annotation_schema": {"label_schemas": [{"description": "Rating of the response quality.", "has_assessment": false, "has_reasoning": false, "id": "abc-123", "is_assessment": false, "is_integer": false, "is_required": true, "max": 5.0, "min": 0.0, "name": "quality", "type": "score", "values": ["good", "bad", "neutral"]}]}, "description": "Queue for annotating customer support traces", "name": "My annotation queue", "project_id": "00000000-0000-0000-0000-000000000002", "restrict_to_assignees": false, "restrict_to_reviewers": true, "reviewer_emails": ["reviewer@example.com"]}, "type": "queues"}}
    When the request is sent
    Then the response status is 201 Created

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Create an Agent Observability experiment returns "Bad Request" response
    Given new "CreateLLMObsExperiment" request
    And body with value {"data": {"attributes": {"dataset_id": "9f64e5c7-dc5a-45c8-a17c-1b85f0bec97d", "name": "My Experiment v1", "parent_experiment_id": "3fd6b5e0-8910-4b1c-a7d0-5b84de329012", "project_id": "a33671aa-24fd-4dcd-9b33-a8ec7dde7751"}, "type": "experiments"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Create an Agent Observability experiment returns "Created" response
    Given new "CreateLLMObsExperiment" request
    And body with value {"data": {"attributes": {"dataset_id": "9f64e5c7-dc5a-45c8-a17c-1b85f0bec97d", "name": "My Experiment v1", "parent_experiment_id": "3fd6b5e0-8910-4b1c-a7d0-5b84de329012", "project_id": "a33671aa-24fd-4dcd-9b33-a8ec7dde7751"}, "type": "experiments"}}
    When the request is sent
    Then the response status is 201 Created

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Create an Agent Observability experiment returns "OK" response
    Given new "CreateLLMObsExperiment" request
    And body with value {"data": {"attributes": {"dataset_id": "9f64e5c7-dc5a-45c8-a17c-1b85f0bec97d", "name": "My Experiment v1", "parent_experiment_id": "3fd6b5e0-8910-4b1c-a7d0-5b84de329012", "project_id": "a33671aa-24fd-4dcd-9b33-a8ec7dde7751"}, "type": "experiments"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Create an Agent Observability prompt returns "Bad Request" response
    Given new "CreateLLMObsPrompt" request
    And body with value {% raw %}{"data": {"type": "prompt-templates", "attributes": {"prompt_id": "customer-support-assistant", "template": "You are a helpful assistant for {{audience}}.", "config": {"model": "provider-model", "temperature": 0.2, "response_format": {"type": "json_object"}}, "labels": ["production"], "env_ids": []}}}{% endraw %}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Create an Agent Observability prompt returns "Conflict" response
    Given new "CreateLLMObsPrompt" request
    And body with value {% raw %}{"data": {"type": "prompt-templates", "attributes": {"prompt_id": "customer-support-assistant", "template": "You are a helpful assistant for {{audience}}.", "config": {"model": "provider-model", "temperature": 0.2, "response_format": {"type": "json_object"}}, "labels": ["production"], "env_ids": []}}}{% endraw %}
    When the request is sent
    Then the response status is 409 Conflict

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Create an Agent Observability prompt returns "OK" response
    Given new "CreateLLMObsPrompt" request
    And body with value {% raw %}{"data": {"type": "prompt-templates", "attributes": {"prompt_id": "customer-support-assistant", "template": "You are a helpful assistant for {{audience}}.", "config": {"model": "provider-model", "temperature": 0.2, "response_format": {"type": "json_object"}}, "labels": ["production"], "env_ids": []}}}{% endraw %}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Create or update a custom evaluator configuration returns "Bad Request" response
    Given new "UpdateLLMObsCustomEvalConfig" request
    And request contains "eval_name" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"category": "Custom", "eval_name": "my-custom-evaluator", "llm_judge_config": {"assessment_criteria": {"max_threshold": 1.0, "min_threshold": 0.7, "pass_values": ["pass", "yes"], "pass_when": true}, "context_query": "@input.context", "inference_params": {"frequency_penalty": 0.0, "max_tokens": 1024, "presence_penalty": 0.0, "temperature": 0.7, "top_k": 50, "top_p": 1.0}, "last_used_library_prompt_template_name": "sentiment-analysis-v1", "modified_library_prompt_template": false, "output_schema": null, "parsing_type": "structured_output", "prompt_template": [{"content": "Rate the quality of the following response:", "contents": [{"type": "text", "value": {"text": "What is the sentiment of this review?", "tool_call": {"arguments": "{\"location\": \"San Francisco\"}", "id": "call_abc123", "name": "get_weather", "type": "function"}, "tool_call_result": {"name": "get_weather", "result": "sunny, 72F", "tool_id": "call_abc123", "type": "function"}}}], "role": "user"}], "target_query": "@output.value", "user_specified_json_post_processing_function": null}, "llm_provider": {"bedrock": {"inference_profile": "arn:aws:bedrock:us-east-1:123456789012:application-inference-profile/abc123", "region": "us-east-1"}, "integration_account_id": "my-account-id", "integration_provider": "openai", "model_name": "gpt-4o", "vertex_ai": {"location": "us-central1", "project": "my-gcp-project"}}, "target": {"application_name": "my-llm-app", "enabled": true, "eval_scope": "span", "experiment_project_ids": [], "filter": "@service:my-service", "root_spans_only": true, "sampling_percentage": 50.0}}, "id": "my-custom-evaluator", "type": "evaluator_config"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Create or update a custom evaluator configuration returns "Not Found" response
    Given new "UpdateLLMObsCustomEvalConfig" request
    And request contains "eval_name" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"category": "Custom", "eval_name": "my-custom-evaluator", "llm_judge_config": {"assessment_criteria": {"max_threshold": 1.0, "min_threshold": 0.7, "pass_values": ["pass", "yes"], "pass_when": true}, "context_query": "@input.context", "inference_params": {"frequency_penalty": 0.0, "max_tokens": 1024, "presence_penalty": 0.0, "temperature": 0.7, "top_k": 50, "top_p": 1.0}, "last_used_library_prompt_template_name": "sentiment-analysis-v1", "modified_library_prompt_template": false, "output_schema": null, "parsing_type": "structured_output", "prompt_template": [{"content": "Rate the quality of the following response:", "contents": [{"type": "text", "value": {"text": "What is the sentiment of this review?", "tool_call": {"arguments": "{\"location\": \"San Francisco\"}", "id": "call_abc123", "name": "get_weather", "type": "function"}, "tool_call_result": {"name": "get_weather", "result": "sunny, 72F", "tool_id": "call_abc123", "type": "function"}}}], "role": "user"}], "target_query": "@output.value", "user_specified_json_post_processing_function": null}, "llm_provider": {"bedrock": {"inference_profile": "arn:aws:bedrock:us-east-1:123456789012:application-inference-profile/abc123", "region": "us-east-1"}, "integration_account_id": "my-account-id", "integration_provider": "openai", "model_name": "gpt-4o", "vertex_ai": {"location": "us-central1", "project": "my-gcp-project"}}, "target": {"application_name": "my-llm-app", "enabled": true, "eval_scope": "span", "experiment_project_ids": [], "filter": "@service:my-service", "root_spans_only": true, "sampling_percentage": 50.0}}, "id": "my-custom-evaluator", "type": "evaluator_config"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Create or update a custom evaluator configuration returns "OK" response
    Given new "UpdateLLMObsCustomEvalConfig" request
    And request contains "eval_name" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"category": "Custom", "eval_name": "my-custom-evaluator", "llm_judge_config": {"assessment_criteria": {"max_threshold": 1.0, "min_threshold": 0.7, "pass_values": ["pass", "yes"], "pass_when": true}, "context_query": "@input.context", "inference_params": {"frequency_penalty": 0.0, "max_tokens": 1024, "presence_penalty": 0.0, "temperature": 0.7, "top_k": 50, "top_p": 1.0}, "last_used_library_prompt_template_name": "sentiment-analysis-v1", "modified_library_prompt_template": false, "output_schema": null, "parsing_type": "structured_output", "prompt_template": [{"content": "Rate the quality of the following response:", "contents": [{"type": "text", "value": {"text": "What is the sentiment of this review?", "tool_call": {"arguments": "{\"location\": \"San Francisco\"}", "id": "call_abc123", "name": "get_weather", "type": "function"}, "tool_call_result": {"name": "get_weather", "result": "sunny, 72F", "tool_id": "call_abc123", "type": "function"}}}], "role": "user"}], "target_query": "@output.value", "user_specified_json_post_processing_function": null}, "llm_provider": {"bedrock": {"inference_profile": "arn:aws:bedrock:us-east-1:123456789012:application-inference-profile/abc123", "region": "us-east-1"}, "integration_account_id": "my-account-id", "integration_provider": "openai", "model_name": "gpt-4o", "vertex_ai": {"location": "us-central1", "project": "my-gcp-project"}}, "target": {"application_name": "my-llm-app", "enabled": true, "eval_scope": "span", "experiment_project_ids": [], "filter": "@service:my-service", "root_spans_only": true, "sampling_percentage": 50.0}}, "id": "my-custom-evaluator", "type": "evaluator_config"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Create or update a custom evaluator configuration returns "Unprocessable Entity" response
    Given new "UpdateLLMObsCustomEvalConfig" request
    And request contains "eval_name" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"category": "Custom", "eval_name": "my-custom-evaluator", "llm_judge_config": {"assessment_criteria": {"max_threshold": 1.0, "min_threshold": 0.7, "pass_values": ["pass", "yes"], "pass_when": true}, "context_query": "@input.context", "inference_params": {"frequency_penalty": 0.0, "max_tokens": 1024, "presence_penalty": 0.0, "temperature": 0.7, "top_k": 50, "top_p": 1.0}, "last_used_library_prompt_template_name": "sentiment-analysis-v1", "modified_library_prompt_template": false, "output_schema": null, "parsing_type": "structured_output", "prompt_template": [{"content": "Rate the quality of the following response:", "contents": [{"type": "text", "value": {"text": "What is the sentiment of this review?", "tool_call": {"arguments": "{\"location\": \"San Francisco\"}", "id": "call_abc123", "name": "get_weather", "type": "function"}, "tool_call_result": {"name": "get_weather", "result": "sunny, 72F", "tool_id": "call_abc123", "type": "function"}}}], "role": "user"}], "target_query": "@output.value", "user_specified_json_post_processing_function": null}, "llm_provider": {"bedrock": {"inference_profile": "arn:aws:bedrock:us-east-1:123456789012:application-inference-profile/abc123", "region": "us-east-1"}, "integration_account_id": "my-account-id", "integration_provider": "openai", "model_name": "gpt-4o", "vertex_ai": {"location": "us-central1", "project": "my-gcp-project"}}, "target": {"application_name": "my-llm-app", "enabled": true, "eval_scope": "span", "experiment_project_ids": [], "filter": "@service:my-service", "root_spans_only": true, "sampling_percentage": 50.0}}, "id": "my-custom-evaluator", "type": "evaluator_config"}}
    When the request is sent
    Then the response status is 422 Unprocessable Entity

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Create or update a patterns configuration returns "Bad Request" response
    Given new "UpsertLLMObsPatternsConfig" request
    And body with value {"data": {"attributes": {"account_id": "1000000001", "config_id": "a7c8d9e0-1234-5678-9abc-def012345678", "evp_query": "@ml_app:support-bot", "hierarchy_depth": 2, "integration_provider": "openai", "min_cluster_size": 15, "model_name": "gpt-4o", "name": "Support chatbot topics", "num_records": 1000, "sampling_ratio": 0.1, "scope": "", "template": ""}, "type": "topic_discovery_configs"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Create or update a patterns configuration returns "Not Found" response
    Given new "UpsertLLMObsPatternsConfig" request
    And body with value {"data": {"attributes": {"account_id": "1000000001", "config_id": "a7c8d9e0-1234-5678-9abc-def012345678", "evp_query": "@ml_app:support-bot", "hierarchy_depth": 2, "integration_provider": "openai", "min_cluster_size": 15, "model_name": "gpt-4o", "name": "Support chatbot topics", "num_records": 1000, "sampling_ratio": 0.1, "scope": "", "template": ""}, "type": "topic_discovery_configs"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Create or update a patterns configuration returns "OK" response
    Given new "UpsertLLMObsPatternsConfig" request
    And body with value {"data": {"attributes": {"account_id": "1000000001", "config_id": "a7c8d9e0-1234-5678-9abc-def012345678", "evp_query": "@ml_app:support-bot", "hierarchy_depth": 2, "integration_provider": "openai", "min_cluster_size": 15, "model_name": "gpt-4o", "name": "Support chatbot topics", "num_records": 1000, "sampling_ratio": 0.1, "scope": "", "template": ""}, "type": "topic_discovery_configs"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Create or update annotations returns "Bad Request" response
    Given new "UpsertLLMObsAnnotations" request
    And request contains "queue_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"annotations": [{"annotator": "Alex Contractor", "interaction_id": "00000000-0000-0000-0000-000000000001", "label_values": [{"label_schema_id": "abc-123", "value": "good"}, {"label_schema_id": "ef56gh78", "value": "positive"}]}]}, "type": "annotations"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Create or update annotations returns "Not Found — the queue does not exist." response
    Given new "UpsertLLMObsAnnotations" request
    And request contains "queue_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"annotations": [{"annotator": "Alex Contractor", "interaction_id": "00000000-0000-0000-0000-000000000001", "label_values": [{"label_schema_id": "abc-123", "value": "good"}, {"label_schema_id": "ef56gh78", "value": "positive"}]}]}, "type": "annotations"}}
    When the request is sent
    Then the response status is 404 Not Found — the queue does not exist.

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Create or update annotations returns "OK — annotations created or updated. For mixed batches, denied items and other per-item errors are listed in `errors`." response
    Given new "UpsertLLMObsAnnotations" request
    And request contains "queue_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"annotations": [{"annotator": "Alex Contractor", "interaction_id": "00000000-0000-0000-0000-000000000001", "label_values": [{"label_schema_id": "abc-123", "value": "good"}, {"label_schema_id": "ef56gh78", "value": "positive"}]}]}, "type": "annotations"}}
    When the request is sent
    Then the response status is 200 OK — annotations created or updated. For mixed batches, denied items and other per-item errors are listed in `errors`.

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Delete Agent Observability experiments returns "Bad Request" response
    Given new "DeleteLLMObsExperiments" request
    And body with value {"data": {"attributes": {"experiment_ids": ["3fd6b5e0-8910-4b1c-a7d0-5b84de329012"]}, "type": "experiments"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Delete Agent Observability experiments returns "No Content" response
    Given new "DeleteLLMObsExperiments" request
    And body with value {"data": {"attributes": {"experiment_ids": ["3fd6b5e0-8910-4b1c-a7d0-5b84de329012"]}, "type": "experiments"}}
    When the request is sent
    Then the response status is 204 No Content

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Delete a custom evaluator configuration returns "Bad Request" response
    Given new "DeleteLLMObsCustomEvalConfig" request
    And request contains "eval_name" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Delete a custom evaluator configuration returns "No Content" response
    Given new "DeleteLLMObsCustomEvalConfig" request
    And request contains "eval_name" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 204 No Content

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Delete a custom evaluator configuration returns "Not Found" response
    Given new "DeleteLLMObsCustomEvalConfig" request
    And request contains "eval_name" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Delete a patterns configuration returns "Bad Request" response
    Given new "DeleteLLMObsPatternsConfig" request
    And request contains "config_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Delete a patterns configuration returns "No Content" response
    Given new "DeleteLLMObsPatternsConfig" request
    And request contains "config_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 204 No Content

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Delete a patterns configuration returns "Not Found" response
    Given new "DeleteLLMObsPatternsConfig" request
    And request contains "config_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Delete an Agent Observability annotation queue returns "No Content" response
    Given new "DeleteLLMObsAnnotationQueue" request
    And request contains "queue_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 204 No Content

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Delete an Agent Observability annotation queue returns "Not Found" response
    Given new "DeleteLLMObsAnnotationQueue" request
    And request contains "queue_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Delete an Agent Observability prompt returns "Not Found" response
    Given new "DeleteLLMObsPrompt" request
    And request contains "prompt_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Delete an Agent Observability prompt returns "OK" response
    Given new "DeleteLLMObsPrompt" request
    And request contains "prompt_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Delete annotation queue interactions returns "Bad Request" response
    Given new "DeleteLLMObsAnnotationQueueInteractions" request
    And request contains "queue_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"interaction_ids": ["00000000-0000-0000-0000-000000000000", "00000000-0000-0000-0000-000000000001"]}, "type": "interactions"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Delete annotation queue interactions returns "No Content" response
    Given new "DeleteLLMObsAnnotationQueueInteractions" request
    And request contains "queue_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"interaction_ids": ["00000000-0000-0000-0000-000000000000", "00000000-0000-0000-0000-000000000001"]}, "type": "interactions"}}
    When the request is sent
    Then the response status is 204 No Content

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Delete annotation queue interactions returns "Not Found" response
    Given new "DeleteLLMObsAnnotationQueueInteractions" request
    And request contains "queue_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"interaction_ids": ["00000000-0000-0000-0000-000000000000", "00000000-0000-0000-0000-000000000001"]}, "type": "interactions"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Delete annotations returns "Bad Request" response
    Given new "DeleteLLMObsAnnotations" request
    And request contains "queue_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"annotation_ids": ["00000000-0000-0000-0000-000000000000", "00000000-0000-0000-0000-000000000001"]}, "type": "annotations"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Delete annotations returns "Not Found — the queue does not exist." response
    Given new "DeleteLLMObsAnnotations" request
    And request contains "queue_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"annotation_ids": ["00000000-0000-0000-0000-000000000000", "00000000-0000-0000-0000-000000000001"]}, "type": "annotations"}}
    When the request is sent
    Then the response status is 404 Not Found — the queue does not exist.

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Delete annotations returns "OK — annotations deleted. Errors for annotations that could not be deleted are listed in `errors`." response
    Given new "DeleteLLMObsAnnotations" request
    And request contains "queue_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"annotation_ids": ["00000000-0000-0000-0000-000000000000", "00000000-0000-0000-0000-000000000001"]}, "type": "annotations"}}
    When the request is sent
    Then the response status is 200 OK — annotations deleted. Errors for annotations that could not be deleted are listed in `errors`.

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Export an Agent Observability dataset returns "Bad Request" response
    Given new "ExportLLMObsDataset" request
    And request contains "project_id" parameter from "REPLACE.ME"
    And request contains "dataset_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Export an Agent Observability dataset returns "Not Found" response
    Given new "ExportLLMObsDataset" request
    And request contains "project_id" parameter from "REPLACE.ME"
    And request contains "dataset_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Export an Agent Observability dataset returns "OK" response
    Given new "ExportLLMObsDataset" request
    And request contains "project_id" parameter from "REPLACE.ME"
    And request contains "dataset_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Get Agent Observability dataset draft state returns "Bad Request" response
    Given new "GetLLMObsDatasetDraftState" request
    And request contains "project_id" parameter from "REPLACE.ME"
    And request contains "dataset_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Get Agent Observability dataset draft state returns "Not Found" response
    Given new "GetLLMObsDatasetDraftState" request
    And request contains "project_id" parameter from "REPLACE.ME"
    And request contains "dataset_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Get Agent Observability dataset draft state returns "OK" response
    Given new "GetLLMObsDatasetDraftState" request
    And request contains "project_id" parameter from "REPLACE.ME"
    And request contains "dataset_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Get a custom evaluator configuration returns "Bad Request" response
    Given new "GetLLMObsCustomEvalConfig" request
    And request contains "eval_name" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Get a custom evaluator configuration returns "Not Found" response
    Given new "GetLLMObsCustomEvalConfig" request
    And request contains "eval_name" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Get a custom evaluator configuration returns "OK" response
    Given new "GetLLMObsCustomEvalConfig" request
    And request contains "eval_name" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Get a patterns configuration returns "Bad Request" response
    Given new "GetLLMObsPatternsConfig" request
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Get a patterns configuration returns "Not Found" response
    Given new "GetLLMObsPatternsConfig" request
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Get a patterns configuration returns "OK" response
    Given new "GetLLMObsPatternsConfig" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Get a specific Agent Observability prompt version returns "Bad Request" response
    Given new "GetLLMObsPromptVersion" request
    And request contains "prompt_id" parameter from "REPLACE.ME"
    And request contains "version" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Get a specific Agent Observability prompt version returns "Not Found" response
    Given new "GetLLMObsPromptVersion" request
    And request contains "prompt_id" parameter from "REPLACE.ME"
    And request contains "version" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Get a specific Agent Observability prompt version returns "OK" response
    Given new "GetLLMObsPromptVersion" request
    And request contains "prompt_id" parameter from "REPLACE.ME"
    And request contains "version" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Get an Agent Observability prompt returns "Not Found" response
    Given new "GetLLMObsPrompt" request
    And request contains "prompt_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Get an Agent Observability prompt returns "OK" response
    Given new "GetLLMObsPrompt" request
    And request contains "prompt_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Get an annotated queue interaction returns "Bad Request" response
    Given new "GetLLMObsAnnotatedInteraction" request
    And request contains "queue_id" parameter from "REPLACE.ME"
    And request contains "interaction_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Get an annotated queue interaction returns "Not Found" response
    Given new "GetLLMObsAnnotatedInteraction" request
    And request contains "queue_id" parameter from "REPLACE.ME"
    And request contains "interaction_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Get an annotated queue interaction returns "OK" response
    Given new "GetLLMObsAnnotatedInteraction" request
    And request contains "queue_id" parameter from "REPLACE.ME"
    And request contains "interaction_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability @with-pagination
  Scenario: Get an annotated queue interaction returns "OK" response with pagination
    Given new "GetLLMObsAnnotatedInteraction" request
    And request contains "queue_id" parameter from "REPLACE.ME"
    And request contains "interaction_id" parameter from "REPLACE.ME"
    When the request with pagination is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Get annotated interactions by content IDs returns "Bad Request" response
    Given new "GetLLMObsAnnotatedInteractionsByTraceIDs" request
    And request contains "contentIds" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Get annotated interactions by content IDs returns "OK" response
    Given new "GetLLMObsAnnotatedInteractionsByTraceIDs" request
    And request contains "contentIds" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Get annotated queue interactions returns "Bad Request" response
    Given new "GetLLMObsAnnotatedInteractions" request
    And request contains "queue_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Get annotated queue interactions returns "Not Found" response
    Given new "GetLLMObsAnnotatedInteractions" request
    And request contains "queue_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Get annotated queue interactions returns "OK" response
    Given new "GetLLMObsAnnotatedInteractions" request
    And request contains "queue_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Get annotation queue label schema returns "Not Found" response
    Given new "GetLLMObsAnnotationQueueLabelSchema" request
    And request contains "queue_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Get annotation queue label schema returns "OK" response
    Given new "GetLLMObsAnnotationQueueLabelSchema" request
    And request contains "queue_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Get patterns run status returns "Bad Request" response
    Given new "GetLLMObsPatternsRunStatus" request
    And request contains "config_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Get patterns run status returns "Not Found" response
    Given new "GetLLMObsPatternsRunStatus" request
    And request contains "config_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Get patterns run status returns "OK" response
    Given new "GetLLMObsPatternsRunStatus" request
    And request contains "config_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: List Agent Observability annotation queues returns "Bad Request" response
    Given new "ListLLMObsAnnotationQueues" request
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: List Agent Observability annotation queues returns "OK" response
    Given new "ListLLMObsAnnotationQueues" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: List Agent Observability dataset records returns "Bad Request" response
    Given new "ListLLMObsDatasetRecords" request
    And request contains "project_id" parameter from "REPLACE.ME"
    And request contains "dataset_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: List Agent Observability dataset records returns "Not Found" response
    Given new "ListLLMObsDatasetRecords" request
    And request contains "project_id" parameter from "REPLACE.ME"
    And request contains "dataset_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/ml-observability
  Scenario: List Agent Observability dataset records returns "OK" response
    Given new "ListLLMObsDatasetRecords" request
    And request contains "project_id" parameter from "REPLACE.ME"
    And request contains "dataset_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: List Agent Observability dataset versions returns "Bad Request" response
    Given new "ListLLMObsDatasetVersions" request
    And request contains "project_id" parameter from "REPLACE.ME"
    And request contains "dataset_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: List Agent Observability dataset versions returns "Not Found" response
    Given new "ListLLMObsDatasetVersions" request
    And request contains "project_id" parameter from "REPLACE.ME"
    And request contains "dataset_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/ml-observability
  Scenario: List Agent Observability dataset versions returns "OK" response
    Given new "ListLLMObsDatasetVersions" request
    And request contains "project_id" parameter from "REPLACE.ME"
    And request contains "dataset_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: List Agent Observability datasets returns "Bad Request" response
    Given new "ListLLMObsDatasets" request
    And request contains "project_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: List Agent Observability datasets returns "Not Found" response
    Given new "ListLLMObsDatasets" request
    And request contains "project_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/ml-observability
  Scenario: List Agent Observability datasets returns "OK" response
    Given new "ListLLMObsDatasets" request
    And request contains "project_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: List Agent Observability experiment events (v2) returns "Bad Request" response
    Given new "ListLLMObsExperimentEventsV2" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: List Agent Observability experiment events (v2) returns "Not Found" response
    Given new "ListLLMObsExperimentEventsV2" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/ml-observability
  Scenario: List Agent Observability experiment events (v2) returns "OK" response
    Given new "ListLLMObsExperimentEventsV2" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: List Agent Observability experiment spans (v1) returns "Bad Request" response
    Given new "ListLLMObsExperimentEventsV1" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: List Agent Observability experiment spans (v1) returns "Not Found" response
    Given new "ListLLMObsExperimentEventsV1" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/ml-observability
  Scenario: List Agent Observability experiment spans (v1) returns "OK" response
    Given new "ListLLMObsExperimentEventsV1" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: List Agent Observability experiments returns "Bad Request" response
    Given new "ListLLMObsExperiments" request
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: List Agent Observability experiments returns "OK" response
    Given new "ListLLMObsExperiments" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: List Agent Observability projects returns "Bad Request" response
    Given new "ListLLMObsProjects" request
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: List Agent Observability projects returns "OK" response
    Given new "ListLLMObsProjects" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: List Agent Observability prompts returns "OK" response
    Given new "ListLLMObsPrompts" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: List Agent Observability spans returns "Bad Request" response
    Given new "ListLLMObsSpans" request
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: List Agent Observability spans returns "OK" response
    Given new "ListLLMObsSpans" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: List LLM integration accounts returns "Bad Request" response
    Given new "ListLLMObsIntegrationAccounts" request
    And request contains "integration" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: List LLM integration accounts returns "OK" response
    Given new "ListLLMObsIntegrationAccounts" request
    And request contains "integration" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: List LLM integration models returns "Bad Request" response
    Given new "ListLLMObsIntegrationModels" request
    And request contains "integration" parameter from "REPLACE.ME"
    And request contains "account_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: List LLM integration models returns "OK" response
    Given new "ListLLMObsIntegrationModels" request
    And request contains "integration" parameter from "REPLACE.ME"
    And request contains "account_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: List custom evaluator configurations returns "OK" response
    Given new "ListLLMObsCustomEvalConfigs" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: List events for an Agent Observability experiment returns "Bad Request" response
    Given new "ListLLMObsExperimentEvents" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: List events for an Agent Observability experiment returns "Not Found" response
    Given new "ListLLMObsExperimentEvents" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/ml-observability
  Scenario: List events for an Agent Observability experiment returns "OK" response
    Given new "ListLLMObsExperimentEvents" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: List patterns clustered points returns "Bad Request" response
    Given new "ListLLMObsPatternsClusteredPoints" request
    And request contains "topic_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: List patterns clustered points returns "Not Found" response
    Given new "ListLLMObsPatternsClusteredPoints" request
    And request contains "topic_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/ml-observability
  Scenario: List patterns clustered points returns "OK" response
    Given new "ListLLMObsPatternsClusteredPoints" request
    And request contains "topic_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: List patterns configurations returns "Bad Request" response
    Given new "ListLLMObsPatternsConfigs" request
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: List patterns configurations returns "OK" response
    Given new "ListLLMObsPatternsConfigs" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: List patterns runs returns "Bad Request" response
    Given new "ListLLMObsPatternsRuns" request
    And request contains "config_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: List patterns runs returns "Not Found" response
    Given new "ListLLMObsPatternsRuns" request
    And request contains "config_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/ml-observability
  Scenario: List patterns runs returns "OK" response
    Given new "ListLLMObsPatternsRuns" request
    And request contains "config_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: List patterns templates returns "OK" response
    Given new "ListLLMObsPatternsTemplates" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: List patterns topics returns "Bad Request" response
    Given new "ListLLMObsPatternsTopics" request
    And request contains "config_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: List patterns topics returns "Not Found" response
    Given new "ListLLMObsPatternsTopics" request
    And request contains "config_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/ml-observability
  Scenario: List patterns topics returns "OK" response
    Given new "ListLLMObsPatternsTopics" request
    And request contains "config_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: List patterns topics with clustered points returns "Bad Request" response
    Given new "ListLLMObsPatternsTopicsWithClusteredPoints" request
    And request contains "config_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: List patterns topics with clustered points returns "Not Found" response
    Given new "ListLLMObsPatternsTopicsWithClusteredPoints" request
    And request contains "config_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/ml-observability
  Scenario: List patterns topics with clustered points returns "OK" response
    Given new "ListLLMObsPatternsTopicsWithClusteredPoints" request
    And request contains "config_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: List versions of an Agent Observability prompt returns "OK" response
    Given new "ListLLMObsPromptVersions" request
    And request contains "prompt_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Lock Agent Observability dataset draft state returns "Bad Request" response
    Given new "LockLLMObsDatasetDraftState" request
    And request contains "project_id" parameter from "REPLACE.ME"
    And request contains "dataset_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Lock Agent Observability dataset draft state returns "Not Found" response
    Given new "LockLLMObsDatasetDraftState" request
    And request contains "project_id" parameter from "REPLACE.ME"
    And request contains "dataset_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Lock Agent Observability dataset draft state returns "OK" response
    Given new "LockLLMObsDatasetDraftState" request
    And request contains "project_id" parameter from "REPLACE.ME"
    And request contains "dataset_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Push events for an Agent Observability experiment returns "Accepted" response
    Given new "CreateLLMObsExperimentEvents" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"metrics": [{"assessment": "pass", "error": {}, "label": "faithfulness", "metric_type": "score", "span_id": "span-7a1b2c3d", "tags": [], "timestamp_ms": 1705314600000}], "spans": [{"dataset_id": "9f64e5c7-dc5a-45c8-a17c-1b85f0bec97d", "duration": 1500000000, "meta": {"error": {"message": "Model response timed out", "stack": "Traceback (most recent call last):\n  File \"main.py\", line 10, in <module>\n    response = model.generate(input)\n  File \"model.py\", line 45, in generate\n    raise TimeoutError(\"Model response timed out\")\nTimeoutError: Model response timed out", "type": "TimeoutError"}, "input": null, "output": null}, "name": "llm_call", "project_id": "a33671aa-24fd-4dcd-9b33-a8ec7dde7751", "span_id": "span-7a1b2c3d", "start_ns": 1705314600000000000, "status": "ok", "tags": [], "trace_id": "abc123def456"}]}, "type": "experiments"}}
    When the request is sent
    Then the response status is 202 Accepted

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Push events for an Agent Observability experiment returns "Bad Request" response
    Given new "CreateLLMObsExperimentEvents" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"metrics": [{"assessment": "pass", "error": {}, "label": "faithfulness", "metric_type": "score", "span_id": "span-7a1b2c3d", "tags": [], "timestamp_ms": 1705314600000}], "spans": [{"dataset_id": "9f64e5c7-dc5a-45c8-a17c-1b85f0bec97d", "duration": 1500000000, "meta": {"error": {"message": "Model response timed out", "stack": "Traceback (most recent call last):\n  File \"main.py\", line 10, in <module>\n    response = model.generate(input)\n  File \"model.py\", line 45, in generate\n    raise TimeoutError(\"Model response timed out\")\nTimeoutError: Model response timed out", "type": "TimeoutError"}, "input": null, "output": null}, "name": "llm_call", "project_id": "a33671aa-24fd-4dcd-9b33-a8ec7dde7751", "span_id": "span-7a1b2c3d", "start_ns": 1705314600000000000, "status": "ok", "tags": [], "trace_id": "abc123def456"}]}, "type": "experiments"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Push events for an Agent Observability experiment returns "Not Found" response
    Given new "CreateLLMObsExperimentEvents" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"metrics": [{"assessment": "pass", "error": {}, "label": "faithfulness", "metric_type": "score", "span_id": "span-7a1b2c3d", "tags": [], "timestamp_ms": 1705314600000}], "spans": [{"dataset_id": "9f64e5c7-dc5a-45c8-a17c-1b85f0bec97d", "duration": 1500000000, "meta": {"error": {"message": "Model response timed out", "stack": "Traceback (most recent call last):\n  File \"main.py\", line 10, in <module>\n    response = model.generate(input)\n  File \"model.py\", line 45, in generate\n    raise TimeoutError(\"Model response timed out\")\nTimeoutError: Model response timed out", "type": "TimeoutError"}, "input": null, "output": null}, "name": "llm_call", "project_id": "a33671aa-24fd-4dcd-9b33-a8ec7dde7751", "span_id": "span-7a1b2c3d", "start_ns": 1705314600000000000, "status": "ok", "tags": [], "trace_id": "abc123def456"}]}, "type": "experiments"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Restore an Agent Observability dataset version returns "Bad Request" response
    Given new "RestoreLLMObsDatasetVersion" request
    And request contains "project_id" parameter from "REPLACE.ME"
    And request contains "dataset_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"dataset_version": 1}, "id": "9f64e5c7-dc5a-45c8-a17c-1b85f0bec97d", "type": "datasets"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Restore an Agent Observability dataset version returns "Not Found" response
    Given new "RestoreLLMObsDatasetVersion" request
    And request contains "project_id" parameter from "REPLACE.ME"
    And request contains "dataset_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"dataset_version": 1}, "id": "9f64e5c7-dc5a-45c8-a17c-1b85f0bec97d", "type": "datasets"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Restore an Agent Observability dataset version returns "OK" response
    Given new "RestoreLLMObsDatasetVersion" request
    And request contains "project_id" parameter from "REPLACE.ME"
    And request contains "dataset_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"dataset_version": 1}, "id": "9f64e5c7-dc5a-45c8-a17c-1b85f0bec97d", "type": "datasets"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Run an LLM inference returns "Bad Request" response
    Given new "CreateLLMObsIntegrationInference" request
    And request contains "integration" parameter from "REPLACE.ME"
    And request contains "account_id" parameter from "REPLACE.ME"
    And body with value {"anthropic_metadata": {"effort": "medium", "thinking": {"budget_tokens": 1024, "type": "enabled"}}, "azure_openai_metadata": {"deployment_id": "my-gpt4-deployment", "model_version": "0613", "resource_name": "my-azure-resource"}, "bedrock_metadata": {"region": "us-east-1"}, "frequency_penalty": 0.0, "json_schema": "{\"type\":\"object\",\"properties\":{\"answer\":{\"type\":\"string\"}}}", "max_completion_tokens": 1024, "max_tokens": 1024, "messages": [{"content": "What is the capital of France?", "contents": [{"type": "text", "value": {"text": "Hello, how can I help you?", "tool_call": {"arguments": {"location": "San Francisco"}, "name": "get_weather", "tool_id": "call_abc123", "type": "function"}, "tool_call_result": {"name": "get_weather", "result": "The weather in San Francisco is 68\u00b0F and sunny.", "tool_id": "call_abc123", "type": "function"}}}], "id": "msg_001", "role": "user", "tool_calls": [{"arguments": {"location": "San Francisco"}, "name": "get_weather", "tool_id": "call_abc123", "type": "function"}], "tool_results": [{"name": "get_weather", "result": "The weather in San Francisco is 68\u00b0F and sunny.", "tool_id": "call_abc123", "type": "function"}]}], "model_id": "gpt-4o", "openai_metadata": {"reasoning_effort": "medium", "reasoning_summary": "auto"}, "presence_penalty": 0.0, "temperature": 0.7, "tools": [{"function": {"description": "Get the current weather for a location.", "name": "get_weather", "parameters": {"properties": {"location": {"type": "string"}}, "type": "object"}}, "type": "function"}], "top_k": 50, "top_p": 1.0, "vertex_ai_metadata": {"location": "us-central1", "project": "my-gcp-project", "project_ids": ["my-gcp-project"]}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Run an LLM inference returns "OK" response
    Given new "CreateLLMObsIntegrationInference" request
    And request contains "integration" parameter from "REPLACE.ME"
    And request contains "account_id" parameter from "REPLACE.ME"
    And body with value {"anthropic_metadata": {"effort": "medium", "thinking": {"budget_tokens": 1024, "type": "enabled"}}, "azure_openai_metadata": {"deployment_id": "my-gpt4-deployment", "model_version": "0613", "resource_name": "my-azure-resource"}, "bedrock_metadata": {"region": "us-east-1"}, "frequency_penalty": 0.0, "json_schema": "{\"type\":\"object\",\"properties\":{\"answer\":{\"type\":\"string\"}}}", "max_completion_tokens": 1024, "max_tokens": 1024, "messages": [{"content": "What is the capital of France?", "contents": [{"type": "text", "value": {"text": "Hello, how can I help you?", "tool_call": {"arguments": {"location": "San Francisco"}, "name": "get_weather", "tool_id": "call_abc123", "type": "function"}, "tool_call_result": {"name": "get_weather", "result": "The weather in San Francisco is 68\u00b0F and sunny.", "tool_id": "call_abc123", "type": "function"}}}], "id": "msg_001", "role": "user", "tool_calls": [{"arguments": {"location": "San Francisco"}, "name": "get_weather", "tool_id": "call_abc123", "type": "function"}], "tool_results": [{"name": "get_weather", "result": "The weather in San Francisco is 68\u00b0F and sunny.", "tool_id": "call_abc123", "type": "function"}]}], "model_id": "gpt-4o", "openai_metadata": {"reasoning_effort": "medium", "reasoning_summary": "auto"}, "presence_penalty": 0.0, "temperature": 0.7, "tools": [{"function": {"description": "Get the current weather for a location.", "name": "get_weather", "parameters": {"properties": {"location": {"type": "string"}}, "type": "object"}}, "type": "function"}], "top_k": 50, "top_p": 1.0, "vertex_ai_metadata": {"location": "us-central1", "project": "my-gcp-project", "project_ids": ["my-gcp-project"]}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Search Agent Observability experimentation returns "Bad Request" response
    Given new "SearchLLMObsExperimentation" request
    And body with value {"data": {"attributes": {"content_preview": {"limit": 500}, "filter": {"include_deleted": false, "is_deleted": false, "query": "my experiment", "scope": ["experiments"], "version": null}, "include": {"user_data": false}, "page": {"limit": 100}}, "type": "experimentation"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Search Agent Observability experimentation returns "OK — all results returned in a single page." response
    Given new "SearchLLMObsExperimentation" request
    And body with value {"data": {"attributes": {"content_preview": {"limit": 500}, "filter": {"include_deleted": false, "is_deleted": false, "query": "my experiment", "scope": ["experiments"], "version": null}, "include": {"user_data": false}, "page": {"limit": 100}}, "type": "experimentation"}}
    When the request is sent
    Then the response status is 200 OK — all results returned in a single page.

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Search Agent Observability experimentation returns "Partial Content — more results are available. Use `meta.after` as the next `page.cursor`." response
    Given new "SearchLLMObsExperimentation" request
    And body with value {"data": {"attributes": {"content_preview": {"limit": 500}, "filter": {"include_deleted": false, "is_deleted": false, "query": "my experiment", "scope": ["experiments"], "version": null}, "include": {"user_data": false}, "page": {"limit": 100}}, "type": "experimentation"}}
    When the request is sent
    Then the response status is 206 Partial Content — more results are available. Use `meta.after` as the next `page.cursor`.

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Search Agent Observability spans returns "Bad Request" response
    Given new "SearchLLMObsSpans" request
    And body with value {"data": {"attributes": {"filter": {"from": "now-900s", "ml_app": "my-llm-app", "query": "@session_id:abc123def456", "span_id": "abc123def456", "span_kind": "llm", "span_name": "llm_call", "to": "now", "trace_id": "trace-9a8b7c6d5e4f"}, "options": {"include_attachments": true, "time_offset": 0}, "page": {"cursor": "eyJzdGFydCI6MTAwfQ==", "limit": 10}, "sort": "-start_ns"}, "type": "spans"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Search Agent Observability spans returns "OK" response
    Given new "SearchLLMObsSpans" request
    And body with value {"data": {"attributes": {"filter": {"from": "now-900s", "ml_app": "my-llm-app", "query": "@session_id:abc123def456", "span_id": "abc123def456", "span_kind": "llm", "span_name": "llm_call", "to": "now", "trace_id": "trace-9a8b7c6d5e4f"}, "options": {"include_attachments": true, "time_offset": 0}, "page": {"cursor": "eyJzdGFydCI6MTAwfQ==", "limit": 10}, "sort": "-start_ns"}, "type": "spans"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Simple search experimentation entities returns "Bad Request" response
    Given new "SimpleSearchLLMObsExperimentation" request
    And body with value {"data": {"attributes": {"content_preview": {"limit": 500}, "filter": {"include_deleted": false, "is_deleted": false, "query": "my experiment", "scope": ["experiments"], "version": null}, "include": {"user_data": false}, "page": {"limit": 50, "number": 1}, "sort": [{"direction": "desc", "field": "created_at"}]}, "type": "experimentation"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Simple search experimentation entities returns "OK" response
    Given new "SimpleSearchLLMObsExperimentation" request
    And body with value {"data": {"attributes": {"content_preview": {"limit": 500}, "filter": {"include_deleted": false, "is_deleted": false, "query": "my experiment", "scope": ["experiments"], "version": null}, "include": {"user_data": false}, "page": {"limit": 50, "number": 1}, "sort": [{"direction": "desc", "field": "created_at"}]}, "type": "experimentation"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Unlock Agent Observability dataset draft state returns "Bad Request" response
    Given new "UnlockLLMObsDatasetDraftState" request
    And request contains "project_id" parameter from "REPLACE.ME"
    And request contains "dataset_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Unlock Agent Observability dataset draft state returns "Not Found" response
    Given new "UnlockLLMObsDatasetDraftState" request
    And request contains "project_id" parameter from "REPLACE.ME"
    And request contains "dataset_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Unlock Agent Observability dataset draft state returns "OK" response
    Given new "UnlockLLMObsDatasetDraftState" request
    And request contains "project_id" parameter from "REPLACE.ME"
    And request contains "dataset_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Update Agent Observability dataset records returns "Bad Request" response
    Given new "UpdateLLMObsDatasetRecords" request
    And request contains "project_id" parameter from "REPLACE.ME"
    And request contains "dataset_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"records": [{"expected_output": null, "id": "rec-7c3f5a1b-9e2d-4f8a-b1c6-3d7e9f0a2b4c", "input": null}]}, "type": "datasets"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Update Agent Observability dataset records returns "Not Found" response
    Given new "UpdateLLMObsDatasetRecords" request
    And request contains "project_id" parameter from "REPLACE.ME"
    And request contains "dataset_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"records": [{"expected_output": null, "id": "rec-7c3f5a1b-9e2d-4f8a-b1c6-3d7e9f0a2b4c", "input": null}]}, "type": "datasets"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Update Agent Observability dataset records returns "OK" response
    Given new "UpdateLLMObsDatasetRecords" request
    And request contains "project_id" parameter from "REPLACE.ME"
    And request contains "dataset_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"records": [{"expected_output": null, "id": "rec-7c3f5a1b-9e2d-4f8a-b1c6-3d7e9f0a2b4c", "input": null}]}, "type": "datasets"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Update an Agent Observability annotation queue returns "Bad Request" response
    Given new "UpdateLLMObsAnnotationQueue" request
    And request contains "queue_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"annotation_schema": {"label_schemas": [{"description": "Rating of the response quality.", "has_assessment": false, "has_reasoning": false, "id": "abc-123", "is_assessment": false, "is_integer": false, "is_required": true, "max": 5.0, "min": 0.0, "name": "quality", "type": "score", "values": ["good", "bad", "neutral"]}]}, "description": "Updated description", "name": "Updated queue name", "restrict_to_assignees": false, "restrict_to_reviewers": true, "reviewer_emails": ["reviewer@example.com"]}, "type": "queues"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Update an Agent Observability annotation queue returns "Not Found" response
    Given new "UpdateLLMObsAnnotationQueue" request
    And request contains "queue_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"annotation_schema": {"label_schemas": [{"description": "Rating of the response quality.", "has_assessment": false, "has_reasoning": false, "id": "abc-123", "is_assessment": false, "is_integer": false, "is_required": true, "max": 5.0, "min": 0.0, "name": "quality", "type": "score", "values": ["good", "bad", "neutral"]}]}, "description": "Updated description", "name": "Updated queue name", "restrict_to_assignees": false, "restrict_to_reviewers": true, "reviewer_emails": ["reviewer@example.com"]}, "type": "queues"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Update an Agent Observability annotation queue returns "OK" response
    Given new "UpdateLLMObsAnnotationQueue" request
    And request contains "queue_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"annotation_schema": {"label_schemas": [{"description": "Rating of the response quality.", "has_assessment": false, "has_reasoning": false, "id": "abc-123", "is_assessment": false, "is_integer": false, "is_required": true, "max": 5.0, "min": 0.0, "name": "quality", "type": "score", "values": ["good", "bad", "neutral"]}]}, "description": "Updated description", "name": "Updated queue name", "restrict_to_assignees": false, "restrict_to_reviewers": true, "reviewer_emails": ["reviewer@example.com"]}, "type": "queues"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Update an Agent Observability dataset returns "Bad Request" response
    Given new "UpdateLLMObsDataset" request
    And request contains "project_id" parameter from "REPLACE.ME"
    And request contains "dataset_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {}, "type": "datasets"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Update an Agent Observability dataset returns "Not Found" response
    Given new "UpdateLLMObsDataset" request
    And request contains "project_id" parameter from "REPLACE.ME"
    And request contains "dataset_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {}, "type": "datasets"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Update an Agent Observability dataset returns "OK" response
    Given new "UpdateLLMObsDataset" request
    And request contains "project_id" parameter from "REPLACE.ME"
    And request contains "dataset_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {}, "type": "datasets"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Update an Agent Observability experiment returns "Bad Request" response
    Given new "UpdateLLMObsExperiment" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"dataset_id": "9f64e5c7-dc5a-45c8-a17c-1b85f0bec97d", "status": "completed"}, "type": "experiments"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Update an Agent Observability experiment returns "Not Found" response
    Given new "UpdateLLMObsExperiment" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"dataset_id": "9f64e5c7-dc5a-45c8-a17c-1b85f0bec97d", "status": "completed"}, "type": "experiments"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Update an Agent Observability experiment returns "OK" response
    Given new "UpdateLLMObsExperiment" request
    And request contains "experiment_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"dataset_id": "9f64e5c7-dc5a-45c8-a17c-1b85f0bec97d", "status": "completed"}, "type": "experiments"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Update an Agent Observability project returns "Bad Request" response
    Given new "UpdateLLMObsProject" request
    And request contains "project_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {}, "type": "projects"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Update an Agent Observability project returns "Not Found" response
    Given new "UpdateLLMObsProject" request
    And request contains "project_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {}, "type": "projects"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Update an Agent Observability project returns "OK" response
    Given new "UpdateLLMObsProject" request
    And request contains "project_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {}, "type": "projects"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Update an Agent Observability prompt returns "Bad Request" response
    Given new "UpdateLLMObsPrompt" request
    And request contains "prompt_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {}, "type": "prompt-templates"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Update an Agent Observability prompt returns "Not Found" response
    Given new "UpdateLLMObsPrompt" request
    And request contains "prompt_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {}, "type": "prompt-templates"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Update an Agent Observability prompt returns "OK" response
    Given new "UpdateLLMObsPrompt" request
    And request contains "prompt_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {}, "type": "prompt-templates"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Update an Agent Observability prompt version returns "Bad Request" response
    Given new "UpdateLLMObsPromptVersion" request
    And request contains "prompt_id" parameter from "REPLACE.ME"
    And request contains "version" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"env_ids": [], "labels": ["production"]}, "type": "prompt-template-versions"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Update an Agent Observability prompt version returns "Not Found" response
    Given new "UpdateLLMObsPromptVersion" request
    And request contains "prompt_id" parameter from "REPLACE.ME"
    And request contains "version" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"env_ids": [], "labels": ["production"]}, "type": "prompt-template-versions"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Update an Agent Observability prompt version returns "OK" response
    Given new "UpdateLLMObsPromptVersion" request
    And request contains "prompt_id" parameter from "REPLACE.ME"
    And request contains "version" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"env_ids": [], "labels": ["production"]}, "type": "prompt-template-versions"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Update annotation queue label schema returns "Bad Request" response
    Given new "UpdateLLMObsAnnotationQueueLabelSchema" request
    And request contains "queue_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"annotation_schema": {"label_schemas": [{"description": "Rating of the response quality.", "has_assessment": false, "has_reasoning": false, "id": "abc-123", "is_assessment": false, "is_integer": false, "is_required": true, "max": 5.0, "min": 0.0, "name": "quality", "type": "score", "values": ["good", "bad", "neutral"]}]}}, "type": "queues"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Update annotation queue label schema returns "Not Found" response
    Given new "UpdateLLMObsAnnotationQueueLabelSchema" request
    And request contains "queue_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"annotation_schema": {"label_schemas": [{"description": "Rating of the response quality.", "has_assessment": false, "has_reasoning": false, "id": "abc-123", "is_assessment": false, "is_integer": false, "is_required": true, "max": 5.0, "min": 0.0, "name": "quality", "type": "score", "values": ["good", "bad", "neutral"]}]}}, "type": "queues"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Update annotation queue label schema returns "OK" response
    Given new "UpdateLLMObsAnnotationQueueLabelSchema" request
    And request contains "queue_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"annotation_schema": {"label_schemas": [{"description": "Rating of the response quality.", "has_assessment": false, "has_reasoning": false, "id": "abc-123", "is_assessment": false, "is_integer": false, "is_required": true, "max": 5.0, "min": 0.0, "name": "quality", "type": "score", "values": ["good", "bad", "neutral"]}]}}, "type": "queues"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Upload records to an Agent Observability dataset returns "Bad Request" response
    Given new "UploadLLMObsDatasetRecordsFile" request
    And request contains "project_id" parameter from "REPLACE.ME"
    And request contains "dataset_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Upload records to an Agent Observability dataset returns "Not Found" response
    Given new "UploadLLMObsDatasetRecordsFile" request
    And request contains "project_id" parameter from "REPLACE.ME"
    And request contains "dataset_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Upload records to an Agent Observability dataset returns "OK" response
    Given new "UploadLLMObsDatasetRecordsFile" request
    And request contains "project_id" parameter from "REPLACE.ME"
    And request contains "dataset_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: List custom pricing rules returns "OK" response
    Given operation "ListLLMObsCustomPricingRules" enabled
    And new "ListLLMObsCustomPricingRules" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Create a custom pricing rule returns "Bad Request" response
    Given operation "CreateLLMObsCustomPricingRule" enabled
    And new "CreateLLMObsCustomPricingRule" request
    And body with value {"data": {"attributes": {"applies_to_tools": false, "cache_audio_read_mtok": null, "cache_image_read_mtok": null, "cache_read_input_mtok": 0.25, "cache_write_mtok": null, "extra_tiers": [{"cache_audio_read_mtok": 0.5, "cache_image_read_mtok": 0.5, "cache_read_input_mtok": 0.5, "cache_write_mtok": 3.75, "input_audio_mtok": 40, "input_image_mtok": 5, "min_input_tokens": 200000, "non_cached_input_mtok": 5, "output_audio_mtok": 80, "output_image_mtok": 40, "output_mtok": 22.5, "storage_search_kcall": 2.5, "web_search_kcall": 10}], "input_audio_mtok": null, "input_image_mtok": null, "model_id": "gpt-4o", "model_match": null, "multiplier": null, "non_cached_input_mtok": 2, "output_audio_mtok": null, "output_image_mtok": null, "output_mtok": 8, "provider_id": "openai", "rule_type": "custom_catalog_rates", "service_tier": "standard", "storage_search_kcall": null, "web_search_kcall": null}, "type": "custom_pricing_rules"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Create a custom pricing rule returns "Conflict" response
    Given operation "CreateLLMObsCustomPricingRule" enabled
    And new "CreateLLMObsCustomPricingRule" request
    And body with value {"data": {"attributes": {"applies_to_tools": false, "cache_audio_read_mtok": null, "cache_image_read_mtok": null, "cache_read_input_mtok": 0.25, "cache_write_mtok": null, "extra_tiers": [{"cache_audio_read_mtok": 0.5, "cache_image_read_mtok": 0.5, "cache_read_input_mtok": 0.5, "cache_write_mtok": 3.75, "input_audio_mtok": 40, "input_image_mtok": 5, "min_input_tokens": 200000, "non_cached_input_mtok": 5, "output_audio_mtok": 80, "output_image_mtok": 40, "output_mtok": 22.5, "storage_search_kcall": 2.5, "web_search_kcall": 10}], "input_audio_mtok": null, "input_image_mtok": null, "model_id": "gpt-4o", "model_match": null, "multiplier": null, "non_cached_input_mtok": 2, "output_audio_mtok": null, "output_image_mtok": null, "output_mtok": 8, "provider_id": "openai", "rule_type": "custom_catalog_rates", "service_tier": "standard", "storage_search_kcall": null, "web_search_kcall": null}, "type": "custom_pricing_rules"}}
    When the request is sent
    Then the response status is 409 Conflict

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Create a custom pricing rule returns "Created" response
    Given operation "CreateLLMObsCustomPricingRule" enabled
    And new "CreateLLMObsCustomPricingRule" request
    And body with value {"data": {"attributes": {"applies_to_tools": false, "cache_audio_read_mtok": null, "cache_image_read_mtok": null, "cache_read_input_mtok": 0.25, "cache_write_mtok": null, "extra_tiers": [{"cache_audio_read_mtok": 0.5, "cache_image_read_mtok": 0.5, "cache_read_input_mtok": 0.5, "cache_write_mtok": 3.75, "input_audio_mtok": 40, "input_image_mtok": 5, "min_input_tokens": 200000, "non_cached_input_mtok": 5, "output_audio_mtok": 80, "output_image_mtok": 40, "output_mtok": 22.5, "storage_search_kcall": 2.5, "web_search_kcall": 10}], "input_audio_mtok": null, "input_image_mtok": null, "model_id": "gpt-4o", "model_match": null, "multiplier": null, "non_cached_input_mtok": 2, "output_audio_mtok": null, "output_image_mtok": null, "output_mtok": 8, "provider_id": "openai", "rule_type": "custom_catalog_rates", "service_tier": "standard", "storage_search_kcall": null, "web_search_kcall": null}, "type": "custom_pricing_rules"}}
    When the request is sent
    Then the response status is 201 Created

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Create a custom pricing rule returns "Payload Too Large" response
    Given operation "CreateLLMObsCustomPricingRule" enabled
    And new "CreateLLMObsCustomPricingRule" request
    And body with value {"data": {"attributes": {"applies_to_tools": false, "cache_audio_read_mtok": null, "cache_image_read_mtok": null, "cache_read_input_mtok": 0.25, "cache_write_mtok": null, "extra_tiers": [{"cache_audio_read_mtok": 0.5, "cache_image_read_mtok": 0.5, "cache_read_input_mtok": 0.5, "cache_write_mtok": 3.75, "input_audio_mtok": 40, "input_image_mtok": 5, "min_input_tokens": 200000, "non_cached_input_mtok": 5, "output_audio_mtok": 80, "output_image_mtok": 40, "output_mtok": 22.5, "storage_search_kcall": 2.5, "web_search_kcall": 10}], "input_audio_mtok": null, "input_image_mtok": null, "model_id": "gpt-4o", "model_match": null, "multiplier": null, "non_cached_input_mtok": 2, "output_audio_mtok": null, "output_image_mtok": null, "output_mtok": 8, "provider_id": "openai", "rule_type": "custom_catalog_rates", "service_tier": "standard", "storage_search_kcall": null, "web_search_kcall": null}, "type": "custom_pricing_rules"}}
    When the request is sent
    Then the response status is 413 Payload Too Large

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Create a custom pricing rule returns "Unprocessable Entity" response
    Given operation "CreateLLMObsCustomPricingRule" enabled
    And new "CreateLLMObsCustomPricingRule" request
    And body with value {"data": {"attributes": {"applies_to_tools": false, "cache_audio_read_mtok": null, "cache_image_read_mtok": null, "cache_read_input_mtok": 0.25, "cache_write_mtok": null, "extra_tiers": [{"cache_audio_read_mtok": 0.5, "cache_image_read_mtok": 0.5, "cache_read_input_mtok": 0.5, "cache_write_mtok": 3.75, "input_audio_mtok": 40, "input_image_mtok": 5, "min_input_tokens": 200000, "non_cached_input_mtok": 5, "output_audio_mtok": 80, "output_image_mtok": 40, "output_mtok": 22.5, "storage_search_kcall": 2.5, "web_search_kcall": 10}], "input_audio_mtok": null, "input_image_mtok": null, "model_id": "gpt-4o", "model_match": null, "multiplier": null, "non_cached_input_mtok": 2, "output_audio_mtok": null, "output_image_mtok": null, "output_mtok": 8, "provider_id": "openai", "rule_type": "custom_catalog_rates", "service_tier": "standard", "storage_search_kcall": null, "web_search_kcall": null}, "type": "custom_pricing_rules"}}
    When the request is sent
    Then the response status is 422 Unprocessable Entity

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Update a custom pricing rule returns "Bad Request" response
    Given operation "UpdateLLMObsCustomPricingRule" enabled
    And new "UpdateLLMObsCustomPricingRule" request
    And request contains "rule_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"applies_to_tools": null, "cache_audio_read_mtok": null, "cache_image_read_mtok": null, "cache_read_input_mtok": null, "cache_write_mtok": null, "extra_tiers": [{"cache_audio_read_mtok": 0.5, "cache_image_read_mtok": 0.5, "cache_read_input_mtok": 0.5, "cache_write_mtok": 3.75, "input_audio_mtok": 40, "input_image_mtok": 5, "min_input_tokens": 200000, "non_cached_input_mtok": 5, "output_audio_mtok": 80, "output_image_mtok": 40, "output_mtok": 22.5, "storage_search_kcall": 2.5, "web_search_kcall": 10}], "input_audio_mtok": null, "input_image_mtok": null, "model_id": "gpt-4o", "model_match": null, "multiplier": null, "non_cached_input_mtok": null, "output_audio_mtok": null, "output_image_mtok": null, "output_mtok": 3, "provider_id": "openai", "rule_type": "custom_catalog_rates", "service_tier": "standard", "storage_search_kcall": null, "web_search_kcall": null}, "type": "custom_pricing_rules"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Update a custom pricing rule returns "Not Found" response
    Given operation "UpdateLLMObsCustomPricingRule" enabled
    And new "UpdateLLMObsCustomPricingRule" request
    And request contains "rule_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"applies_to_tools": null, "cache_audio_read_mtok": null, "cache_image_read_mtok": null, "cache_read_input_mtok": null, "cache_write_mtok": null, "extra_tiers": [{"cache_audio_read_mtok": 0.5, "cache_image_read_mtok": 0.5, "cache_read_input_mtok": 0.5, "cache_write_mtok": 3.75, "input_audio_mtok": 40, "input_image_mtok": 5, "min_input_tokens": 200000, "non_cached_input_mtok": 5, "output_audio_mtok": 80, "output_image_mtok": 40, "output_mtok": 22.5, "storage_search_kcall": 2.5, "web_search_kcall": 10}], "input_audio_mtok": null, "input_image_mtok": null, "model_id": "gpt-4o", "model_match": null, "multiplier": null, "non_cached_input_mtok": null, "output_audio_mtok": null, "output_image_mtok": null, "output_mtok": 3, "provider_id": "openai", "rule_type": "custom_catalog_rates", "service_tier": "standard", "storage_search_kcall": null, "web_search_kcall": null}, "type": "custom_pricing_rules"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Update a custom pricing rule returns "OK" response
    Given operation "UpdateLLMObsCustomPricingRule" enabled
    And new "UpdateLLMObsCustomPricingRule" request
    And request contains "rule_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"applies_to_tools": null, "cache_audio_read_mtok": null, "cache_image_read_mtok": null, "cache_read_input_mtok": null, "cache_write_mtok": null, "extra_tiers": [{"cache_audio_read_mtok": 0.5, "cache_image_read_mtok": 0.5, "cache_read_input_mtok": 0.5, "cache_write_mtok": 3.75, "input_audio_mtok": 40, "input_image_mtok": 5, "min_input_tokens": 200000, "non_cached_input_mtok": 5, "output_audio_mtok": 80, "output_image_mtok": 40, "output_mtok": 22.5, "storage_search_kcall": 2.5, "web_search_kcall": 10}], "input_audio_mtok": null, "input_image_mtok": null, "model_id": "gpt-4o", "model_match": null, "multiplier": null, "non_cached_input_mtok": null, "output_audio_mtok": null, "output_image_mtok": null, "output_mtok": 3, "provider_id": "openai", "rule_type": "custom_catalog_rates", "service_tier": "standard", "storage_search_kcall": null, "web_search_kcall": null}, "type": "custom_pricing_rules"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Update a custom pricing rule returns "Payload Too Large" response
    Given operation "UpdateLLMObsCustomPricingRule" enabled
    And new "UpdateLLMObsCustomPricingRule" request
    And request contains "rule_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"applies_to_tools": null, "cache_audio_read_mtok": null, "cache_image_read_mtok": null, "cache_read_input_mtok": null, "cache_write_mtok": null, "extra_tiers": [{"cache_audio_read_mtok": 0.5, "cache_image_read_mtok": 0.5, "cache_read_input_mtok": 0.5, "cache_write_mtok": 3.75, "input_audio_mtok": 40, "input_image_mtok": 5, "min_input_tokens": 200000, "non_cached_input_mtok": 5, "output_audio_mtok": 80, "output_image_mtok": 40, "output_mtok": 22.5, "storage_search_kcall": 2.5, "web_search_kcall": 10}], "input_audio_mtok": null, "input_image_mtok": null, "model_id": "gpt-4o", "model_match": null, "multiplier": null, "non_cached_input_mtok": null, "output_audio_mtok": null, "output_image_mtok": null, "output_mtok": 3, "provider_id": "openai", "rule_type": "custom_catalog_rates", "service_tier": "standard", "storage_search_kcall": null, "web_search_kcall": null}, "type": "custom_pricing_rules"}}
    When the request is sent
    Then the response status is 413 Payload Too Large

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Delete a custom pricing rule returns "No Content" response
    Given operation "DeleteLLMObsCustomPricingRule" enabled
    And new "DeleteLLMObsCustomPricingRule" request
    And request contains "rule_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 204 No Content

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Delete a custom pricing rule returns "Not Found" response
    Given operation "DeleteLLMObsCustomPricingRule" enabled
    And new "DeleteLLMObsCustomPricingRule" request
    And request contains "rule_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @skip @team:ddoghq/ml-observability
  Scenario: Search the custom pricing catalog returns "Bad Request" response
    Given operation "ListLLMObsCustomPricingCatalog" enabled
    And new "ListLLMObsCustomPricingCatalog" request
    And request contains "page[cursor]" parameter with value "not-a-cursor"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/ml-observability
  Scenario: Search the custom pricing catalog returns "OK" response
    Given operation "ListLLMObsCustomPricingCatalog" enabled
    And new "ListLLMObsCustomPricingCatalog" request
    When the request is sent
    Then the response status is 200 OK
