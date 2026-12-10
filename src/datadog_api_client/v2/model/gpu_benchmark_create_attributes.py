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
    from datadog_api_client.v2.model.gpu_benchmark_deployment import GpuBenchmarkDeployment
    from datadog_api_client.v2.model.gpu_benchmark_endpoint_input import GpuBenchmarkEndpointInput
    from datadog_api_client.v2.model.gpu_benchmark_gpu import GpuBenchmarkGpu
    from datadog_api_client.v2.model.gpu_benchmark_location import GpuBenchmarkLocation
    from datadog_api_client.v2.model.gpu_benchmark_schedule_input import GpuBenchmarkScheduleInput
    from datadog_api_client.v2.model.gpu_benchmark_targets import GpuBenchmarkTargets
    from datadog_api_client.v2.model.gpu_benchmark_workload import GpuBenchmarkWorkload


class GpuBenchmarkCreateAttributes(ModelNormal):
    validations = {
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
        from datadog_api_client.v2.model.gpu_benchmark_deployment import GpuBenchmarkDeployment
        from datadog_api_client.v2.model.gpu_benchmark_endpoint_input import GpuBenchmarkEndpointInput
        from datadog_api_client.v2.model.gpu_benchmark_gpu import GpuBenchmarkGpu
        from datadog_api_client.v2.model.gpu_benchmark_location import GpuBenchmarkLocation
        from datadog_api_client.v2.model.gpu_benchmark_schedule_input import GpuBenchmarkScheduleInput
        from datadog_api_client.v2.model.gpu_benchmark_targets import GpuBenchmarkTargets
        from datadog_api_client.v2.model.gpu_benchmark_workload import GpuBenchmarkWorkload

        return {
            "deployment": (GpuBenchmarkDeployment,),
            "endpoint": (GpuBenchmarkEndpointInput,),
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
        endpoint: GpuBenchmarkEndpointInput,
        name: str,
        deployment: Union[GpuBenchmarkDeployment, UnsetType] = unset,
        gpu: Union[GpuBenchmarkGpu, UnsetType] = unset,
        location: Union[GpuBenchmarkLocation, UnsetType] = unset,
        max_duration_seconds: Union[int, UnsetType] = unset,
        schedule: Union[GpuBenchmarkScheduleInput, UnsetType] = unset,
        tags: Union[List[str], UnsetType] = unset,
        targets: Union[GpuBenchmarkTargets, UnsetType] = unset,
        workload: Union[GpuBenchmarkWorkload, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes of a GPU benchmark to create.

        :param deployment: The model deployment behind the endpoint, as GPU Monitoring identifies it. Runs record it, so runs of different benchmarks can be compared by deployment. Not part of the run definition.
        :type deployment: GpuBenchmarkDeployment, optional

        :param endpoint: The OpenAI-compatible chat completions endpoint to benchmark.
        :type endpoint: GpuBenchmarkEndpointInput

        :param gpu: The GPUs behind the endpoint, as the benchmark declares them, for endpoints whose
            deployment configuration GPU Monitoring can't read, such as a hosted API. Sweep steps
            count GPUs from ``count`` when a run has no captured configuration, and runs are tagged
            ``gpu_type`` with ``type``. Not part of the run definition. On update, it replaces the
            declared GPUs as a whole, and ``{}`` clears them.
        :type gpu: GpuBenchmarkGpu, optional

        :param location: Where runs execute. Part of the run definition.
        :type location: GpuBenchmarkLocation, optional

        :param max_duration_seconds: A run that lasts longer is stopped: 60 to 86400 seconds (24 hours), or for a scenario, at least its duration plus 3600 seconds of setup. Defaults to 600, or to a scenario's minimum.
        :type max_duration_seconds: int, optional

        :param name: Name of the benchmark.
        :type name: str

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
        if deployment is not unset:
            kwargs["deployment"] = deployment
        if gpu is not unset:
            kwargs["gpu"] = gpu
        if location is not unset:
            kwargs["location"] = location
        if max_duration_seconds is not unset:
            kwargs["max_duration_seconds"] = max_duration_seconds
        if schedule is not unset:
            kwargs["schedule"] = schedule
        if tags is not unset:
            kwargs["tags"] = tags
        if targets is not unset:
            kwargs["targets"] = targets
        if workload is not unset:
            kwargs["workload"] = workload
        super().__init__(kwargs)

        self_.endpoint = endpoint
        self_.name = name
