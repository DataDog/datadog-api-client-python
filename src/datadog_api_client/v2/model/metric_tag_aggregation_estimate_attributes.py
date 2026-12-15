# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    none_type,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.metric_tag_aggregation_estimate_status import MetricTagAggregationEstimateStatus


class MetricTagAggregationEstimateAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.metric_tag_aggregation_estimate_status import (
            MetricTagAggregationEstimateStatus,
        )

        return {
            "current_ingested_cardinality": (int, none_type),
            "estimated_at": (datetime,),
            "estimated_ingested_cardinality": (int, none_type),
            "estimated_reduction_ratio": (float, none_type),
            "exclude_tags_mode": (bool,),
            "metric_type": (str,),
            "status": (MetricTagAggregationEstimateStatus,),
            "tags": ([str],),
        }

    attribute_map = {
        "current_ingested_cardinality": "current_ingested_cardinality",
        "estimated_at": "estimated_at",
        "estimated_ingested_cardinality": "estimated_ingested_cardinality",
        "estimated_reduction_ratio": "estimated_reduction_ratio",
        "exclude_tags_mode": "exclude_tags_mode",
        "metric_type": "metric_type",
        "status": "status",
        "tags": "tags",
    }

    def __init__(
        self_,
        current_ingested_cardinality: Union[int, none_type],
        estimated_ingested_cardinality: Union[int, none_type],
        estimated_reduction_ratio: Union[float, none_type],
        exclude_tags_mode: bool,
        status: MetricTagAggregationEstimateStatus,
        tags: List[str],
        estimated_at: Union[datetime, UnsetType] = unset,
        metric_type: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes of a tag aggregation estimate. Cardinalities are Ingested timeseries, without the distribution multiplier.

        :param current_ingested_cardinality: Ingested cardinality over the last hour. Null unless ``status`` is ``ok``.
        :type current_ingested_cardinality: int, none_type

        :param estimated_at: End of the window the estimate is based on. Only set when ``status`` is ``ok``.
        :type estimated_at: datetime, optional

        :param estimated_ingested_cardinality: Estimated Ingested cardinality once the Agent aggregates the metric. Null unless ``status`` is ``ok``.
        :type estimated_ingested_cardinality: int, none_type

        :param estimated_reduction_ratio: Estimated reduction: 1 minus estimated over current Ingested cardinality, between 0 and 1. Null unless ``status`` is ``ok``.
        :type estimated_reduction_ratio: float, none_type

        :param exclude_tags_mode: Whether ``tags`` is an exclude list instead of an include list.
        :type exclude_tags_mode: bool

        :param metric_type: Metric type.
        :type metric_type: str, optional

        :param status: Why an estimate was or wasn't computed. Only ``ok`` carries cardinalities.

            * ``unsupported_metric_type`` : Agent-side tag aggregation only applies to distributions and rates.
            * ``no_tag_configuration`` : the metric has no tag configuration, or an empty exclude list, so there is nothing to aggregate away.
            * ``recently_configured`` : the tag configuration changed inside the estimation window.
            * ``no_ingested_volume`` : the metric reported no Ingested cardinality over the last hour.
            * ``no_cardinality_data`` : the estimator had no data for the metric over the estimation window.
            * ``metric_not_found`` : the metric doesn't exist.
            * ``error`` : the estimate failed or didn't finish in time; retrying may succeed.
        :type status: MetricTagAggregationEstimateStatus

        :param tags: Tags of the metric's tag configuration that the Agent aggregates down to. The Agent always keeps ``host``.
        :type tags: [str]
        """
        if estimated_at is not unset:
            kwargs["estimated_at"] = estimated_at
        if metric_type is not unset:
            kwargs["metric_type"] = metric_type
        super().__init__(kwargs)

        self_.current_ingested_cardinality = current_ingested_cardinality
        self_.estimated_ingested_cardinality = estimated_ingested_cardinality
        self_.estimated_reduction_ratio = estimated_reduction_ratio
        self_.exclude_tags_mode = exclude_tags_mode
        self_.status = status
        self_.tags = tags
