"""
Start a GPU benchmark sweep returns "Accepted" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.gpu_benchmarks_api import GPUBenchmarksApi
from datadog_api_client.v2.model.gpu_benchmark_sweep_create_attributes import GpuBenchmarkSweepCreateAttributes
from datadog_api_client.v2.model.gpu_benchmark_sweep_create_data import GpuBenchmarkSweepCreateData
from datadog_api_client.v2.model.gpu_benchmark_sweep_create_request import GpuBenchmarkSweepCreateRequest
from datadog_api_client.v2.model.gpu_benchmark_sweep_kind import GpuBenchmarkSweepKind
from datadog_api_client.v2.model.gpu_benchmark_sweep_type import GpuBenchmarkSweepType
from uuid import UUID

body = GpuBenchmarkSweepCreateRequest(
    data=GpuBenchmarkSweepCreateData(
        attributes=GpuBenchmarkSweepCreateAttributes(
            concurrency_levels=[
                1,
                2,
                4,
                8,
                16,
                32,
                64,
            ],
            goodput_threshold=0.95,
            kind=GpuBenchmarkSweepKind.SEARCH,
            max_concurrency=64,
            min_concurrency=1,
        ),
        type=GpuBenchmarkSweepType.GPU_BENCHMARK_SWEEPS,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["create_gpu_benchmark_sweep"] = True
with ApiClient(configuration) as api_client:
    api_instance = GPUBenchmarksApi(api_client)
    response = api_instance.create_gpu_benchmark_sweep(
        benchmark_id=UUID("9b1deb4d-3b7d-4bad-9bdd-2b0d7b3dcb6d"), body=body
    )

    print(response)
