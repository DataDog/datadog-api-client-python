"""
Delete a GPU benchmark returns "No Content" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.gpu_benchmarks_api import GPUBenchmarksApi

# there is a valid "gpu_benchmark" in the system
GPU_BENCHMARK_DATA_ID = environ["GPU_BENCHMARK_DATA_ID"]

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["delete_gpu_benchmark"] = True
with ApiClient(configuration) as api_client:
    api_instance = GPUBenchmarksApi(api_client)
    api_instance.delete_gpu_benchmark(
        benchmark_id=GPU_BENCHMARK_DATA_ID,
    )
