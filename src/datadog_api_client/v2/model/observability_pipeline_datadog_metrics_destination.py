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
    from datadog_api_client.v2.model.observability_pipeline_buffer_options import ObservabilityPipelineBufferOptions
    from datadog_api_client.v2.model.observability_pipeline_datadog_metrics_destination_route import (
        ObservabilityPipelineDatadogMetricsDestinationRoute,
    )
    from datadog_api_client.v2.model.observability_pipeline_datadog_metrics_destination_type import (
        ObservabilityPipelineDatadogMetricsDestinationType,
    )
    from datadog_api_client.v2.model.observability_pipeline_disk_buffer_options import (
        ObservabilityPipelineDiskBufferOptions,
    )
    from datadog_api_client.v2.model.observability_pipeline_memory_buffer_options import (
        ObservabilityPipelineMemoryBufferOptions,
    )
    from datadog_api_client.v2.model.observability_pipeline_memory_buffer_size_options import (
        ObservabilityPipelineMemoryBufferSizeOptions,
    )


class ObservabilityPipelineDatadogMetricsDestination(ModelNormal):
    validations = {
        "routes": {
            "max_items": 100,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.observability_pipeline_buffer_options import ObservabilityPipelineBufferOptions
        from datadog_api_client.v2.model.observability_pipeline_datadog_metrics_destination_route import (
            ObservabilityPipelineDatadogMetricsDestinationRoute,
        )
        from datadog_api_client.v2.model.observability_pipeline_datadog_metrics_destination_type import (
            ObservabilityPipelineDatadogMetricsDestinationType,
        )

        return {
            "buffer": (ObservabilityPipelineBufferOptions,),
            "id": (str,),
            "inputs": ([str],),
            "routes": ([ObservabilityPipelineDatadogMetricsDestinationRoute],),
            "type": (ObservabilityPipelineDatadogMetricsDestinationType,),
        }

    attribute_map = {
        "buffer": "buffer",
        "id": "id",
        "inputs": "inputs",
        "routes": "routes",
        "type": "type",
    }

    def __init__(
        self_,
        id: str,
        inputs: List[str],
        type: ObservabilityPipelineDatadogMetricsDestinationType,
        buffer: Union[
            ObservabilityPipelineBufferOptions,
            ObservabilityPipelineDiskBufferOptions,
            ObservabilityPipelineMemoryBufferOptions,
            ObservabilityPipelineMemoryBufferSizeOptions,
            UnsetType,
        ] = unset,
        routes: Union[List[ObservabilityPipelineDatadogMetricsDestinationRoute], UnsetType] = unset,
        **kwargs,
    ):
        """
        The ``datadog_metrics`` destination forwards metrics to Datadog.

        **Supported pipeline types:** metrics

        :param buffer: Configuration for buffer settings on destination components.
        :type buffer: ObservabilityPipelineBufferOptions, optional

        :param id: The unique identifier for this component.
        :type id: str

        :param inputs: A list of component IDs whose output is used as the input for this component.
        :type inputs: [str]

        :param routes: A list of routing rules that forward matching metrics to Datadog organizations
            using dedicated API keys. Each metric is sent to every route whose ``include`` query
            it matches. When one or more routes are configured, metrics that match no route are
            dropped and are not sent to the Worker's own organization.
            Requires Observability Pipelines Worker 2.27.0 or later.
        :type routes: [ObservabilityPipelineDatadogMetricsDestinationRoute], optional

        :param type: The destination type. The value should always be ``datadog_metrics``.
        :type type: ObservabilityPipelineDatadogMetricsDestinationType
        """
        if buffer is not unset:
            kwargs["buffer"] = buffer
        if routes is not unset:
            kwargs["routes"] = routes
        super().__init__(kwargs)

        self_.id = id
        self_.inputs = inputs
        self_.type = type
