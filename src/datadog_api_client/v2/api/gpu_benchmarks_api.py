# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Any, Dict, Union

from datadog_api_client.api_client import ApiClient, Endpoint as _Endpoint
from datadog_api_client.configuration import Configuration
from datadog_api_client.model_utils import (
    file_type,
    UnsetType,
    unset,
    UUID,
)
from datadog_api_client.v2.model.gpu_benchmarks_response import GpuBenchmarksResponse
from datadog_api_client.v2.model.gpu_benchmark_deployment_source import GpuBenchmarkDeploymentSource
from datadog_api_client.v2.model.gpu_benchmark_deployment_tag_key import GpuBenchmarkDeploymentTagKey
from datadog_api_client.v2.model.gpu_benchmark_response import GpuBenchmarkResponse
from datadog_api_client.v2.model.gpu_benchmark_create_request import GpuBenchmarkCreateRequest
from datadog_api_client.v2.model.gpu_benchmark_datasets_response import GpuBenchmarkDatasetsResponse
from datadog_api_client.v2.model.gpu_benchmark_dataset_response import GpuBenchmarkDatasetResponse
from datadog_api_client.v2.model.gpu_benchmark_dataset_create_request import GpuBenchmarkDatasetCreateRequest
from datadog_api_client.v2.model.gpu_benchmark_dataset_complete_request import GpuBenchmarkDatasetCompleteRequest
from datadog_api_client.v2.model.gpu_benchmark_dataset_part_response import GpuBenchmarkDatasetPartResponse
from datadog_api_client.v2.model.gpu_benchmark_run_response import GpuBenchmarkRunResponse
from datadog_api_client.v2.model.gpu_benchmark_run_comparison_response import GpuBenchmarkRunComparisonResponse
from datadog_api_client.v2.model.gpu_benchmark_endpoint_config_request import GpuBenchmarkEndpointConfigRequest
from datadog_api_client.v2.model.gpu_benchmark_sweep_response import GpuBenchmarkSweepResponse
from datadog_api_client.v2.model.gpu_benchmark_sweep_comparison_response import GpuBenchmarkSweepComparisonResponse
from datadog_api_client.v2.model.gpu_benchmark_connection_test_response import GpuBenchmarkConnectionTestResponse
from datadog_api_client.v2.model.gpu_benchmark_connection_test_request import GpuBenchmarkConnectionTestRequest
from datadog_api_client.v2.model.gpu_benchmark_update_request import GpuBenchmarkUpdateRequest
from datadog_api_client.v2.model.gpu_benchmark_runs_response import GpuBenchmarkRunsResponse
from datadog_api_client.v2.model.gpu_benchmark_sweeps_response import GpuBenchmarkSweepsResponse
from datadog_api_client.v2.model.gpu_benchmark_sweep_create_request import GpuBenchmarkSweepCreateRequest


