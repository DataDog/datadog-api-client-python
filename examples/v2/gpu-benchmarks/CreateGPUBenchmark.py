"""
Create a GPU benchmark returns "Created" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.gpu_benchmarks_api import GPUBenchmarksApi
from datadog_api_client.v2.model.gpu_benchmark_create_attributes import GpuBenchmarkCreateAttributes
from datadog_api_client.v2.model.gpu_benchmark_create_data import GpuBenchmarkCreateData
from datadog_api_client.v2.model.gpu_benchmark_create_request import GpuBenchmarkCreateRequest
from datadog_api_client.v2.model.gpu_benchmark_dataset_replay import GpuBenchmarkDatasetReplay
from datadog_api_client.v2.model.gpu_benchmark_deployment import GpuBenchmarkDeployment
from datadog_api_client.v2.model.gpu_benchmark_deployment_source import GpuBenchmarkDeploymentSource
from datadog_api_client.v2.model.gpu_benchmark_deployment_tag_key import GpuBenchmarkDeploymentTagKey
from datadog_api_client.v2.model.gpu_benchmark_distribution import GpuBenchmarkDistribution
from datadog_api_client.v2.model.gpu_benchmark_endpoint_input import GpuBenchmarkEndpointInput
from datadog_api_client.v2.model.gpu_benchmark_extra_body import GpuBenchmarkExtraBody
from datadog_api_client.v2.model.gpu_benchmark_gpu import GpuBenchmarkGpu
from datadog_api_client.v2.model.gpu_benchmark_header_input import GpuBenchmarkHeaderInput
from datadog_api_client.v2.model.gpu_benchmark_location import GpuBenchmarkLocation
from datadog_api_client.v2.model.gpu_benchmark_location_type import GpuBenchmarkLocationType
from datadog_api_client.v2.model.gpu_benchmark_scenario import GpuBenchmarkScenario
from datadog_api_client.v2.model.gpu_benchmark_scenario_context import GpuBenchmarkScenarioContext
from datadog_api_client.v2.model.gpu_benchmark_scenario_name import GpuBenchmarkScenarioName
from datadog_api_client.v2.model.gpu_benchmark_schedule_input import GpuBenchmarkScheduleInput
from datadog_api_client.v2.model.gpu_benchmark_targets import GpuBenchmarkTargets
from datadog_api_client.v2.model.gpu_benchmark_type import GpuBenchmarkType
from datadog_api_client.v2.model.gpu_benchmark_workload import GpuBenchmarkWorkload
from datadog_api_client.v2.model.gpu_benchmark_workload_dataset import GpuBenchmarkWorkloadDataset
from uuid import UUID

body = GpuBenchmarkCreateRequest(
    data=GpuBenchmarkCreateData(
        attributes=GpuBenchmarkCreateAttributes(
            deployment=GpuBenchmarkDeployment(
                datacenter="us-east-1",
                env="prod",
                name="llama-70b-vllm",
                namespace="inference",
                source=GpuBenchmarkDeploymentSource.VLLM,
                tag_key=GpuBenchmarkDeploymentTagKey.SERVICE,
            ),
            endpoint=GpuBenchmarkEndpointInput(
                extra_body=GpuBenchmarkExtraBody([("temperature", "0"), ("top_p", "1")]),
                headers=[
                    GpuBenchmarkHeaderInput(
                        name="Authorization",
                        value="Bearer <token>",
                    ),
                ],
                model="meta-llama/Llama-3.1-8B-Instruct",
                server_metrics_urls=[
                    "http://llama-70b-vllm-worker.inference.svc:8000/metrics",
                ],
                streaming=True,
                url="https://inference.example.com/v1",
            ),
            gpu=GpuBenchmarkGpu(
                count=8,
                hour_price_usd=5.5,
                type="B200",
            ),
            location=GpuBenchmarkLocation(
                orch_cluster_id=UUID("9f2b3c1e-6a2d-4c7e-9a1f-2b3c4d5e6f70"),
                type=GpuBenchmarkLocationType.DATADOG,
            ),
            max_duration_seconds=600,
            name="Llama 70B on H100",
            schedule=GpuBenchmarkScheduleInput(
                cron="0 6 * * *",
                paused=False,
            ),
            tags=[
                "team:inference",
                "cost_center:ml-platform",
            ],
            targets=GpuBenchmarkTargets(
                itl_ms=50.0,
                ttft_ms=500.0,
            ),
            workload=GpuBenchmarkWorkload(
                concurrency=8,
                dataset=GpuBenchmarkWorkloadDataset(
                    dataset_id=UUID("3f8b2c1e-6d4a-4e9b-8c7f-1a2b3c4d5e6f"),
                    replay=GpuBenchmarkDatasetReplay.CONCURRENCY,
                ),
                dataset_entries=1000,
                force_min_tokens=False,
                input_tokens=GpuBenchmarkDistribution(
                    mean=1024,
                    stddev=0,
                ),
                output_tokens=GpuBenchmarkDistribution(
                    mean=1024,
                    stddev=0,
                ),
                random_seed=42,
                request_count=1000,
                scenario=GpuBenchmarkScenario(
                    context=GpuBenchmarkScenarioContext.CONTEXT_1M,
                    duration_seconds=1800,
                    name=GpuBenchmarkScenarioName.AGENTX,
                ),
                turns=GpuBenchmarkDistribution(
                    mean=1024,
                    stddev=0,
                ),
                warmup_concurrency=4,
                warmup_request_count=10,
            ),
        ),
        type=GpuBenchmarkType.GPU_BENCHMARKS,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["create_gpu_benchmark"] = True
with ApiClient(configuration) as api_client:
    api_instance = GPUBenchmarksApi(api_client)
    response = api_instance.create_gpu_benchmark(body=body)

    print(response)
