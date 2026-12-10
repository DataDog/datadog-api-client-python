# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.gpu_benchmark_deployment_update import GpuBenchmarkDeploymentUpdate
    from datadog_api_client.v2.model.gpu_benchmark_endpoint_update import GpuBenchmarkEndpointUpdate
    from datadog_api_client.v2.model.gpu_benchmark_gpu import GpuBenchmarkGpu
    from datadog_api_client.v2.model.gpu_benchmark_location import GpuBenchmarkLocation
    from datadog_api_client.v2.model.gpu_benchmark_schedule_input import GpuBenchmarkScheduleInput
    from datadog_api_client.v2.model.gpu_benchmark_targets import GpuBenchmarkTargets
    from datadog_api_client.v2.model.gpu_benchmark_workload import GpuBenchmarkWorkload


class GpuBenchmarkUpdateAttributes(ModelNormal):
    validations = {
        "baseline_run_id": {},
        "max_duration_seconds": {
            "inclusive_maximum": 86400,
            "inclusive_minimum": 60,
        },
        "name": {
            "max_length": 200,
            "min_length": 1,
        },
        "tags": {
            "max_items": 20,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.gpu_benchmark_deployment_update import GpuBenchmarkDeploymentUpdate
        from datadog_api_client.v2.model.gpu_benchmark_endpoint_update import GpuBenchmarkEndpointUpdate
        from datadog_api_client.v2.model.gpu_benchmark_gpu import GpuBenchmarkGpu
        from datadog_api_client.v2.model.gpu_benchmark_location import GpuBenchmarkLocation
        from datadog_api_client.v2.model.gpu_benchmark_schedule_input import GpuBenchmarkScheduleInput
        from datadog_api_client.v2.model.gpu_benchmark_targets import GpuBenchmarkTargets
        from datadog_api_client.v2.model.gpu_benchmark_workload import GpuBenchmarkWorkload

        return {
            "baseline_run_id": (str,),
            "deployment": (GpuBenchmarkDeploymentUpdate,),
            "endpoint": (GpuBenchmarkEndpointUpdate,),
            "gpu": (GpuBenchmarkGpu,),
            "location": (GpuBenchmarkLocation,),
            "max_duration_seconds": (int,),
            "name": (str,),
            "schedule": (GpuBenchmarkScheduleInput,),
            "tags": ([str],),
            "targets": (GpuBenchmarkTargets,),
            "workload": (GpuBenchmarkWorkload,),
        }

    attribute_map = {
        "baseline_run_id": "baseline_run_id",
        "deployment": "deployment",
        "endpoint": "endpoint",
        "gpu": "gpu",
        "location": "location",
        "max_duration_seconds": "max_duration_seconds",
        "name": "name",
        "schedule": "schedule",
        "tags": "tags",
        "targets": "targets",
        "workload": "workload",
    }

    def __init__(
        self_,
        baseline_run_id: Union[str, UnsetType] = unset,
        deployment: Union[GpuBenchmarkDeploymentUpdate, UnsetType] = unset,
        endpoint: Union[GpuBenchmarkEndpointUpdate, UnsetType] = unset,
        gpu: Union[GpuBenchmarkGpu, UnsetType] = unset,
        location: Union[GpuBenchmarkLocation, UnsetType] = unset,
        max_duration_seconds: Union[int, UnsetType] = unset,
        name: Union[str, UnsetType] = unset,
        schedule: Union[GpuBenchmarkScheduleInput, UnsetType] = unset,
        tags: Union[List[str], UnsetType] = unset,
        targets: Union[GpuBenchmarkTargets, UnsetType] = unset,
        workload: Union[GpuBenchmarkWorkload, UnsetType] = unset,
        **kwargs,
    ):
        """
        Changes to a GPU benchmark. Omitted fields are left unchanged; ``targets: {}`` clears the targets, ``deployment: {}`` removes the link to a deployment, ``tags: []`` removes the tags and ``gpu: {}`` clears the declared GPUs.

        :param baseline_run_id: Pin a completed run of the organization, possibly of another benchmark, as the baseline. An empty string unpins it.
        :type baseline_run_id: str, optional

        :param deployment: The model deployment to link the benchmark to, replaced whole. ``{}`` removes the link. Otherwise ``source`` , ``tag_key`` and ``name`` are required, as on creation.
        :type deployment: GpuBenchmarkDeploymentUpdate, optional

        :param endpoint: Changes to the endpoint. Omitted fields are left unchanged; ``extra_body: {}`` removes the extra body and ``server_metrics_urls: []`` removes the server metrics URLs.
        :type endpoint: GpuBenchmarkEndpointUpdate, optional

        :param gpu: The GPUs behind the endpoint, as the benchmark declares them, for endpoints whose
            deployment configuration GPU Monitoring can't read, such as a hosted API. Sweep steps
            count GPUs from ``count`` when a run has no captured configuration, and runs are tagged
            ``gpu_type`` with ``type``. Not part of the run definition. On update, it replaces the
            declared GPUs as a whole, and ``{}`` clears them.
        :type gpu: GpuBenchmarkGpu, optional

        :param location: Where runs execute. Part of the run definition.
        :type location: GpuBenchmarkLocation, optional

        :param max_duration_seconds: A run that lasts longer is stopped.
        :type max_duration_seconds: int, optional

        :param name: Name of the benchmark.
        :type name: str, optional

        :param schedule: Sets the benchmark's schedule, as the caller. On update, it replaces the schedule as a
            whole, and ``{}`` removes it.
        :type schedule: GpuBenchmarkScheduleInput, optional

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

        :param workload: The traffic of a run: synthetic prompts, a scenario, or the organization's own dataset. Part of the run definition. On update, it replaces the stored workload as a whole.
        :type workload: GpuBenchmarkWorkload, optional
        """
        if baseline_run_id is not unset:
            kwargs["baseline_run_id"] = baseline_run_id
        if deployment is not unset:
            kwargs["deployment"] = deployment
        if endpoint is not unset:
            kwargs["endpoint"] = endpoint
        if gpu is not unset:
            kwargs["gpu"] = gpu
        if location is not unset:
            kwargs["location"] = location
        if max_duration_seconds is not unset:
            kwargs["max_duration_seconds"] = max_duration_seconds
        if name is not unset:
            kwargs["name"] = name
        if schedule is not unset:
            kwargs["schedule"] = schedule
        if tags is not unset:
            kwargs["tags"] = tags
        if targets is not unset:
            kwargs["targets"] = targets
        if workload is not unset:
            kwargs["workload"] = workload
        super().__init__(kwargs)
