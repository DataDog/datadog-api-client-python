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
    from datadog_api_client.v2.model.gpu_benchmark_deployment import GpuBenchmarkDeployment
    from datadog_api_client.v2.model.gpu_benchmark_endpoint import GpuBenchmarkEndpoint
    from datadog_api_client.v2.model.gpu_benchmark_gpu import GpuBenchmarkGpu
    from datadog_api_client.v2.model.gpu_benchmark_location import GpuBenchmarkLocation
    from datadog_api_client.v2.model.gpu_benchmark_schedule import GpuBenchmarkSchedule
    from datadog_api_client.v2.model.gpu_benchmark_targets import GpuBenchmarkTargets
    from datadog_api_client.v2.model.gpu_benchmark_workload import GpuBenchmarkWorkload


class GpuBenchmarkAttributes(ModelNormal):
    validations = {
        "tags": {
            "max_items": 20,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.gpu_benchmark_deployment import GpuBenchmarkDeployment
        from datadog_api_client.v2.model.gpu_benchmark_endpoint import GpuBenchmarkEndpoint
        from datadog_api_client.v2.model.gpu_benchmark_gpu import GpuBenchmarkGpu
        from datadog_api_client.v2.model.gpu_benchmark_location import GpuBenchmarkLocation
        from datadog_api_client.v2.model.gpu_benchmark_schedule import GpuBenchmarkSchedule
        from datadog_api_client.v2.model.gpu_benchmark_targets import GpuBenchmarkTargets
        from datadog_api_client.v2.model.gpu_benchmark_workload import GpuBenchmarkWorkload

        return {
            "baseline_run_id": (UUID,),
            "created_at": (datetime,),
            "created_by": (str,),
            "definition_version": (int,),
            "deployment": (GpuBenchmarkDeployment,),
            "endpoint": (GpuBenchmarkEndpoint,),
            "gpu": (GpuBenchmarkGpu,),
            "location": (GpuBenchmarkLocation,),
            "max_duration_seconds": (int,),
            "name": (str,),
            "schedule": (GpuBenchmarkSchedule,),
            "tags": ([str],),
            "targets": (GpuBenchmarkTargets,),
            "updated_at": (datetime,),
            "workload": (GpuBenchmarkWorkload,),
        }

    attribute_map = {
        "baseline_run_id": "baseline_run_id",
        "created_at": "created_at",
        "created_by": "created_by",
        "definition_version": "definition_version",
        "deployment": "deployment",
        "endpoint": "endpoint",
        "gpu": "gpu",
        "location": "location",
        "max_duration_seconds": "max_duration_seconds",
        "name": "name",
        "schedule": "schedule",
        "tags": "tags",
        "targets": "targets",
        "updated_at": "updated_at",
        "workload": "workload",
    }

    def __init__(
        self_,
        created_at: datetime,
        created_by: str,
        definition_version: int,
        endpoint: GpuBenchmarkEndpoint,
        location: GpuBenchmarkLocation,
        max_duration_seconds: int,
        name: str,
        updated_at: datetime,
        workload: GpuBenchmarkWorkload,
        baseline_run_id: Union[UUID, UnsetType] = unset,
        deployment: Union[GpuBenchmarkDeployment, UnsetType] = unset,
        gpu: Union[GpuBenchmarkGpu, UnsetType] = unset,
        schedule: Union[GpuBenchmarkSchedule, UnsetType] = unset,
        tags: Union[List[str], UnsetType] = unset,
        targets: Union[GpuBenchmarkTargets, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes of a GPU benchmark.

        :param baseline_run_id: The run this benchmark's runs are compared with by default: a completed run of the organization, possibly of another benchmark. Not part of the run definition.
        :type baseline_run_id: UUID, optional

        :param created_at: Creation time.
        :type created_at: datetime

        :param created_by: UUID of the user who created the benchmark.
        :type created_by: str

        :param definition_version: Version of the run definition: the endpoint, the location and the workload. It increments when one of them changes.
        :type definition_version: int

        :param deployment: The model deployment behind the endpoint, as GPU Monitoring identifies it. Runs record it, so runs of different benchmarks can be compared by deployment. Not part of the run definition.
        :type deployment: GpuBenchmarkDeployment, optional

        :param endpoint: The OpenAI-compatible chat completions endpoint under test.
        :type endpoint: GpuBenchmarkEndpoint

        :param gpu: The GPUs behind the endpoint, as the benchmark declares them, for endpoints whose
            deployment configuration GPU Monitoring can't read, such as a hosted API. Sweep steps
            count GPUs from ``count`` when a run has no captured configuration, and runs are tagged
            ``gpu_type`` with ``type``. Not part of the run definition. On update, it replaces the
            declared GPUs as a whole, and ``{}`` clears them.
        :type gpu: GpuBenchmarkGpu, optional

        :param location: Where runs execute. Part of the run definition.
        :type location: GpuBenchmarkLocation

        :param max_duration_seconds: A run that lasts longer is stopped. Not part of the run definition.
        :type max_duration_seconds: int

        :param name: Name of the benchmark.
        :type name: str

        :param schedule: Starts a run of the benchmark on a cron, evaluated in UTC, at most once an hour. Runs
            start within a few minutes of each firing, as the user who last set the schedule, and a
            firing is skipped while the benchmark already has an active run or sweep. Not part of
            the run definition.
        :type schedule: GpuBenchmarkSchedule, optional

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

        :param workload: The traffic of a run: synthetic prompts, a scenario, or the organization's own dataset. Part of the run definition. On update, it replaces the stored workload as a whole.
        :type workload: GpuBenchmarkWorkload
        """
        if baseline_run_id is not unset:
            kwargs["baseline_run_id"] = baseline_run_id
        if deployment is not unset:
            kwargs["deployment"] = deployment
        if gpu is not unset:
            kwargs["gpu"] = gpu
        if schedule is not unset:
            kwargs["schedule"] = schedule
        if tags is not unset:
            kwargs["tags"] = tags
        if targets is not unset:
            kwargs["targets"] = targets
        super().__init__(kwargs)

        self_.created_at = created_at
        self_.created_by = created_by
        self_.definition_version = definition_version
        self_.endpoint = endpoint
        self_.location = location
        self_.max_duration_seconds = max_duration_seconds
        self_.name = name
        self_.updated_at = updated_at
        self_.workload = workload
