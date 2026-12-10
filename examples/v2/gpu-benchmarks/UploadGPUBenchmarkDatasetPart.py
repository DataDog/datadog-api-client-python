"""
Upload a GPU benchmark dataset part returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.gpu_benchmarks_api import GPUBenchmarksApi
from uuid import UUID

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["upload_gpu_benchmark_dataset_part"] = True
with ApiClient(configuration) as api_client:
    api_instance = GPUBenchmarksApi(api_client)
    response = api_instance.upload_gpu_benchmark_dataset_part(
        dataset_id=UUID("9b1deb4d-3b7d-4bad-9bdd-2b0d7b3dcb6d"),
        part=9223372036854775807,
        file=open("gpu-benchmark-dataset-part.jsonl", "rb"),
    )

    print(response)
