"""
Create a GPU benchmark dataset returns "Created" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.gpu_benchmarks_api import GPUBenchmarksApi
from datadog_api_client.v2.model.gpu_benchmark_dataset_create_attributes import GpuBenchmarkDatasetCreateAttributes
from datadog_api_client.v2.model.gpu_benchmark_dataset_create_data import GpuBenchmarkDatasetCreateData
from datadog_api_client.v2.model.gpu_benchmark_dataset_create_request import GpuBenchmarkDatasetCreateRequest
from datadog_api_client.v2.model.gpu_benchmark_dataset_format import GpuBenchmarkDatasetFormat
from datadog_api_client.v2.model.gpu_benchmark_dataset_type import GpuBenchmarkDatasetType
from datadog_api_client.v2.model.gpu_benchmark_dataset_volume import GpuBenchmarkDatasetVolume
from datadog_api_client.v2.model.gpu_benchmark_location import GpuBenchmarkLocation
from datadog_api_client.v2.model.gpu_benchmark_location_type import GpuBenchmarkLocationType
from uuid import UUID

body = GpuBenchmarkDatasetCreateRequest(
    data=GpuBenchmarkDatasetCreateData(
        attributes=GpuBenchmarkDatasetCreateAttributes(
            format=GpuBenchmarkDatasetFormat.MOONCAKE_TRACE,
            has_timestamps=True,
            location=GpuBenchmarkLocation(
                orch_cluster_id=UUID("9f2b3c1e-6a2d-4c7e-9a1f-2b3c4d5e6f70"),
                type=GpuBenchmarkLocationType.DATADOG,
            ),
            name="Production chat traffic",
            volume=GpuBenchmarkDatasetVolume(
                claim_name="datadog-gpu-benchmark-datasets",
                path="2026-11/traces.jsonl",
            ),
        ),
        type=GpuBenchmarkDatasetType.GPU_BENCHMARK_DATASETS,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["create_gpu_benchmark_dataset"] = True
with ApiClient(configuration) as api_client:
    api_instance = GPUBenchmarksApi(api_client)
    response = api_instance.create_gpu_benchmark_dataset(body=body)

    print(response)
