"""
Complete a GPU benchmark dataset upload returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.gpu_benchmarks_api import GPUBenchmarksApi
from datadog_api_client.v2.model.gpu_benchmark_dataset_complete_attributes import GpuBenchmarkDatasetCompleteAttributes
from datadog_api_client.v2.model.gpu_benchmark_dataset_complete_data import GpuBenchmarkDatasetCompleteData
from datadog_api_client.v2.model.gpu_benchmark_dataset_complete_request import GpuBenchmarkDatasetCompleteRequest
from datadog_api_client.v2.model.gpu_benchmark_dataset_type import GpuBenchmarkDatasetType
from uuid import UUID

body = GpuBenchmarkDatasetCompleteRequest(
    data=GpuBenchmarkDatasetCompleteData(
        attributes=GpuBenchmarkDatasetCompleteAttributes(
            part_count=3,
        ),
        id=UUID("00000000-0000-0000-0000-000000000000"),
        type=GpuBenchmarkDatasetType.GPU_BENCHMARK_DATASETS,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["complete_gpu_benchmark_dataset"] = True
with ApiClient(configuration) as api_client:
    api_instance = GPUBenchmarksApi(api_client)
    response = api_instance.complete_gpu_benchmark_dataset(
        dataset_id=UUID("9b1deb4d-3b7d-4bad-9bdd-2b0d7b3dcb6d"), body=body
    )

    print(response)
