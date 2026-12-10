"""
Update a GPU benchmark returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.gpu_benchmarks_api import GPUBenchmarksApi
from datadog_api_client.v2.model.gpu_benchmark_type import GpuBenchmarkType
from datadog_api_client.v2.model.gpu_benchmark_update_attributes import GpuBenchmarkUpdateAttributes
from datadog_api_client.v2.model.gpu_benchmark_update_data import GpuBenchmarkUpdateData
from datadog_api_client.v2.model.gpu_benchmark_update_request import GpuBenchmarkUpdateRequest

# there is a valid "gpu_benchmark" in the system
GPU_BENCHMARK_DATA_ID = environ["GPU_BENCHMARK_DATA_ID"]

body = GpuBenchmarkUpdateRequest(
    data=GpuBenchmarkUpdateData(
        id=GPU_BENCHMARK_DATA_ID,
        type=GpuBenchmarkType.GPU_BENCHMARKS,
        attributes=GpuBenchmarkUpdateAttributes(
            name="Example-GPU-Benchmark-renamed",
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["update_gpu_benchmark"] = True
with ApiClient(configuration) as api_client:
    api_instance = GPUBenchmarksApi(api_client)
    response = api_instance.update_gpu_benchmark(benchmark_id=GPU_BENCHMARK_DATA_ID, body=body)

    print(response)
