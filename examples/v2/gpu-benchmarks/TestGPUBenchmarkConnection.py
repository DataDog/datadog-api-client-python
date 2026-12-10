"""
Test the connection to an endpoint returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.gpu_benchmarks_api import GPUBenchmarksApi
from datadog_api_client.v2.model.gpu_benchmark_connection_test_create_attributes import (
    GpuBenchmarkConnectionTestCreateAttributes,
)
from datadog_api_client.v2.model.gpu_benchmark_connection_test_create_data import GpuBenchmarkConnectionTestCreateData
from datadog_api_client.v2.model.gpu_benchmark_connection_test_request import GpuBenchmarkConnectionTestRequest
from datadog_api_client.v2.model.gpu_benchmark_connection_test_type import GpuBenchmarkConnectionTestType
from datadog_api_client.v2.model.gpu_benchmark_endpoint_input import GpuBenchmarkEndpointInput
from datadog_api_client.v2.model.gpu_benchmark_extra_body import GpuBenchmarkExtraBody
from datadog_api_client.v2.model.gpu_benchmark_header_input import GpuBenchmarkHeaderInput

body = GpuBenchmarkConnectionTestRequest(
    data=GpuBenchmarkConnectionTestCreateData(
        attributes=GpuBenchmarkConnectionTestCreateAttributes(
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
        ),
        type=GpuBenchmarkConnectionTestType.GPU_BENCHMARK_CONNECTION_TESTS,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["test_gpu_benchmark_connection"] = True
with ApiClient(configuration) as api_client:
    api_instance = GPUBenchmarksApi(api_client)
    response = api_instance.test_gpu_benchmark_connection(body=body)

    print(response)
