"""
Get a GPU benchmark dataset returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.gpu_benchmarks_api import GPUBenchmarksApi

# there is a valid "gpu_benchmark_dataset" in the system
GPU_BENCHMARK_DATASET_DATA_ID = environ["GPU_BENCHMARK_DATASET_DATA_ID"]

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["get_gpu_benchmark_dataset"] = True
with ApiClient(configuration) as api_client:
    api_instance = GPUBenchmarksApi(api_client)
    response = api_instance.get_gpu_benchmark_dataset(
        dataset_id=GPU_BENCHMARK_DATASET_DATA_ID,
    )

    print(response)
