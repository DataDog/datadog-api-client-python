# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    unset,
    UnsetType,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.gpu_benchmark_cost import GpuBenchmarkCost
    from datadog_api_client.v2.model.gpu_benchmark_deployment import GpuBenchmarkDeployment
    from datadog_api_client.v2.model.gpu_benchmark_deployment_config import GpuBenchmarkDeploymentConfig
    from datadog_api_client.v2.model.gpu_benchmark_endpoint import GpuBenchmarkEndpoint
    from datadog_api_client.v2.model.gpu_benchmark_gpu import GpuBenchmarkGpu
    from datadog_api_client.v2.model.gpu_benchmark_location import GpuBenchmarkLocation
    from datadog_api_client.v2.model.gpu_benchmark_run_source import GpuBenchmarkRunSource
    from datadog_api_client.v2.model.gpu_benchmark_run_status import GpuBenchmarkRunStatus
    from datadog_api_client.v2.model.gpu_benchmark_run_summary import GpuBenchmarkRunSummary
    from datadog_api_client.v2.model.gpu_benchmark_targets import GpuBenchmarkTargets
    from datadog_api_client.v2.model.gpu_benchmark_run_verdict import GpuBenchmarkRunVerdict
    from datadog_api_client.v2.model.gpu_benchmark_workload import GpuBenchmarkWorkload


