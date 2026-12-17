@endpoint(gpu-benchmarks) @endpoint(gpu-benchmarks-v2)
Feature: GPU Benchmarks
  GPU Benchmarks send load to an OpenAI-compatible inference endpoint and
  measure how fast it serves your users: time to first token, time per
  output token, throughput, and errors, at the load you set. Datadog
  compares each run with previous runs and, when GPU Monitoring identifies
  them, records the GPUs and inference server behind the endpoint.
  Benchmarks can also run in your own Kubernetes cluster through its Cluster
  Agent's Private Action Runner, and can replay datasets of your own
  traffic.

  Background:
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "GPUBenchmarks" API

  @generated @skip @team:ddoghq/new-workloads
  Scenario: Cancel a GPU benchmark run returns "Accepted" response
    Given operation "CancelGPUBenchmarkRun" enabled
    And new "CancelGPUBenchmarkRun" request
    And request contains "run_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 202 Accepted

  @generated @skip @team:ddoghq/new-workloads
  Scenario: Cancel a GPU benchmark run returns "Conflict" response
    Given operation "CancelGPUBenchmarkRun" enabled
    And new "CancelGPUBenchmarkRun" request
    And request contains "run_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 409 Conflict

  @generated @skip @team:ddoghq/new-workloads
  Scenario: Cancel a GPU benchmark run returns "Not Found" response
    Given operation "CancelGPUBenchmarkRun" enabled
    And new "CancelGPUBenchmarkRun" request
    And request contains "run_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/new-workloads
  Scenario: Cancel a GPU benchmark sweep returns "Accepted" response
    Given operation "CancelGPUBenchmarkSweep" enabled
    And new "CancelGPUBenchmarkSweep" request
    And request contains "sweep_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 202 Accepted

  @generated @skip @team:ddoghq/new-workloads
  Scenario: Cancel a GPU benchmark sweep returns "Conflict" response
    Given operation "CancelGPUBenchmarkSweep" enabled
    And new "CancelGPUBenchmarkSweep" request
    And request contains "sweep_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 409 Conflict

  @generated @skip @team:ddoghq/new-workloads
  Scenario: Cancel a GPU benchmark sweep returns "Not Found" response
    Given operation "CancelGPUBenchmarkSweep" enabled
    And new "CancelGPUBenchmarkSweep" request
    And request contains "sweep_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/new-workloads
  Scenario: Compare a GPU benchmark run returns "Bad Request" response
    Given operation "CompareGPUBenchmarkRun" enabled
    And new "CompareGPUBenchmarkRun" request
    And request contains "run_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/new-workloads
  Scenario: Compare a GPU benchmark run returns "Not Found" response
    Given operation "CompareGPUBenchmarkRun" enabled
    And new "CompareGPUBenchmarkRun" request
    And request contains "run_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/new-workloads
  Scenario: Compare a GPU benchmark run returns "OK" response
    Given operation "CompareGPUBenchmarkRun" enabled
    And new "CompareGPUBenchmarkRun" request
    And request contains "run_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/new-workloads
  Scenario: Compare a GPU benchmark sweep returns "Bad Request" response
    Given operation "CompareGPUBenchmarkSweep" enabled
    And new "CompareGPUBenchmarkSweep" request
    And request contains "sweep_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/new-workloads
  Scenario: Compare a GPU benchmark sweep returns "Not Found" response
    Given operation "CompareGPUBenchmarkSweep" enabled
    And new "CompareGPUBenchmarkSweep" request
    And request contains "sweep_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/new-workloads
  Scenario: Compare a GPU benchmark sweep returns "OK" response
    Given operation "CompareGPUBenchmarkSweep" enabled
    And new "CompareGPUBenchmarkSweep" request
    And request contains "sweep_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/new-workloads
  Scenario: Complete a GPU benchmark dataset upload returns "Bad Request" response
    Given operation "CompleteGPUBenchmarkDataset" enabled
    And new "CompleteGPUBenchmarkDataset" request
    And request contains "dataset_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"part_count": 3}, "id": "00000000-0000-0000-0000-000000000000", "type": "gpu_benchmark_datasets"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/new-workloads
  Scenario: Complete a GPU benchmark dataset upload returns "Conflict" response
    Given operation "CompleteGPUBenchmarkDataset" enabled
    And new "CompleteGPUBenchmarkDataset" request
    And request contains "dataset_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"part_count": 3}, "id": "00000000-0000-0000-0000-000000000000", "type": "gpu_benchmark_datasets"}}
    When the request is sent
    Then the response status is 409 Conflict

  @generated @skip @team:ddoghq/new-workloads
  Scenario: Complete a GPU benchmark dataset upload returns "Not Found" response
    Given operation "CompleteGPUBenchmarkDataset" enabled
    And new "CompleteGPUBenchmarkDataset" request
    And request contains "dataset_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"part_count": 3}, "id": "00000000-0000-0000-0000-000000000000", "type": "gpu_benchmark_datasets"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/new-workloads
  Scenario: Complete a GPU benchmark dataset upload returns "OK" response
    Given operation "CompleteGPUBenchmarkDataset" enabled
    And new "CompleteGPUBenchmarkDataset" request
    And request contains "dataset_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"part_count": 3}, "id": "00000000-0000-0000-0000-000000000000", "type": "gpu_benchmark_datasets"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/new-workloads
  Scenario: Create a GPU benchmark dataset returns "Bad Request" response
    Given operation "CreateGPUBenchmarkDataset" enabled
    And new "CreateGPUBenchmarkDataset" request
    And body with value {"data": {"attributes": {"format": "mooncake_trace", "has_timestamps": true, "location": {"orch_cluster_id": "9f2b3c1e-6a2d-4c7e-9a1f-2b3c4d5e6f70", "type": "datadog"}, "name": "Production chat traffic", "volume": {"claim_name": "datadog-gpu-benchmark-datasets", "path": "2026-11/traces.jsonl"}}, "type": "gpu_benchmark_datasets"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/new-workloads
  Scenario: Create a GPU benchmark dataset returns "Created" response
    Given operation "CreateGPUBenchmarkDataset" enabled
    And new "CreateGPUBenchmarkDataset" request
    And body with value {"data": {"attributes": {"format": "mooncake_trace", "has_timestamps": true, "location": {"orch_cluster_id": "9f2b3c1e-6a2d-4c7e-9a1f-2b3c4d5e6f70", "type": "datadog"}, "name": "Production chat traffic", "volume": {"claim_name": "datadog-gpu-benchmark-datasets", "path": "2026-11/traces.jsonl"}}, "type": "gpu_benchmark_datasets"}}
    When the request is sent
    Then the response status is 201 Created

  @generated @skip @team:ddoghq/new-workloads
  Scenario: Create a GPU benchmark returns "Bad Request" response
    Given operation "CreateGPUBenchmark" enabled
    And new "CreateGPUBenchmark" request
    And body with value {"data": {"attributes": {"deployment": {"datacenter": "us-east-1", "env": "prod", "name": "llama-70b-vllm", "namespace": "inference", "source": "vllm", "tag_key": "service"}, "endpoint": {"extra_body": {"temperature": 0, "top_p": 1}, "headers": [{"name": "Authorization", "value": "Bearer <token>"}], "model": "meta-llama/Llama-3.1-8B-Instruct", "server_metrics_urls": ["http://llama-70b-vllm-worker.inference.svc:8000/metrics"], "streaming": true, "url": "https://inference.example.com/v1"}, "gpu": {"count": 8, "hour_price_usd": 5.5, "type": "B200"}, "location": {"orch_cluster_id": "9f2b3c1e-6a2d-4c7e-9a1f-2b3c4d5e6f70", "type": "datadog"}, "max_duration_seconds": 600, "name": "Llama 70B on H100", "schedule": {"cron": "0 6 * * *", "paused": false}, "tags": ["team:inference", "cost_center:ml-platform"], "targets": {"itl_ms": 50, "ttft_ms": 500}, "workload": {"concurrency": 8, "dataset": {"dataset_id": "3f8b2c1e-6d4a-4e9b-8c7f-1a2b3c4d5e6f", "replay": "concurrency"}, "dataset_entries": 1000, "force_min_tokens": false, "input_tokens": {"mean": 1024, "stddev": 0}, "output_tokens": {"mean": 1024, "stddev": 0}, "random_seed": 42, "request_count": 1000, "scenario": {"context": "1m", "duration_seconds": 1800, "name": "agentx"}, "turns": {"mean": 1024, "stddev": 0}, "warmup_concurrency": 4, "warmup_request_count": 10}}, "type": "gpu_benchmarks"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/new-workloads
  Scenario: Create a GPU benchmark returns "Created" response
    Given operation "CreateGPUBenchmark" enabled
    And new "CreateGPUBenchmark" request
    And body with value {"data": {"attributes": {"deployment": {"datacenter": "us-east-1", "env": "prod", "name": "llama-70b-vllm", "namespace": "inference", "source": "vllm", "tag_key": "service"}, "endpoint": {"extra_body": {"temperature": 0, "top_p": 1}, "headers": [{"name": "Authorization", "value": "Bearer <token>"}], "model": "meta-llama/Llama-3.1-8B-Instruct", "server_metrics_urls": ["http://llama-70b-vllm-worker.inference.svc:8000/metrics"], "streaming": true, "url": "https://inference.example.com/v1"}, "gpu": {"count": 8, "hour_price_usd": 5.5, "type": "B200"}, "location": {"orch_cluster_id": "9f2b3c1e-6a2d-4c7e-9a1f-2b3c4d5e6f70", "type": "datadog"}, "max_duration_seconds": 600, "name": "Llama 70B on H100", "schedule": {"cron": "0 6 * * *", "paused": false}, "tags": ["team:inference", "cost_center:ml-platform"], "targets": {"itl_ms": 50, "ttft_ms": 500}, "workload": {"concurrency": 8, "dataset": {"dataset_id": "3f8b2c1e-6d4a-4e9b-8c7f-1a2b3c4d5e6f", "replay": "concurrency"}, "dataset_entries": 1000, "force_min_tokens": false, "input_tokens": {"mean": 1024, "stddev": 0}, "output_tokens": {"mean": 1024, "stddev": 0}, "random_seed": 42, "request_count": 1000, "scenario": {"context": "1m", "duration_seconds": 1800, "name": "agentx"}, "turns": {"mean": 1024, "stddev": 0}, "warmup_concurrency": 4, "warmup_request_count": 10}}, "type": "gpu_benchmarks"}}
    When the request is sent
    Then the response status is 201 Created

  @generated @skip @team:ddoghq/new-workloads
  Scenario: Declare a run's endpoint configuration returns "Bad Request" response
    Given operation "DeclareGPUBenchmarkRunEndpointConfig" enabled
    And new "DeclareGPUBenchmarkRunEndpointConfig" request
    And request contains "run_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"captured_at": "2026-11-23T15:00:00Z", "engine": "vllm", "engine_version": "a6a8c560", "groups": [{"block_size": 16, "data_parallel": 1, "expert_parallel": 1, "gpu_memory_utilization": 0.9, "gpu_model": "NVIDIA H100 80GB HBM3", "gpus_per_replica": 8, "image": "vllm/vllm-openai:v0.6.3", "instance_type": "p5.48xlarge", "kv_cache_dtype": "fp8", "kv_cache_size_tokens": 1048576, "kv_offloading": "lmcache", "max_batched_tokens": 8192, "max_model_len": 131072, "max_num_seqs": 256, "pipeline_parallel": 1, "prefix_caching": true, "quantization": "fp8", "replicas": 2, "role": "aggregated", "settings": [{"name": "engine.hicache_size", "value": "120"}], "speculative_decoding": "eagle", "tensor_parallel": 8}], "model": "datadog/scout-1.0", "source": "baseten_api"}, "id": "0c1d2e3f-4a5b-4c6d-8e7f-a0b1c2d3e4f5", "type": "gpu_benchmark_endpoint_configs"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/new-workloads
  Scenario: Declare a run's endpoint configuration returns "Conflict" response
    Given operation "DeclareGPUBenchmarkRunEndpointConfig" enabled
    And new "DeclareGPUBenchmarkRunEndpointConfig" request
    And request contains "run_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"captured_at": "2026-11-23T15:00:00Z", "engine": "vllm", "engine_version": "a6a8c560", "groups": [{"block_size": 16, "data_parallel": 1, "expert_parallel": 1, "gpu_memory_utilization": 0.9, "gpu_model": "NVIDIA H100 80GB HBM3", "gpus_per_replica": 8, "image": "vllm/vllm-openai:v0.6.3", "instance_type": "p5.48xlarge", "kv_cache_dtype": "fp8", "kv_cache_size_tokens": 1048576, "kv_offloading": "lmcache", "max_batched_tokens": 8192, "max_model_len": 131072, "max_num_seqs": 256, "pipeline_parallel": 1, "prefix_caching": true, "quantization": "fp8", "replicas": 2, "role": "aggregated", "settings": [{"name": "engine.hicache_size", "value": "120"}], "speculative_decoding": "eagle", "tensor_parallel": 8}], "model": "datadog/scout-1.0", "source": "baseten_api"}, "id": "0c1d2e3f-4a5b-4c6d-8e7f-a0b1c2d3e4f5", "type": "gpu_benchmark_endpoint_configs"}}
    When the request is sent
    Then the response status is 409 Conflict

  @generated @skip @team:ddoghq/new-workloads
  Scenario: Declare a run's endpoint configuration returns "Not Found" response
    Given operation "DeclareGPUBenchmarkRunEndpointConfig" enabled
    And new "DeclareGPUBenchmarkRunEndpointConfig" request
    And request contains "run_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"captured_at": "2026-11-23T15:00:00Z", "engine": "vllm", "engine_version": "a6a8c560", "groups": [{"block_size": 16, "data_parallel": 1, "expert_parallel": 1, "gpu_memory_utilization": 0.9, "gpu_model": "NVIDIA H100 80GB HBM3", "gpus_per_replica": 8, "image": "vllm/vllm-openai:v0.6.3", "instance_type": "p5.48xlarge", "kv_cache_dtype": "fp8", "kv_cache_size_tokens": 1048576, "kv_offloading": "lmcache", "max_batched_tokens": 8192, "max_model_len": 131072, "max_num_seqs": 256, "pipeline_parallel": 1, "prefix_caching": true, "quantization": "fp8", "replicas": 2, "role": "aggregated", "settings": [{"name": "engine.hicache_size", "value": "120"}], "speculative_decoding": "eagle", "tensor_parallel": 8}], "model": "datadog/scout-1.0", "source": "baseten_api"}, "id": "0c1d2e3f-4a5b-4c6d-8e7f-a0b1c2d3e4f5", "type": "gpu_benchmark_endpoint_configs"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/new-workloads
  Scenario: Declare a run's endpoint configuration returns "OK" response
    Given operation "DeclareGPUBenchmarkRunEndpointConfig" enabled
    And new "DeclareGPUBenchmarkRunEndpointConfig" request
    And request contains "run_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"captured_at": "2026-11-23T15:00:00Z", "engine": "vllm", "engine_version": "a6a8c560", "groups": [{"block_size": 16, "data_parallel": 1, "expert_parallel": 1, "gpu_memory_utilization": 0.9, "gpu_model": "NVIDIA H100 80GB HBM3", "gpus_per_replica": 8, "image": "vllm/vllm-openai:v0.6.3", "instance_type": "p5.48xlarge", "kv_cache_dtype": "fp8", "kv_cache_size_tokens": 1048576, "kv_offloading": "lmcache", "max_batched_tokens": 8192, "max_model_len": 131072, "max_num_seqs": 256, "pipeline_parallel": 1, "prefix_caching": true, "quantization": "fp8", "replicas": 2, "role": "aggregated", "settings": [{"name": "engine.hicache_size", "value": "120"}], "speculative_decoding": "eagle", "tensor_parallel": 8}], "model": "datadog/scout-1.0", "source": "baseten_api"}, "id": "0c1d2e3f-4a5b-4c6d-8e7f-a0b1c2d3e4f5", "type": "gpu_benchmark_endpoint_configs"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/new-workloads
  Scenario: Delete a GPU benchmark dataset returns "Conflict" response
    Given operation "DeleteGPUBenchmarkDataset" enabled
    And new "DeleteGPUBenchmarkDataset" request
    And request contains "dataset_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 409 Conflict

  @team:ddoghq/new-workloads
  Scenario: Delete a GPU benchmark dataset returns "No Content" response
    Given operation "DeleteGPUBenchmarkDataset" enabled
    And there is a valid "gpu_benchmark_dataset" in the system
    And new "DeleteGPUBenchmarkDataset" request
    And request contains "dataset_id" parameter from "gpu_benchmark_dataset.data.id"
    When the request is sent
    Then the response status is 204 No Content

  @generated @skip @team:ddoghq/new-workloads
  Scenario: Delete a GPU benchmark dataset returns "Not Found" response
    Given operation "DeleteGPUBenchmarkDataset" enabled
    And new "DeleteGPUBenchmarkDataset" request
    And request contains "dataset_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/new-workloads
  Scenario: Delete a GPU benchmark returns "Conflict" response
    Given operation "DeleteGPUBenchmark" enabled
    And new "DeleteGPUBenchmark" request
    And request contains "benchmark_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 409 Conflict

  @team:ddoghq/new-workloads
  Scenario: Delete a GPU benchmark returns "No Content" response
    Given operation "DeleteGPUBenchmark" enabled
    And there is a valid "gpu_benchmark" in the system
    And new "DeleteGPUBenchmark" request
    And request contains "benchmark_id" parameter from "gpu_benchmark.data.id"
    When the request is sent
    Then the response status is 204 No Content

  @generated @skip @team:ddoghq/new-workloads
  Scenario: Delete a GPU benchmark returns "Not Found" response
    Given operation "DeleteGPUBenchmark" enabled
    And new "DeleteGPUBenchmark" request
    And request contains "benchmark_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/new-workloads
  Scenario: Get a GPU benchmark dataset returns "Not Found" response
    Given operation "GetGPUBenchmarkDataset" enabled
    And new "GetGPUBenchmarkDataset" request
    And request contains "dataset_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/new-workloads
  Scenario: Get a GPU benchmark dataset returns "OK" response
    Given operation "GetGPUBenchmarkDataset" enabled
    And there is a valid "gpu_benchmark_dataset" in the system
    And new "GetGPUBenchmarkDataset" request
    And request contains "dataset_id" parameter from "gpu_benchmark_dataset.data.id"
    When the request is sent
    Then the response status is 200 OK
    And the response "data.id" has the same value as "gpu_benchmark_dataset.data.id"
    And the response "data.attributes.status" is equal to "uploading"

  @team:ddoghq/new-workloads
  Scenario: Get a GPU benchmark returns "Not Found" response
    Given operation "GetGPUBenchmark" enabled
    And new "GetGPUBenchmark" request
    And request contains "benchmark_id" parameter with value "00000000-0000-4000-8000-000000000000"
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/new-workloads
  Scenario: Get a GPU benchmark returns "OK" response
    Given operation "GetGPUBenchmark" enabled
    And there is a valid "gpu_benchmark" in the system
    And new "GetGPUBenchmark" request
    And request contains "benchmark_id" parameter from "gpu_benchmark.data.id"
    When the request is sent
    Then the response status is 200 OK
    And the response "data.id" has the same value as "gpu_benchmark.data.id"

  @generated @skip @team:ddoghq/new-workloads
  Scenario: Get a GPU benchmark run returns "Not Found" response
    Given operation "GetGPUBenchmarkRun" enabled
    And new "GetGPUBenchmarkRun" request
    And request contains "run_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/new-workloads
  Scenario: Get a GPU benchmark run returns "OK" response
    Given operation "GetGPUBenchmarkRun" enabled
    And new "GetGPUBenchmarkRun" request
    And request contains "run_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/new-workloads
  Scenario: Get a GPU benchmark sweep returns "Not Found" response
    Given operation "GetGPUBenchmarkSweep" enabled
    And new "GetGPUBenchmarkSweep" request
    And request contains "sweep_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/new-workloads
  Scenario: Get a GPU benchmark sweep returns "OK" response
    Given operation "GetGPUBenchmarkSweep" enabled
    And new "GetGPUBenchmarkSweep" request
    And request contains "sweep_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/new-workloads
  Scenario: Import a GPU benchmark run returns "Bad Request" response
    Given operation "ImportGPUBenchmarkRun" enabled
    And new "ImportGPUBenchmarkRun" request
    And request contains "benchmark_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/new-workloads
  Scenario: Import a GPU benchmark run returns "Conflict" response
    Given operation "ImportGPUBenchmarkRun" enabled
    And new "ImportGPUBenchmarkRun" request
    And request contains "benchmark_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 409 Conflict

  @generated @skip @team:ddoghq/new-workloads
  Scenario: Import a GPU benchmark run returns "Created" response
    Given operation "ImportGPUBenchmarkRun" enabled
    And new "ImportGPUBenchmarkRun" request
    And request contains "benchmark_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 201 Created

  @generated @skip @team:ddoghq/new-workloads
  Scenario: Import a GPU benchmark run returns "Not Found" response
    Given operation "ImportGPUBenchmarkRun" enabled
    And new "ImportGPUBenchmarkRun" request
    And request contains "benchmark_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/new-workloads
  Scenario: Import a GPU benchmark run returns "Payload Too Large" response
    Given operation "ImportGPUBenchmarkRun" enabled
    And new "ImportGPUBenchmarkRun" request
    And request contains "benchmark_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 413 Payload Too Large

  @generated @skip @team:ddoghq/new-workloads
  Scenario: List GPU benchmark datasets returns "Bad Request" response
    Given operation "ListGPUBenchmarkDatasets" enabled
    And new "ListGPUBenchmarkDatasets" request
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/new-workloads
  Scenario: List GPU benchmark datasets returns "OK" response
    Given operation "ListGPUBenchmarkDatasets" enabled
    And new "ListGPUBenchmarkDatasets" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/new-workloads
  Scenario: List GPU benchmarks returns "Bad Request" response
    Given operation "ListGPUBenchmarks" enabled
    And new "ListGPUBenchmarks" request
    When the request is sent
    Then the response status is 400 Bad Request

  @team:ddoghq/new-workloads
  Scenario: List GPU benchmarks returns "OK" response
    Given operation "ListGPUBenchmarks" enabled
    And new "ListGPUBenchmarks" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/new-workloads
  Scenario: List the runs of a GPU benchmark returns "Bad Request" response
    Given operation "ListGPUBenchmarkRuns" enabled
    And new "ListGPUBenchmarkRuns" request
    And request contains "benchmark_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/new-workloads
  Scenario: List the runs of a GPU benchmark returns "Not Found" response
    Given operation "ListGPUBenchmarkRuns" enabled
    And new "ListGPUBenchmarkRuns" request
    And request contains "benchmark_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/new-workloads
  Scenario: List the runs of a GPU benchmark returns "OK" response
    Given operation "ListGPUBenchmarkRuns" enabled
    And there is a valid "gpu_benchmark" in the system
    And new "ListGPUBenchmarkRuns" request
    And request contains "benchmark_id" parameter from "gpu_benchmark.data.id"
    When the request is sent
    Then the response status is 200 OK
    And the response "data" has length 0

  @generated @skip @team:ddoghq/new-workloads
  Scenario: List the sweeps of a GPU benchmark returns "Bad Request" response
    Given operation "ListGPUBenchmarkSweeps" enabled
    And new "ListGPUBenchmarkSweeps" request
    And request contains "benchmark_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/new-workloads
  Scenario: List the sweeps of a GPU benchmark returns "Not Found" response
    Given operation "ListGPUBenchmarkSweeps" enabled
    And new "ListGPUBenchmarkSweeps" request
    And request contains "benchmark_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/new-workloads
  Scenario: List the sweeps of a GPU benchmark returns "OK" response
    Given operation "ListGPUBenchmarkSweeps" enabled
    And new "ListGPUBenchmarkSweeps" request
    And request contains "benchmark_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/new-workloads
  Scenario: Start a GPU benchmark run returns "Accepted" response
    Given operation "CreateGPUBenchmarkRun" enabled
    And new "CreateGPUBenchmarkRun" request
    And request contains "benchmark_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 202 Accepted

  @generated @skip @team:ddoghq/new-workloads
  Scenario: Start a GPU benchmark run returns "Bad Request" response
    Given operation "CreateGPUBenchmarkRun" enabled
    And new "CreateGPUBenchmarkRun" request
    And request contains "benchmark_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/new-workloads
  Scenario: Start a GPU benchmark run returns "Conflict" response
    Given operation "CreateGPUBenchmarkRun" enabled
    And new "CreateGPUBenchmarkRun" request
    And request contains "benchmark_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 409 Conflict

  @generated @skip @team:ddoghq/new-workloads
  Scenario: Start a GPU benchmark run returns "Not Found" response
    Given operation "CreateGPUBenchmarkRun" enabled
    And new "CreateGPUBenchmarkRun" request
    And request contains "benchmark_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/new-workloads
  Scenario: Start a GPU benchmark sweep returns "Accepted" response
    Given operation "CreateGPUBenchmarkSweep" enabled
    And new "CreateGPUBenchmarkSweep" request
    And request contains "benchmark_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"concurrency_levels": [1, 2, 4, 8, 16, 32, 64], "goodput_threshold": 0.95, "kind": "search", "max_concurrency": 64, "min_concurrency": 1}, "type": "gpu_benchmark_sweeps"}}
    When the request is sent
    Then the response status is 202 Accepted

  @generated @skip @team:ddoghq/new-workloads
  Scenario: Start a GPU benchmark sweep returns "Bad Request" response
    Given operation "CreateGPUBenchmarkSweep" enabled
    And new "CreateGPUBenchmarkSweep" request
    And request contains "benchmark_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"concurrency_levels": [1, 2, 4, 8, 16, 32, 64], "goodput_threshold": 0.95, "kind": "search", "max_concurrency": 64, "min_concurrency": 1}, "type": "gpu_benchmark_sweeps"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/new-workloads
  Scenario: Start a GPU benchmark sweep returns "Conflict" response
    Given operation "CreateGPUBenchmarkSweep" enabled
    And new "CreateGPUBenchmarkSweep" request
    And request contains "benchmark_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"concurrency_levels": [1, 2, 4, 8, 16, 32, 64], "goodput_threshold": 0.95, "kind": "search", "max_concurrency": 64, "min_concurrency": 1}, "type": "gpu_benchmark_sweeps"}}
    When the request is sent
    Then the response status is 409 Conflict

  @generated @skip @team:ddoghq/new-workloads
  Scenario: Start a GPU benchmark sweep returns "Not Found" response
    Given operation "CreateGPUBenchmarkSweep" enabled
    And new "CreateGPUBenchmarkSweep" request
    And request contains "benchmark_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"concurrency_levels": [1, 2, 4, 8, 16, 32, 64], "goodput_threshold": 0.95, "kind": "search", "max_concurrency": 64, "min_concurrency": 1}, "type": "gpu_benchmark_sweeps"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/new-workloads
  Scenario: Test the connection to an endpoint returns "Bad Request" response
    Given operation "TestGPUBenchmarkConnection" enabled
    And new "TestGPUBenchmarkConnection" request
    And body with value {"data": {"attributes": {"endpoint": {"extra_body": {"temperature": 0, "top_p": 1}, "headers": [{"name": "Authorization", "value": "Bearer <token>"}], "model": "meta-llama/Llama-3.1-8B-Instruct", "server_metrics_urls": ["http://llama-70b-vllm-worker.inference.svc:8000/metrics"], "streaming": true, "url": "https://inference.example.com/v1"}}, "type": "gpu_benchmark_connection_tests"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/new-workloads
  Scenario: Test the connection to an endpoint returns "OK" response
    Given operation "TestGPUBenchmarkConnection" enabled
    And new "TestGPUBenchmarkConnection" request
    And body with value {"data": {"attributes": {"endpoint": {"extra_body": {"temperature": 0, "top_p": 1}, "headers": [{"name": "Authorization", "value": "Bearer <token>"}], "model": "meta-llama/Llama-3.1-8B-Instruct", "server_metrics_urls": ["http://llama-70b-vllm-worker.inference.svc:8000/metrics"], "streaming": true, "url": "https://inference.example.com/v1"}}, "type": "gpu_benchmark_connection_tests"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/new-workloads
  Scenario: Update a GPU benchmark returns "Bad Request" response
    Given operation "UpdateGPUBenchmark" enabled
    And new "UpdateGPUBenchmark" request
    And request contains "benchmark_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"baseline_run_id": "7d8e9f0a-1b2c-4d3e-8f4a-5b6c7d8e9f0a", "deployment": {"datacenter": "us-east-1", "env": "prod", "name": "llama-70b-vllm", "namespace": "inference", "source": "vllm", "tag_key": "service"}, "endpoint": {"extra_body": {"temperature": 0, "top_p": 1}, "headers": [{"name": "Authorization", "value": "Bearer <token>"}], "model": "meta-llama/Llama-3.1-8B-Instruct", "server_metrics_urls": ["http://llama-70b-vllm-worker.inference.svc:8000/metrics"], "streaming": true, "url": "https://inference.example.com/v1"}, "gpu": {"count": 8, "hour_price_usd": 5.5, "type": "B200"}, "location": {"orch_cluster_id": "9f2b3c1e-6a2d-4c7e-9a1f-2b3c4d5e6f70", "type": "datadog"}, "max_duration_seconds": 600, "name": "Llama 70B on H100", "schedule": {"cron": "0 6 * * *", "paused": false}, "tags": ["team:inference", "cost_center:ml-platform"], "targets": {"itl_ms": 50, "ttft_ms": 500}, "workload": {"concurrency": 8, "dataset": {"dataset_id": "3f8b2c1e-6d4a-4e9b-8c7f-1a2b3c4d5e6f", "replay": "concurrency"}, "dataset_entries": 1000, "force_min_tokens": false, "input_tokens": {"mean": 1024, "stddev": 0}, "output_tokens": {"mean": 1024, "stddev": 0}, "random_seed": 42, "request_count": 1000, "scenario": {"context": "1m", "duration_seconds": 1800, "name": "agentx"}, "turns": {"mean": 1024, "stddev": 0}, "warmup_concurrency": 4, "warmup_request_count": 10}}, "id": "6f1c2d3e-4a5b-4c6d-8e7f-9a0b1c2d3e4f", "type": "gpu_benchmarks"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/new-workloads
  Scenario: Update a GPU benchmark returns "Not Found" response
    Given operation "UpdateGPUBenchmark" enabled
    And new "UpdateGPUBenchmark" request
    And request contains "benchmark_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"baseline_run_id": "7d8e9f0a-1b2c-4d3e-8f4a-5b6c7d8e9f0a", "deployment": {"datacenter": "us-east-1", "env": "prod", "name": "llama-70b-vllm", "namespace": "inference", "source": "vllm", "tag_key": "service"}, "endpoint": {"extra_body": {"temperature": 0, "top_p": 1}, "headers": [{"name": "Authorization", "value": "Bearer <token>"}], "model": "meta-llama/Llama-3.1-8B-Instruct", "server_metrics_urls": ["http://llama-70b-vllm-worker.inference.svc:8000/metrics"], "streaming": true, "url": "https://inference.example.com/v1"}, "gpu": {"count": 8, "hour_price_usd": 5.5, "type": "B200"}, "location": {"orch_cluster_id": "9f2b3c1e-6a2d-4c7e-9a1f-2b3c4d5e6f70", "type": "datadog"}, "max_duration_seconds": 600, "name": "Llama 70B on H100", "schedule": {"cron": "0 6 * * *", "paused": false}, "tags": ["team:inference", "cost_center:ml-platform"], "targets": {"itl_ms": 50, "ttft_ms": 500}, "workload": {"concurrency": 8, "dataset": {"dataset_id": "3f8b2c1e-6d4a-4e9b-8c7f-1a2b3c4d5e6f", "replay": "concurrency"}, "dataset_entries": 1000, "force_min_tokens": false, "input_tokens": {"mean": 1024, "stddev": 0}, "output_tokens": {"mean": 1024, "stddev": 0}, "random_seed": 42, "request_count": 1000, "scenario": {"context": "1m", "duration_seconds": 1800, "name": "agentx"}, "turns": {"mean": 1024, "stddev": 0}, "warmup_concurrency": 4, "warmup_request_count": 10}}, "id": "6f1c2d3e-4a5b-4c6d-8e7f-9a0b1c2d3e4f", "type": "gpu_benchmarks"}}
    When the request is sent
    Then the response status is 404 Not Found

  @team:ddoghq/new-workloads
  Scenario: Update a GPU benchmark returns "OK" response
    Given operation "UpdateGPUBenchmark" enabled
    And there is a valid "gpu_benchmark" in the system
    And new "UpdateGPUBenchmark" request
    And request contains "benchmark_id" parameter from "gpu_benchmark.data.id"
    And body with value {"data": {"id": "{{ gpu_benchmark.data.id }}", "type": "gpu_benchmarks", "attributes": {"name": "{{ unique }}-renamed"}}}
    When the request is sent
    Then the response status is 200 OK
    And the response "data.attributes.name" is equal to "{{ unique }}-renamed"

  @skip @team:ddoghq/new-workloads
  Scenario: Upload a GPU benchmark dataset part returns "Bad Request" response
    Given operation "UploadGPUBenchmarkDatasetPart" enabled
    And new "UploadGPUBenchmarkDatasetPart" request
    And request contains "dataset_id" parameter from "REPLACE.ME"
    And request contains "part" parameter from "REPLACE.ME"
    And request contains "file" parameter with value "gpu-benchmark-dataset-part.jsonl"
    When the request is sent
    Then the response status is 400 Bad Request

  @skip @team:ddoghq/new-workloads
  Scenario: Upload a GPU benchmark dataset part returns "Conflict" response
    Given operation "UploadGPUBenchmarkDatasetPart" enabled
    And new "UploadGPUBenchmarkDatasetPart" request
    And request contains "dataset_id" parameter from "REPLACE.ME"
    And request contains "part" parameter from "REPLACE.ME"
    And request contains "file" parameter with value "gpu-benchmark-dataset-part.jsonl"
    When the request is sent
    Then the response status is 409 Conflict

  @skip @team:ddoghq/new-workloads
  Scenario: Upload a GPU benchmark dataset part returns "Not Found" response
    Given operation "UploadGPUBenchmarkDatasetPart" enabled
    And new "UploadGPUBenchmarkDatasetPart" request
    And request contains "dataset_id" parameter from "REPLACE.ME"
    And request contains "part" parameter from "REPLACE.ME"
    And request contains "file" parameter with value "gpu-benchmark-dataset-part.jsonl"
    When the request is sent
    Then the response status is 404 Not Found

  @skip @team:ddoghq/new-workloads
  Scenario: Upload a GPU benchmark dataset part returns "OK" response
    Given operation "UploadGPUBenchmarkDatasetPart" enabled
    And new "UploadGPUBenchmarkDatasetPart" request
    And request contains "dataset_id" parameter from "REPLACE.ME"
    And request contains "part" parameter from "REPLACE.ME"
    And request contains "file" parameter with value "gpu-benchmark-dataset-part.jsonl"
    When the request is sent
    Then the response status is 200 OK

  @skip @team:ddoghq/new-workloads
  Scenario: Upload a GPU benchmark dataset part returns "Payload Too Large" response
    Given operation "UploadGPUBenchmarkDatasetPart" enabled
    And new "UploadGPUBenchmarkDatasetPart" request
    And request contains "dataset_id" parameter from "REPLACE.ME"
    And request contains "part" parameter from "REPLACE.ME"
    And request contains "file" parameter with value "gpu-benchmark-dataset-part.jsonl"
    When the request is sent
    Then the response status is 413 Payload Too Large
