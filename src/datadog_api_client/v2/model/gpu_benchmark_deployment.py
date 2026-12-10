# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.gpu_benchmark_deployment_source import GpuBenchmarkDeploymentSource
    from datadog_api_client.v2.model.gpu_benchmark_deployment_tag_key import GpuBenchmarkDeploymentTagKey


class GpuBenchmarkDeployment(ModelNormal):
    validations = {
        "datacenter": {
            "max_length": 200,
        },
        "env": {
            "max_length": 200,
        },
        "name": {
            "max_length": 200,
        },
        "namespace": {
            "max_length": 200,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.gpu_benchmark_deployment_source import GpuBenchmarkDeploymentSource
        from datadog_api_client.v2.model.gpu_benchmark_deployment_tag_key import GpuBenchmarkDeploymentTagKey

        return {
            "datacenter": (str,),
            "env": (str,),
            "name": (str,),
            "namespace": (str,),
            "source": (GpuBenchmarkDeploymentSource,),
            "tag_key": (GpuBenchmarkDeploymentTagKey,),
        }

    attribute_map = {
        "datacenter": "datacenter",
        "env": "env",
        "name": "name",
        "namespace": "namespace",
        "source": "source",
        "tag_key": "tag_key",
    }

    def __init__(
        self_,
        name: str,
        source: GpuBenchmarkDeploymentSource,
        tag_key: GpuBenchmarkDeploymentTagKey,
        datacenter: Union[str, UnsetType] = unset,
        env: Union[str, UnsetType] = unset,
        namespace: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        The model deployment behind the endpoint, as GPU Monitoring identifies it. Runs record it, so runs of different benchmarks can be compared by deployment. Not part of the run definition.

        :param datacenter: Datacenter of the deployment.
        :type datacenter: str, optional

        :param env: Environment of the deployment.
        :type env: str, optional

        :param name: Value of the tag that names the deployment.
        :type name: str

        :param namespace: Kubernetes namespace of the deployment.
        :type namespace: str, optional

        :param source: The metrics a model deployment is read from.
        :type source: GpuBenchmarkDeploymentSource

        :param tag_key: The tag that names a model deployment.
        :type tag_key: GpuBenchmarkDeploymentTagKey
        """
        if datacenter is not unset:
            kwargs["datacenter"] = datacenter
        if env is not unset:
            kwargs["env"] = env
        if namespace is not unset:
            kwargs["namespace"] = namespace
        super().__init__(kwargs)

        self_.name = name
        self_.source = source
        self_.tag_key = tag_key
