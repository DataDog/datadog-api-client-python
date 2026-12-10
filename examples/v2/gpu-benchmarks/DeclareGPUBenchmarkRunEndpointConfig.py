"""
Declare a run's endpoint configuration returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.gpu_benchmarks_api import GPUBenchmarksApi
from datadog_api_client.v2.model.gpu_benchmark_config_group_role import GpuBenchmarkConfigGroupRole
from datadog_api_client.v2.model.gpu_benchmark_endpoint_config_attributes import GpuBenchmarkEndpointConfigAttributes
from datadog_api_client.v2.model.gpu_benchmark_endpoint_config_data import GpuBenchmarkEndpointConfigData
from datadog_api_client.v2.model.gpu_benchmark_endpoint_config_group import GpuBenchmarkEndpointConfigGroup
from datadog_api_client.v2.model.gpu_benchmark_endpoint_config_request import GpuBenchmarkEndpointConfigRequest
from datadog_api_client.v2.model.gpu_benchmark_endpoint_config_setting import GpuBenchmarkEndpointConfigSetting
from datadog_api_client.v2.model.gpu_benchmark_endpoint_config_source import GpuBenchmarkEndpointConfigSource
from datadog_api_client.v2.model.gpu_benchmark_endpoint_config_type import GpuBenchmarkEndpointConfigType
from datadog_api_client.v2.model.gpu_benchmark_inference_engine import GpuBenchmarkInferenceEngine
from datetime import datetime
from dateutil.tz import tzutc
from uuid import UUID

body = GpuBenchmarkEndpointConfigRequest(
    data=GpuBenchmarkEndpointConfigData(
        attributes=GpuBenchmarkEndpointConfigAttributes(
            captured_at=datetime(2026, 11, 23, 15, 0, tzinfo=tzutc()),
            engine=GpuBenchmarkInferenceEngine.VLLM,
            engine_version="a6a8c560",
            groups=[
                GpuBenchmarkEndpointConfigGroup(
                    block_size=16,
                    data_parallel=1,
                    expert_parallel=1,
                    gpu_memory_utilization=0.9,
                    gpu_model="NVIDIA H100 80GB HBM3",
                    gpus_per_replica=8,
                    image="vllm/vllm-openai:v0.6.3",
                    instance_type="p5.48xlarge",
                    kv_cache_dtype="fp8",
                    kv_cache_size_tokens=1048576,
                    kv_offloading="lmcache",
                    max_batched_tokens=8192,
                    max_model_len=131072,
                    max_num_seqs=256,
                    pipeline_parallel=1,
                    prefix_caching=True,
                    quantization="fp8",
                    replicas=2,
                    role=GpuBenchmarkConfigGroupRole.AGGREGATED,
                    settings=[
                        GpuBenchmarkEndpointConfigSetting(
                            name="engine.hicache_size",
                            value="120",
                        ),
                    ],
                    speculative_decoding="eagle",
                    tensor_parallel=8,
                ),
            ],
            model="datadog/scout-1.0",
            source=GpuBenchmarkEndpointConfigSource.BASETEN_API,
        ),
        id=UUID("0c1d2e3f-4a5b-4c6d-8e7f-a0b1c2d3e4f5"),
        type=GpuBenchmarkEndpointConfigType.GPU_BENCHMARK_ENDPOINT_CONFIGS,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["declare_gpu_benchmark_run_endpoint_config"] = True
with ApiClient(configuration) as api_client:
    api_instance = GPUBenchmarksApi(api_client)
    response = api_instance.declare_gpu_benchmark_run_endpoint_config(
        run_id=UUID("9b1deb4d-3b7d-4bad-9bdd-2b0d7b3dcb6d"), body=body
    )

    print(response)