class GpuBenchmarkRunAttributes(ModelNormal):
    validations = {
        "tags": {
            "max_items": 20,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.gpu_benchmark_cost import GpuBenchmarkCost
        from datadog_api_client.v2.model.gpu_benchmark_deployment import GpuBenchmarkDeployment
        from datadog_api_client.v2.model.gpu_benchmark_deployment_config import GpuBenchmarkDeploymentConfig
        from datadog_api_client.v2.model.gpu_benchmark_endpoint import GpuBenchmarkEndpoint
        from datadog_api_client.v2.model.gpu_benchmark_gpu import GpuBenchmarkGpu
        from datadog_api_client.v2.model.gpu_benchmark_location import GpuBenchmarkLocation
        from datadog_api_client.v2.model.gpu_benchmark_run_source import GpuBenchmarkRunSource
        from datadog_api_client.v2.model.gpu_benchmark_run_status import GpuBenchmarkRunStatus
        from datadog_api_client.v2.model.gpu_benchmark_run_summary import GpuBenchmarkRunSummary
        from datadog_api_client.v2.model.gpu_benchmark_targets import GpuBenchmarkTargets
        from datadog_api_client.v2.model.gpu_benchmark_run_verdict import GpuBenchmarkRunVerdict
        from datadog_api_client.v2.model.gpu_benchmark_workload import GpuBenchmarkWorkload

        return {
            "benchmark_id": (UUID,),
            "cancel_requested_at": (datetime,),
            "cost": (GpuBenchmarkCost,),
            "created_at": (datetime,),
            "created_by": (str,),
            "definition_version": (int,),
            "deployment": (GpuBenchmarkDeployment,),
            "deployment_config": (GpuBenchmarkDeploymentConfig,),
            "endpoint": (GpuBenchmarkEndpoint,),
            "finished_at": (datetime,),
            "gpu": (GpuBenchmarkGpu,),
            "imported_at": (datetime,),
            "location": (GpuBenchmarkLocation,),
            "max_duration_seconds": (int,),
            "reason": (str,),
            "source": (GpuBenchmarkRunSource,),
            "status": (GpuBenchmarkRunStatus,),
            "summary": (GpuBenchmarkRunSummary,),
            "sweep_id": (UUID,),
            "tags": ([str],),
            "targets": (GpuBenchmarkTargets,),
            "updated_at": (datetime,),
            "verdict": (GpuBenchmarkRunVerdict,),
            "workload": (GpuBenchmarkWorkload,),
        }

    attribute_map = {
        "benchmark_id": "benchmark_id",
        "cancel_requested_at": "cancel_requested_at",
        "cost": "cost",
        "created_at": "created_at",
        "created_by": "created_by",
        "definition_version": "definition_version",
        "deployment": "deployment",
        "deployment_config": "deployment_config",
        "endpoint": "endpoint",
        "finished_at": "finished_at",
        "gpu": "gpu",
        "imported_at": "imported_at",
        "location": "location",
        "max_duration_seconds": "max_duration_seconds",
        "reason": "reason",
        "source": "source",
        "status": "status",
        "summary": "summary",
        "sweep_id": "sweep_id",
        "tags": "tags",
        "targets": "targets",
        "updated_at": "updated_at",
        "verdict": "verdict",
        "workload": "workload",
    }

    def __init__(
        self_,
        benchmark_id: UUID,
        created_at: datetime,
        created_by: str,
        definition_version: int,
        endpoint: GpuBenchmarkEndpoint,
        location: GpuBenchmarkLocation,
        max_duration_seconds: int,
        status: GpuBenchmarkRunStatus,
        updated_at: datetime,
        workload: GpuBenchmarkWorkload,
        cancel_requested_at: Union[datetime, UnsetType] = unset,
        cost: Union[GpuBenchmarkCost, UnsetType] = unset,
        deployment: Union[GpuBenchmarkDeployment, UnsetType] = unset,
        deployment_config: Union[GpuBenchmarkDeploymentConfig, UnsetType] = unset,
        finished_at: Union[datetime, UnsetType] = unset,
        gpu: Union[GpuBenchmarkGpu, UnsetType] = unset,
        imported_at: Union[datetime, UnsetType] = unset,
        reason: Union[str, UnsetType] = unset,
        source: Union[GpuBenchmarkRunSource, UnsetType] = unset,
        summary: Union[GpuBenchmarkRunSummary, UnsetType] = unset,
        sweep_id: Union[UUID, UnsetType] = unset,
        tags: Union[List[str], UnsetType] = unset,
        targets: Union[GpuBenchmarkTargets, UnsetType] = unset,
        verdict: Union[GpuBenchmarkRunVerdict, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes of a GPU benchmark run. The endpoint, location, workload, deployment, tags and GPUs are the benchmark's when the run started.

        :param benchmark_id: ID of the benchmark.
        :type benchmark_id: UUID

        :param cancel_requested_at: When a cancel of the run was requested.
        :type cancel_requested_at: datetime, optional

        :param cost: Estimated cost of the GPUs serving the run, at the run's load: every GPU of the
            deployment as the run started (or else the benchmark's declared GPUs) counts for the
            whole time, and input tokens, CPU, networking, storage and idle time are left out. Set
            only when every GPU has a price: the benchmark's ``gpu.hour_price_usd`` , a Cloud Cost
            Management catalog price, or a list price. Computed when the run is read, so price updates
            apply to past runs.
        :type cost: GpuBenchmarkCost, optional

        :param created_at: When the run started.
        :type created_at: datetime

        :param created_by: UUID of the user who started the run.
        :type created_by: str

        :param definition_version: Version of the benchmark's run definition the run used.
        :type definition_version: int

        :param deployment: The model deployment behind the endpoint, as GPU Monitoring identifies it. Runs record it, so runs of different benchmarks can be compared by deployment. Not part of the run definition.
        :type deployment: GpuBenchmarkDeployment, optional

        :param deployment_config: How the run's deployment was configured, read from your Datadog data when the run started and when it ended. A phase is omitted until it is captured. Only returned when getting a single run.
        :type deployment_config: GpuBenchmarkDeploymentConfig, optional

        :param endpoint: The OpenAI-compatible chat completions endpoint under test.
        :type endpoint: GpuBenchmarkEndpoint

        :param finished_at: When the run reached a final status.
        :type finished_at: datetime, optional

        :param gpu: The GPUs behind the endpoint, as the benchmark declares them, for endpoints whose
            deployment configuration GPU Monitoring can't read, such as a hosted API. Sweep steps
            count GPUs from ``count`` when a run has no captured configuration, and runs are tagged
            ``gpu_type`` with ``type``. Not part of the run definition. On update, it replaces the
            declared GPUs as a whole, and ``{}`` clears them.
        :type gpu: GpuBenchmarkGpu, optional

        :param imported_at: When an imported run was imported. Its ``created_at`` and ``finished_at`` are when it ran.
        :type imported_at: datetime, optional

        :param location: Where runs execute. Part of the run definition.
        :type location: GpuBenchmarkLocation

        :param max_duration_seconds: The run is stopped if it lasts longer.
        :type max_duration_seconds: int

        :param reason: Why the run failed, was invalid or timed out.
        :type reason: str, optional

        :param source: Who ran the run: ``datadog`` from Datadog's infrastructure, ``cluster`` in your cluster through its Private Action Runner, or ``imported`` : run by you and imported from its AIPerf summary.
        :type source: GpuBenchmarkRunSource, optional

        :param status: Status of a run. ``queued`` , ``applying`` , ``running`` and ``collecting`` are in progress; ``completed`` , ``cancelled`` , ``failed`` , ``invalid`` and ``timeout`` are final.
        :type status: GpuBenchmarkRunStatus

        :param summary: Results of a run, once recorded: latencies in milliseconds, throughput per second.
        :type summary: GpuBenchmarkRunSummary, optional

        :param sweep_id: ID of the sweep the run is a step of.
        :type sweep_id: UUID, optional

        :param tags: Tags added to the metrics of the benchmark's runs: at most 20 ``key:value`` tags, of at
            most 200 characters each, with one tag per key. Keys start with a lowercase letter,
            followed by lowercase letters, digits, ``_`` , ``-`` , ``.`` or ``/``. Keys that runs already
            carry are rejected: ``run_id`` , ``benchmark`` , ``benchmark_id`` , ``model`` , ``concurrency`` ,
            ``streaming`` , ``phase`` , ``sweep_id`` , ``org_id`` , ``dynamo_graph_deployment`` , ``app`` ,
            ``service`` , ``env`` , ``kube_namespace`` , ``datacenter`` , ``inference_source`` and ``gpu_type``.
            Not part of the run definition. On update, they replace the stored tags as a whole, and
            ``[]`` removes them.
        :type tags: [str], optional

        :param targets: Latency targets. A request within all of them counts as a good request. Zero or omitted means no target.
        :type targets: GpuBenchmarkTargets, optional

        :param updated_at: Last update time.
        :type updated_at: datetime

        :param verdict: The run compared with its benchmark's baseline or previous run. Only returned with a single run that has results.
        :type verdict: GpuBenchmarkRunVerdict, optional

        :param workload: The traffic of a run: synthetic prompts, a scenario, or the organization's own dataset. Part of the run definition. On update, it replaces the stored workload as a whole.
        :type workload: GpuBenchmarkWorkload
        """
        if cancel_requested_at is not unset:
            kwargs["cancel_requested_at"] = cancel_requested_at
        if cost is not unset:
            kwargs["cost"] = cost
        if deployment is not unset:
            kwargs["deployment"] = deployment
        if deployment_config is not unset:
            kwargs["deployment_config"] = deployment_config
        if finished_at is not unset:
            kwargs["finished_at"] = finished_at
        if gpu is not unset:
            kwargs["gpu"] = gpu
        if imported_at is not unset:
            kwargs["imported_at"] = imported_at
        if reason is not unset:
            kwargs["reason"] = reason
        if source is not unset:
            kwargs["source"] = source
        if summary is not unset:
            kwargs["summary"] = summary
        if sweep_id is not unset:
            kwargs["sweep_id"] = sweep_id
        if tags is not unset:
            kwargs["tags"] = tags
        if targets is not unset:
            kwargs["targets"] = targets
        if verdict is not unset:
            kwargs["verdict"] = verdict
        super().__init__(kwargs)

        self_.benchmark_id = benchmark_id
        self_.created_at = created_at
        self_.created_by = created_by
        self_.definition_version = definition_version
        self_.endpoint = endpoint
        self_.location = location
        self_.max_duration_seconds = max_duration_seconds
        self_.status = status
        self_.updated_at = updated_at
        self_.workload = workload