class GPUBenchmarksApi:
    """
    GPU Benchmarks send load to an OpenAI-compatible inference endpoint and measure how fast it serves your users: time to first token, time per output token, throughput, and errors, at the load you set. Datadog compares each run with previous runs and, when GPU Monitoring identifies them, records the GPUs and inference server behind the endpoint. Benchmarks can also run in your own Kubernetes cluster through its Cluster Agent's Private Action Runner, and can replay datasets of your own traffic.
    """

    def __init__(self, api_client=None):
        if api_client is None:
            api_client = ApiClient(Configuration())
        self.api_client = api_client

        self._cancel_gpu_benchmark_run_endpoint = _Endpoint(
            settings={
                "response_type": (GpuBenchmarkRunResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/gpu/benchmarks/runs/{run_id}/cancel",
                "operation_id": "cancel_gpu_benchmark_run",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "run_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "run_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._cancel_gpu_benchmark_sweep_endpoint = _Endpoint(
            settings={
                "response_type": (GpuBenchmarkSweepResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/gpu/benchmarks/sweeps/{sweep_id}/cancel",
                "operation_id": "cancel_gpu_benchmark_sweep",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "sweep_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "sweep_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._compare_gpu_benchmark_run_endpoint = _Endpoint(
            settings={
                "response_type": (GpuBenchmarkRunComparisonResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/gpu/benchmarks/runs/{run_id}/compare",
                "operation_id": "compare_gpu_benchmark_run",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "run_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "run_id",
                    "location": "path",
                },
                "_with": {
                    "openapi_types": (UUID,),
                    "attribute": "with",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._compare_gpu_benchmark_sweep_endpoint = _Endpoint(
            settings={
                "response_type": (GpuBenchmarkSweepComparisonResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/gpu/benchmarks/sweeps/{sweep_id}/compare",
                "operation_id": "compare_gpu_benchmark_sweep",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "sweep_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "sweep_id",
                    "location": "path",
                },
                "_with": {
                    "openapi_types": (UUID,),
                    "attribute": "with",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._complete_gpu_benchmark_dataset_endpoint = _Endpoint(
            settings={
                "response_type": (GpuBenchmarkDatasetResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/gpu/benchmarks/datasets/{dataset_id}/complete",
                "operation_id": "complete_gpu_benchmark_dataset",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "dataset_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "dataset_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (GpuBenchmarkDatasetCompleteRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_gpu_benchmark_endpoint = _Endpoint(
            settings={
                "response_type": (GpuBenchmarkResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/gpu/benchmarks",
                "operation_id": "create_gpu_benchmark",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (GpuBenchmarkCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_gpu_benchmark_dataset_endpoint = _Endpoint(
            settings={
                "response_type": (GpuBenchmarkDatasetResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/gpu/benchmarks/datasets",
                "operation_id": "create_gpu_benchmark_dataset",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (GpuBenchmarkDatasetCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_gpu_benchmark_run_endpoint = _Endpoint(
            settings={
                "response_type": (GpuBenchmarkRunResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/gpu/benchmarks/{benchmark_id}/runs",
                "operation_id": "create_gpu_benchmark_run",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "benchmark_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "benchmark_id",
                    "location": "path",
                },
                "idempotency_key": {
                    "validation": {
                        "max_length": 255,
                    },
                    "openapi_types": (str,),
                    "attribute": "Idempotency-Key",
                    "location": "header",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._create_gpu_benchmark_sweep_endpoint = _Endpoint(
            settings={
                "response_type": (GpuBenchmarkSweepResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/gpu/benchmarks/{benchmark_id}/sweeps",
                "operation_id": "create_gpu_benchmark_sweep",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "benchmark_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "benchmark_id",
                    "location": "path",
                },
                "idempotency_key": {
                    "validation": {
                        "max_length": 255,
                    },
                    "openapi_types": (str,),
                    "attribute": "Idempotency-Key",
                    "location": "header",
                },
                "body": {
                    "required": True,
                    "openapi_types": (GpuBenchmarkSweepCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._declare_gpu_benchmark_run_endpoint_config_endpoint = _Endpoint(
            settings={
                "response_type": (GpuBenchmarkRunResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/gpu/benchmarks/runs/{run_id}/endpoint_config",
                "operation_id": "declare_gpu_benchmark_run_endpoint_config",
                "http_method": "PUT",
                "version": "v2",
            },
            params_map={
                "run_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "run_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (GpuBenchmarkEndpointConfigRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._delete_gpu_benchmark_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/gpu/benchmarks/{benchmark_id}",
                "operation_id": "delete_gpu_benchmark",
                "http_method": "DELETE",
                "version": "v2",
            },
            params_map={
                "benchmark_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "benchmark_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_gpu_benchmark_dataset_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/gpu/benchmarks/datasets/{dataset_id}",
                "operation_id": "delete_gpu_benchmark_dataset",
                "http_method": "DELETE",
                "version": "v2",
            },
            params_map={
                "dataset_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "dataset_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._get_gpu_benchmark_endpoint = _Endpoint(
            settings={
                "response_type": (GpuBenchmarkResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/gpu/benchmarks/{benchmark_id}",
                "operation_id": "get_gpu_benchmark",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "benchmark_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "benchmark_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_gpu_benchmark_dataset_endpoint = _Endpoint(
            settings={
                "response_type": (GpuBenchmarkDatasetResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/gpu/benchmarks/datasets/{dataset_id}",
                "operation_id": "get_gpu_benchmark_dataset",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "dataset_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "dataset_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_gpu_benchmark_run_endpoint = _Endpoint(
            settings={
                "response_type": (GpuBenchmarkRunResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/gpu/benchmarks/runs/{run_id}",
                "operation_id": "get_gpu_benchmark_run",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "run_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "run_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_gpu_benchmark_sweep_endpoint = _Endpoint(
            settings={
                "response_type": (GpuBenchmarkSweepResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/gpu/benchmarks/sweeps/{sweep_id}",
                "operation_id": "get_gpu_benchmark_sweep",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "sweep_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "sweep_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._import_gpu_benchmark_run_endpoint = _Endpoint(
            settings={
                "response_type": (GpuBenchmarkRunResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/gpu/benchmarks/{benchmark_id}/runs/import",
                "operation_id": "import_gpu_benchmark_run",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "benchmark_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "benchmark_id",
                    "location": "path",
                },
                "file": {
                    "openapi_types": (file_type,),
                    "attribute": "file",
                    "location": "form",
                },
                "utc_offset": {
                    "validation": {},
                    "openapi_types": (str,),
                    "attribute": "utc_offset",
                    "location": "form",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["multipart/form-data"]},
            api_client=api_client,
        )

        self._list_gpu_benchmark_datasets_endpoint = _Endpoint(
            settings={
                "response_type": (GpuBenchmarkDatasetsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/gpu/benchmarks/datasets",
                "operation_id": "list_gpu_benchmark_datasets",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "page_limit": {
                    "validation": {
                        "inclusive_maximum": 200,
                        "inclusive_minimum": 1,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[limit]",
                    "location": "query",
                },
                "page_offset": {
                    "validation": {
                        "inclusive_minimum": 0,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[offset]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_gpu_benchmark_runs_endpoint = _Endpoint(
            settings={
                "response_type": (GpuBenchmarkRunsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/gpu/benchmarks/{benchmark_id}/runs",
                "operation_id": "list_gpu_benchmark_runs",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "benchmark_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "benchmark_id",
                    "location": "path",
                },
                "filter_sweep_id": {
                    "openapi_types": (UUID,),
                    "attribute": "filter[sweep_id]",
                    "location": "query",
                },
                "page_limit": {
                    "validation": {
                        "inclusive_maximum": 200,
                        "inclusive_minimum": 1,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[limit]",
                    "location": "query",
                },
                "page_offset": {
                    "validation": {
                        "inclusive_minimum": 0,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[offset]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_gpu_benchmarks_endpoint = _Endpoint(
            settings={
                "response_type": (GpuBenchmarksResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/gpu/benchmarks",
                "operation_id": "list_gpu_benchmarks",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "filter_name": {
                    "openapi_types": (str,),
                    "attribute": "filter[name]",
                    "location": "query",
                },
                "filter_deployment_source": {
                    "openapi_types": (GpuBenchmarkDeploymentSource,),
                    "attribute": "filter[deployment.source]",
                    "location": "query",
                },
                "filter_deployment_tag_key": {
                    "openapi_types": (GpuBenchmarkDeploymentTagKey,),
                    "attribute": "filter[deployment.tag_key]",
                    "location": "query",
                },
                "filter_deployment_name": {
                    "openapi_types": (str,),
                    "attribute": "filter[deployment.name]",
                    "location": "query",
                },
                "filter_deployment_env": {
                    "openapi_types": (str,),
                    "attribute": "filter[deployment.env]",
                    "location": "query",
                },
                "filter_deployment_namespace": {
                    "openapi_types": (str,),
                    "attribute": "filter[deployment.namespace]",
                    "location": "query",
                },
                "filter_deployment_datacenter": {
                    "openapi_types": (str,),
                    "attribute": "filter[deployment.datacenter]",
                    "location": "query",
                },
                "page_limit": {
                    "validation": {
                        "inclusive_maximum": 200,
                        "inclusive_minimum": 1,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[limit]",
                    "location": "query",
                },
                "page_offset": {
                    "validation": {
                        "inclusive_minimum": 0,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[offset]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_gpu_benchmark_sweeps_endpoint = _Endpoint(
            settings={
                "response_type": (GpuBenchmarkSweepsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/gpu/benchmarks/{benchmark_id}/sweeps",
                "operation_id": "list_gpu_benchmark_sweeps",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "benchmark_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "benchmark_id",
                    "location": "path",
                },
                "page_limit": {
                    "validation": {
                        "inclusive_maximum": 200,
                        "inclusive_minimum": 1,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[limit]",
                    "location": "query",
                },
                "page_offset": {
                    "validation": {
                        "inclusive_minimum": 0,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[offset]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._test_gpu_benchmark_connection_endpoint = _Endpoint(
            settings={
                "response_type": (GpuBenchmarkConnectionTestResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/gpu/benchmarks/test-connection",
                "operation_id": "test_gpu_benchmark_connection",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (GpuBenchmarkConnectionTestRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_gpu_benchmark_endpoint = _Endpoint(
            settings={
                "response_type": (GpuBenchmarkResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/gpu/benchmarks/{benchmark_id}",
                "operation_id": "update_gpu_benchmark",
                "http_method": "PATCH",
                "version": "v2",
            },
            params_map={
                "benchmark_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "benchmark_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (GpuBenchmarkUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._upload_gpu_benchmark_dataset_part_endpoint = _Endpoint(
            settings={
                "response_type": (GpuBenchmarkDatasetPartResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/gpu/benchmarks/datasets/{dataset_id}/parts/{part}",
                "operation_id": "upload_gpu_benchmark_dataset_part",
                "http_method": "PUT",
                "version": "v2",
            },
            params_map={
                "dataset_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "dataset_id",
                    "location": "path",
                },
                "part": {
                    "required": True,
                    "validation": {
                        "inclusive_maximum": 16,
                        "inclusive_minimum": 1,
                    },
                    "openapi_types": (int,),
                    "attribute": "part",
                    "location": "path",
                },
                "file": {
                    "required": True,
                    "openapi_types": (file_type,),
                    "attribute": "file",
                    "location": "form",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["multipart/form-data"]},
            api_client=api_client,
        )

    def cancel_gpu_benchmark_run(
        self,
        run_id: UUID,
    ) -> GpuBenchmarkRunResponse:
        """Cancel a GPU benchmark run.

        Cancel a GPU inference benchmark run. The run stops asynchronously: its status becomes ``cancelled`` once traffic has stopped.

        :param run_id: ID of the run.
        :type run_id: UUID
        :rtype: GpuBenchmarkRunResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["run_id"] = run_id

        return self._cancel_gpu_benchmark_run_endpoint.call_with_http_info(**kwargs)

    def cancel_gpu_benchmark_sweep(
        self,
        sweep_id: UUID,
    ) -> GpuBenchmarkSweepResponse:
        """Cancel a GPU benchmark sweep.

        Cancel a load sweep. The step in progress stops asynchronously; the sweep's status becomes ``cancelled`` once it has.

        :param sweep_id: ID of the sweep.
        :type sweep_id: UUID
        :rtype: GpuBenchmarkSweepResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["sweep_id"] = sweep_id

        return self._cancel_gpu_benchmark_sweep_endpoint.call_with_http_info(**kwargs)

    def compare_gpu_benchmark_run(
        self,
        run_id: UUID,
        *,
        _with: Union[UUID, UnsetType] = unset,
    ) -> GpuBenchmarkRunComparisonResponse:
        """Compare a GPU benchmark run.

        Compare a GPU inference benchmark run with another run: the settings that differ, whether they are comparable, the deltas of the headline numbers with noise markers, and a verdict. Without ``with`` , the run is compared with its benchmark's baseline run, or the previous completed run of the benchmark with the same definition. The other run may belong to another benchmark of the organization, for example a hosted API: their endpoints then differ by design.

        :param run_id: ID of the run.
        :type run_id: UUID
        :param _with: The run to compare with.
        :type _with: UUID, optional
        :rtype: GpuBenchmarkRunComparisonResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["run_id"] = run_id

        if _with is not unset:
            kwargs["_with"] = _with

        return self._compare_gpu_benchmark_run_endpoint.call_with_http_info(**kwargs)

    def compare_gpu_benchmark_sweep(
        self,
        sweep_id: UUID,
        *,
        _with: Union[UUID, UnsetType] = unset,
    ) -> GpuBenchmarkSweepComparisonResponse:
        """Compare a GPU benchmark sweep.

        Compare each completed step of a GPU inference benchmark sweep with the step of another sweep at the same concurrency. Without ``with`` , each step is compared with its benchmark's baseline (or the baseline sweep's step at the same concurrency) or its previous completed run.

        :param sweep_id: ID of the sweep.
        :type sweep_id: UUID
        :param _with: The sweep to compare with.
        :type _with: UUID, optional
        :rtype: GpuBenchmarkSweepComparisonResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["sweep_id"] = sweep_id

        if _with is not unset:
            kwargs["_with"] = _with

        return self._compare_gpu_benchmark_sweep_endpoint.call_with_http_info(**kwargs)

    def complete_gpu_benchmark_dataset(
        self,
        dataset_id: UUID,
        body: GpuBenchmarkDatasetCompleteRequest,
    ) -> GpuBenchmarkDatasetResponse:
        """Complete a GPU benchmark dataset upload.

        Complete a dataset's upload: every part from 1 to ``part_count`` must be uploaded.
        The dataset becomes ready and can no longer change. A dataset in a cluster has nothing
        to complete, so the request returns 409 for it.

        :param dataset_id: The dataset ID.
        :type dataset_id: UUID
        :type body: GpuBenchmarkDatasetCompleteRequest
        :rtype: GpuBenchmarkDatasetResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["dataset_id"] = dataset_id

        kwargs["body"] = body

        return self._complete_gpu_benchmark_dataset_endpoint.call_with_http_info(**kwargs)

    def create_gpu_benchmark(
        self,
        body: GpuBenchmarkCreateRequest,
    ) -> GpuBenchmarkResponse:
        """Create a GPU benchmark.

        Create a GPU inference benchmark. Runs execute from Datadog against a public endpoint, or, with the ``cluster`` location, in your Kubernetes cluster against any endpoint it can reach. Header values are write-only: responses only include header names.

        :type body: GpuBenchmarkCreateRequest
        :rtype: GpuBenchmarkResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_gpu_benchmark_endpoint.call_with_http_info(**kwargs)

    def create_gpu_benchmark_dataset(
        self,
        body: GpuBenchmarkDatasetCreateRequest,
    ) -> GpuBenchmarkDatasetResponse:
        """Create a GPU benchmark dataset.

        Create a dataset, for benchmarks that replay the organization's own traffic (Mooncake
        or Weka traces). By default the dataset is uploaded: upload its parts, then complete it.
        With a ``cluster`` location, the dataset stays on a volume of that cluster, which only
        benchmarks that run there can replay: it is ready once created and has no parts.
        An organization can have at most 20 datasets.

        :type body: GpuBenchmarkDatasetCreateRequest
        :rtype: GpuBenchmarkDatasetResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_gpu_benchmark_dataset_endpoint.call_with_http_info(**kwargs)

    def create_gpu_benchmark_run(
        self,
        benchmark_id: UUID,
        *,
        idempotency_key: Union[str, UnsetType] = unset,
    ) -> GpuBenchmarkRunResponse:
        """Start a GPU benchmark run.

        Start a run of a GPU inference benchmark on its current definition. The run executes asynchronously: poll it until its status is final. A benchmark runs one run or sweep at a time.

        :param benchmark_id: ID of the benchmark.
        :type benchmark_id: UUID
        :param idempotency_key: A request with the same key as an earlier one for this benchmark returns the outcome of that request instead of starting another.
        :type idempotency_key: str, optional
        :rtype: GpuBenchmarkRunResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["benchmark_id"] = benchmark_id

        if idempotency_key is not unset:
            kwargs["idempotency_key"] = idempotency_key

        return self._create_gpu_benchmark_run_endpoint.call_with_http_info(**kwargs)

    def create_gpu_benchmark_sweep(
        self,
        benchmark_id: UUID,
        body: GpuBenchmarkSweepCreateRequest,
        *,
        idempotency_key: Union[str, UnsetType] = unset,
    ) -> GpuBenchmarkSweepResponse:
        """Start a GPU benchmark sweep.

        Start a load sweep of a GPU inference benchmark: runs at several concurrency levels, one after another, on the benchmark's current definition and targets. A ``search`` finds the highest concurrency whose share of requests within the targets reaches ``goodput_threshold`` , and needs targets; a ``curve`` runs every level of ``concurrency_levels``. A benchmark runs one run or sweep at a time.

        :param benchmark_id: ID of the benchmark.
        :type benchmark_id: UUID
        :type body: GpuBenchmarkSweepCreateRequest
        :param idempotency_key: A request with the same key as an earlier one for this benchmark returns the outcome of that request instead of starting another.
        :type idempotency_key: str, optional
        :rtype: GpuBenchmarkSweepResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["benchmark_id"] = benchmark_id

        if idempotency_key is not unset:
            kwargs["idempotency_key"] = idempotency_key

        kwargs["body"] = body

        return self._create_gpu_benchmark_sweep_endpoint.call_with_http_info(**kwargs)

    def declare_gpu_benchmark_run_endpoint_config(
        self,
        run_id: UUID,
        body: GpuBenchmarkEndpointConfigRequest,
    ) -> GpuBenchmarkRunResponse:
        """Declare a run's endpoint configuration.

        Declare how a hosted endpoint was configured during a run, for endpoints whose configuration Datadog can't capture from the organization's data, such as a model provider's API. It is stored as the run's ``start`` deployment configuration, each setting with the declared ``source`` ; sending it again replaces it. Runs of a benchmark linked to a deployment are refused: their configuration is captured.

        :param run_id: ID of the run.
        :type run_id: UUID
        :type body: GpuBenchmarkEndpointConfigRequest
        :rtype: GpuBenchmarkRunResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["run_id"] = run_id

        kwargs["body"] = body

        return self._declare_gpu_benchmark_run_endpoint_config_endpoint.call_with_http_info(**kwargs)

    def delete_gpu_benchmark(
        self,
        benchmark_id: UUID,
    ) -> None:
        """Delete a GPU benchmark.

        Delete a GPU inference benchmark and its runs. A benchmark with a run in progress cannot be deleted.

        :param benchmark_id: ID of the benchmark.
        :type benchmark_id: UUID
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["benchmark_id"] = benchmark_id

        return self._delete_gpu_benchmark_endpoint.call_with_http_info(**kwargs)

    def delete_gpu_benchmark_dataset(
        self,
        dataset_id: UUID,
    ) -> None:
        """Delete a GPU benchmark dataset.

        Delete a benchmark dataset and its content. A dataset that a benchmark or a run
        in progress uses cannot be deleted.

        :param dataset_id: The dataset ID.
        :type dataset_id: UUID
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["dataset_id"] = dataset_id

        return self._delete_gpu_benchmark_dataset_endpoint.call_with_http_info(**kwargs)

    def get_gpu_benchmark(
        self,
        benchmark_id: UUID,
    ) -> GpuBenchmarkResponse:
        """Get a GPU benchmark.

        Get a GPU inference benchmark.

        :param benchmark_id: ID of the benchmark.
        :type benchmark_id: UUID
        :rtype: GpuBenchmarkResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["benchmark_id"] = benchmark_id

        return self._get_gpu_benchmark_endpoint.call_with_http_info(**kwargs)

    def get_gpu_benchmark_dataset(
        self,
        dataset_id: UUID,
    ) -> GpuBenchmarkDatasetResponse:
        """Get a GPU benchmark dataset.

        Get a benchmark dataset. Its content is never returned.

        :param dataset_id: The dataset ID.
        :type dataset_id: UUID
        :rtype: GpuBenchmarkDatasetResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["dataset_id"] = dataset_id

        return self._get_gpu_benchmark_dataset_endpoint.call_with_http_info(**kwargs)

    def get_gpu_benchmark_run(
        self,
        run_id: UUID,
    ) -> GpuBenchmarkRunResponse:
        """Get a GPU benchmark run.

        Get a GPU inference benchmark run, with its results and the deployment's configuration.

        :param run_id: ID of the run.
        :type run_id: UUID
        :rtype: GpuBenchmarkRunResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["run_id"] = run_id

        return self._get_gpu_benchmark_run_endpoint.call_with_http_info(**kwargs)

    def get_gpu_benchmark_sweep(
        self,
        sweep_id: UUID,
    ) -> GpuBenchmarkSweepResponse:
        """Get a GPU benchmark sweep.

        Get a load sweep with its steps: each step's run, status, results and whether it met the targets.

        :param sweep_id: ID of the sweep.
        :type sweep_id: UUID
        :rtype: GpuBenchmarkSweepResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["sweep_id"] = sweep_id

        return self._get_gpu_benchmark_sweep_endpoint.call_with_http_info(**kwargs)

    def import_gpu_benchmark_run(
        self,
        benchmark_id: UUID,
        *,
        file: Union[file_type, UnsetType] = unset,
        utc_offset: Union[str, UnsetType] = unset,
    ) -> GpuBenchmarkRunResponse:
        """Import a GPU benchmark run.

        Import a GPU inference benchmark that you ran yourself with NVIDIA AIPerf 0.13 or later.
        Send its summary file, ``profile_export_aiperf.json`` , as the multipart field ``file``. It can be
        at most 16 MiB. The run is recorded as ``completed`` on the benchmark's current definition, with
        ``source`` set to ``imported``. Its ``created_at`` and ``finished_at`` are the file's ``start_time`` and
        ``end_time``. Imported runs have the summary's numbers only: no metrics during the run, request
        distributions or captured deployment configuration. When the run settings match, comparing an
        imported run with a run that was not imported reports ``source_changed`` , because they were
        measured from different networks.

        AIPerf writes ``start_time`` and ``end_time`` in the time zone of the machine that ran it, without an
        offset. Send that time zone's offset, like ``+02:00`` , as the multipart field ``utc_offset`` , or the
        times are read as UTC.

        The file is refused if it is not an AIPerf summary, comes from a cancelled run, has no successful
        request, has a negative or out-of-range value, starts before 2025, or ends in the future. An
        organization can import the same file only once: importing it again returns 409.

        :param benchmark_id: ID of the benchmark.
        :type benchmark_id: UUID
        :param file: The run's AIPerf summary file, ``profile_export_aiperf.json`` , from AIPerf 0.13 or later. Required.
        :type file: file_type, optional
        :param utc_offset: The UTC offset of the file's ``start_time`` and ``end_time`` when they have none, from ``-12:00`` to
            ``+14:00``. Times with an offset keep it. Defaults to UTC.
        :type utc_offset: str, optional
        :rtype: GpuBenchmarkRunResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["benchmark_id"] = benchmark_id

        if file is not unset:
            kwargs["file"] = file

        if utc_offset is not unset:
            kwargs["utc_offset"] = utc_offset

        return self._import_gpu_benchmark_run_endpoint.call_with_http_info(**kwargs)

    def list_gpu_benchmark_datasets(
        self,
        *,
        page_limit: Union[int, UnsetType] = unset,
        page_offset: Union[int, UnsetType] = unset,
    ) -> GpuBenchmarkDatasetsResponse:
        """List GPU benchmark datasets.

        List the organization's benchmark datasets, newest first.

        :param page_limit: Maximum number of datasets to return, up to 200.
        :type page_limit: int, optional
        :param page_offset: Number of datasets to skip.
        :type page_offset: int, optional
        :rtype: GpuBenchmarkDatasetsResponse
        """
        kwargs: Dict[str, Any] = {}
        if page_limit is not unset:
            kwargs["page_limit"] = page_limit

        if page_offset is not unset:
            kwargs["page_offset"] = page_offset

        return self._list_gpu_benchmark_datasets_endpoint.call_with_http_info(**kwargs)

    def list_gpu_benchmark_runs(
        self,
        benchmark_id: UUID,
        *,
        filter_sweep_id: Union[UUID, UnsetType] = unset,
        page_limit: Union[int, UnsetType] = unset,
        page_offset: Union[int, UnsetType] = unset,
    ) -> GpuBenchmarkRunsResponse:
        """List the runs of a GPU benchmark.

        List the runs of a GPU inference benchmark, newest first.

        :param benchmark_id: ID of the benchmark.
        :type benchmark_id: UUID
        :param filter_sweep_id: Only return the runs of this sweep.
        :type filter_sweep_id: UUID, optional
        :param page_limit: Maximum number of runs to return.
        :type page_limit: int, optional
        :param page_offset: Number of runs to skip.
        :type page_offset: int, optional
        :rtype: GpuBenchmarkRunsResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["benchmark_id"] = benchmark_id

        if filter_sweep_id is not unset:
            kwargs["filter_sweep_id"] = filter_sweep_id

        if page_limit is not unset:
            kwargs["page_limit"] = page_limit

        if page_offset is not unset:
            kwargs["page_offset"] = page_offset

        return self._list_gpu_benchmark_runs_endpoint.call_with_http_info(**kwargs)

    def list_gpu_benchmarks(
        self,
        *,
        filter_name: Union[str, UnsetType] = unset,
        filter_deployment_source: Union[GpuBenchmarkDeploymentSource, UnsetType] = unset,
        filter_deployment_tag_key: Union[GpuBenchmarkDeploymentTagKey, UnsetType] = unset,
        filter_deployment_name: Union[str, UnsetType] = unset,
        filter_deployment_env: Union[str, UnsetType] = unset,
        filter_deployment_namespace: Union[str, UnsetType] = unset,
        filter_deployment_datacenter: Union[str, UnsetType] = unset,
        page_limit: Union[int, UnsetType] = unset,
        page_offset: Union[int, UnsetType] = unset,
    ) -> GpuBenchmarksResponse:
        """List GPU benchmarks.

        List the GPU inference benchmarks of your organization, most recently updated first.

        :param filter_name: Only return benchmarks whose name contains this value, case-insensitive.
        :type filter_name: str, optional
        :param filter_deployment_source: Only return benchmarks linked to a model deployment read from this source ( ``dynamo`` , ``vllm`` or ``sglang`` ).
        :type filter_deployment_source: GpuBenchmarkDeploymentSource, optional
        :param filter_deployment_tag_key: Only return benchmarks linked to a model deployment named by this tag ( ``dynamo_graph_deployment`` , ``app`` or ``service`` ).
        :type filter_deployment_tag_key: GpuBenchmarkDeploymentTagKey, optional
        :param filter_deployment_name: Only return benchmarks linked to a model deployment with this name, the value of its tag.
        :type filter_deployment_name: str, optional
        :param filter_deployment_env: Only return benchmarks linked to a model deployment in this env.
        :type filter_deployment_env: str, optional
        :param filter_deployment_namespace: Only return benchmarks linked to a model deployment in this Kubernetes namespace.
        :type filter_deployment_namespace: str, optional
        :param filter_deployment_datacenter: Only return benchmarks linked to a model deployment in this datacenter.
        :type filter_deployment_datacenter: str, optional
        :param page_limit: Maximum number of benchmarks to return.
        :type page_limit: int, optional
        :param page_offset: Number of benchmarks to skip.
        :type page_offset: int, optional
        :rtype: GpuBenchmarksResponse
        """
        kwargs: Dict[str, Any] = {}
        if filter_name is not unset:
            kwargs["filter_name"] = filter_name

        if filter_deployment_source is not unset:
            kwargs["filter_deployment_source"] = filter_deployment_source

        if filter_deployment_tag_key is not unset:
            kwargs["filter_deployment_tag_key"] = filter_deployment_tag_key

        if filter_deployment_name is not unset:
            kwargs["filter_deployment_name"] = filter_deployment_name

        if filter_deployment_env is not unset:
            kwargs["filter_deployment_env"] = filter_deployment_env

        if filter_deployment_namespace is not unset:
            kwargs["filter_deployment_namespace"] = filter_deployment_namespace

        if filter_deployment_datacenter is not unset:
            kwargs["filter_deployment_datacenter"] = filter_deployment_datacenter

        if page_limit is not unset:
            kwargs["page_limit"] = page_limit

        if page_offset is not unset:
            kwargs["page_offset"] = page_offset

        return self._list_gpu_benchmarks_endpoint.call_with_http_info(**kwargs)

    def list_gpu_benchmark_sweeps(
        self,
        benchmark_id: UUID,
        *,
        page_limit: Union[int, UnsetType] = unset,
        page_offset: Union[int, UnsetType] = unset,
    ) -> GpuBenchmarkSweepsResponse:
        """List the sweeps of a GPU benchmark.

        List the load sweeps of a GPU inference benchmark, newest first, without their steps.

        :param benchmark_id: ID of the benchmark.
        :type benchmark_id: UUID
        :param page_limit: Maximum number of sweeps to return.
        :type page_limit: int, optional
        :param page_offset: Number of sweeps to skip.
        :type page_offset: int, optional
        :rtype: GpuBenchmarkSweepsResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["benchmark_id"] = benchmark_id

        if page_limit is not unset:
            kwargs["page_limit"] = page_limit

        if page_offset is not unset:
            kwargs["page_offset"] = page_offset

        return self._list_gpu_benchmark_sweeps_endpoint.call_with_http_info(**kwargs)

    def test_gpu_benchmark_connection(
        self,
        body: GpuBenchmarkConnectionTestRequest,
    ) -> GpuBenchmarkConnectionTestResponse:
        """Test the connection to an endpoint.

        Send one short chat completion to an endpoint, as a benchmark would define it, and report what came back: status, latency, output tokens and whether ``/v1/models`` lists the model. A failed request is a 200 with ``ok`` false. The test is sent from Datadog, whatever the location.

        :type body: GpuBenchmarkConnectionTestRequest
        :rtype: GpuBenchmarkConnectionTestResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._test_gpu_benchmark_connection_endpoint.call_with_http_info(**kwargs)

    def update_gpu_benchmark(
        self,
        benchmark_id: UUID,
        body: GpuBenchmarkUpdateRequest,
    ) -> GpuBenchmarkResponse:
        """Update a GPU benchmark.

        Update a GPU inference benchmark. Omitted fields are left unchanged. Changing the endpoint, the location or the workload increments ``definition_version``.

        :param benchmark_id: ID of the benchmark.
        :type benchmark_id: UUID
        :type body: GpuBenchmarkUpdateRequest
        :rtype: GpuBenchmarkResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["benchmark_id"] = benchmark_id

        kwargs["body"] = body

        return self._update_gpu_benchmark_endpoint.call_with_http_info(**kwargs)

    def upload_gpu_benchmark_dataset_part(
        self,
        dataset_id: UUID,
        part: int,
        file: file_type,
    ) -> GpuBenchmarkDatasetPartResponse:
        """Upload a GPU benchmark dataset part.

        Upload one part of a dataset whose status is ``uploading`` , as the multipart field ``file``.
        The part holds JSONL records, optionally gzipped, and ends with a newline. It can be at most
        64 MiB as sent and 512 MiB decompressed. Datadog checks every record against the dataset's
        format. Sending a part again replaces it. A dataset in a cluster has no parts, so the request
        returns 409 for it.

        :param dataset_id: The dataset ID.
        :type dataset_id: UUID
        :param part: The part number, from 1 to 16.
        :type part: int
        :param file: The part, as JSONL records, optionally gzipped, ending with a newline.
        :type file: file_type
        :rtype: GpuBenchmarkDatasetPartResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["dataset_id"] = dataset_id

        kwargs["part"] = part

        kwargs["file"] = file

        return self._upload_gpu_benchmark_dataset_part_endpoint.call_with_http_info(**kwargs)
