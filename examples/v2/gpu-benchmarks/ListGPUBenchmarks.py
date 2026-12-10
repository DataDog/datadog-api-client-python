"""
List GPU benchmarks returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.gpu_benchmarks_api import GPUBenchmarksApi

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["list_gpu_benchmarks"] = True
with ApiClient(configuration) as api_client:
    api_instance = GPUBenchmarksApi(api_client)
    response = api_instance.list_gpu_benchmarks()

    print(response)
