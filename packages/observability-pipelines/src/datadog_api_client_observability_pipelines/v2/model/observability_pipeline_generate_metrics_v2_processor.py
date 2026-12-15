# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_generated_metric import (
        ObservabilityPipelineGeneratedMetric,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_generate_metrics_v2_processor_type import (
        ObservabilityPipelineGenerateMetricsV2ProcessorType,
    )


class ObservabilityPipelineGenerateMetricsV2Processor(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_generated_metric import (
            ObservabilityPipelineGeneratedMetric,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_generate_metrics_v2_processor_type import (
            ObservabilityPipelineGenerateMetricsV2ProcessorType,
        )

        return {
            "display_name": (str,),
            "enabled": (bool,),
            "enabled_metric_aggregation": (bool,),
            "id": (str,),
            "include": (str,),
            "metrics": ([ObservabilityPipelineGeneratedMetric],),
            "type": (ObservabilityPipelineGenerateMetricsV2ProcessorType,),
        }

    attribute_map = {
        "display_name": "display_name",
        "enabled": "enabled",
        "enabled_metric_aggregation": "enabled_metric_aggregation",
        "id": "id",
        "include": "include",
        "metrics": "metrics",
        "type": "type",
    }

    def __init__(
        self_,
        enabled: bool,
        id: str,
        type: ObservabilityPipelineGenerateMetricsV2ProcessorType,
        display_name: Union[str, UnsetType] = unset,
        enabled_metric_aggregation: Union[bool, UnsetType] = unset,
        include: Union[str, UnsetType] = unset,
        metrics: Union[List[ObservabilityPipelineGeneratedMetric], UnsetType] = unset,
        **kwargs,
    ):
        """
        The ``generate_metrics`` processor creates custom metrics from logs or traces.
        Metrics can be counters, gauges, or distributions and optionally grouped by event fields.

        There must be a destination whose ``inputs`` reference this processor with the ``<processor-id>.metrics`` suffix to route the generated metrics. All destination types normally supported for ``metrics`` pipelines are also supported as metrics destinations in ``logs`` and ``traces`` pipelines.

        **Supported pipeline types:** logs, traces

        :param display_name: The display name for a component.
        :type display_name: str, optional

        :param enabled: Indicates whether the processor is enabled.
        :type enabled: bool

        :param enabled_metric_aggregation: [Recommended] Indicates whether generated metrics are automatically aggregated and enriched with the ``worker_uuid`` tag before being sent to the metric destination.
        :type enabled_metric_aggregation: bool, optional

        :param id: The unique identifier for this component. Used to reference this component in other parts of the pipeline.
        :type id: str

        :param include: A Datadog search query used to determine which events this processor targets.
        :type include: str, optional

        :param metrics: Configuration for generating individual metrics.
        :type metrics: [ObservabilityPipelineGeneratedMetric], optional

        :param type: The processor type. Always ``generate_metrics``.
        :type type: ObservabilityPipelineGenerateMetricsV2ProcessorType
        """
        if display_name is not unset:
            kwargs["display_name"] = display_name
        if enabled_metric_aggregation is not unset:
            kwargs["enabled_metric_aggregation"] = enabled_metric_aggregation
        if include is not unset:
            kwargs["include"] = include
        if metrics is not unset:
            kwargs["metrics"] = metrics
        super().__init__(kwargs)

        self_.enabled = enabled
        self_.id = id
        self_.type = type
