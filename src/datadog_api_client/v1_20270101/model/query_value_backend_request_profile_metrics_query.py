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
    from datadog_api_client.v1_20270101.model.widget_aggregator import WidgetAggregator
    from datadog_api_client.v1_20270101.model.comparison_request import ComparisonRequest
    from datadog_api_client.v1_20270101.model.threshold_formatting_rule import ThresholdFormattingRule
    from datadog_api_client.v1_20270101.model.log_query_definition import LogQueryDefinition


class QueryValueBackendRequestProfileMetricsQuery(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.widget_aggregator import WidgetAggregator
        from datadog_api_client.v1_20270101.model.comparison_request import ComparisonRequest
        from datadog_api_client.v1_20270101.model.threshold_formatting_rule import ThresholdFormattingRule
        from datadog_api_client.v1_20270101.model.log_query_definition import LogQueryDefinition

        return {
            "aggregator": (WidgetAggregator,),
            "comparison": (ComparisonRequest,),
            "conditional_formats": ([ThresholdFormattingRule],),
            "profile_metrics_query": (LogQueryDefinition,),
        }

    attribute_map = {
        "aggregator": "aggregator",
        "comparison": "comparison",
        "conditional_formats": "conditional_formats",
        "profile_metrics_query": "profile_metrics_query",
    }

    def __init__(
        self_,
        profile_metrics_query: LogQueryDefinition,
        aggregator: Union[WidgetAggregator, UnsetType] = unset,
        comparison: Union[ComparisonRequest, UnsetType] = unset,
        conditional_formats: Union[List[ThresholdFormattingRule], UnsetType] = unset,
        **kwargs,
    ):
        """
        Query Value Backend Request Profile Metrics Query.

        :param aggregator: Widget Aggregator.
        :type aggregator: WidgetAggregator, optional

        :param comparison: Comparison Request.
        :type comparison: ComparisonRequest, optional

        :param conditional_formats: Conditional formatting rules.
        :type conditional_formats: [ThresholdFormattingRule], optional

        :param profile_metrics_query: Log Query Definition.
        :type profile_metrics_query: LogQueryDefinition
        """
        if aggregator is not unset:
            kwargs["aggregator"] = aggregator
        if comparison is not unset:
            kwargs["comparison"] = comparison
        if conditional_formats is not unset:
            kwargs["conditional_formats"] = conditional_formats
        super().__init__(kwargs)

        self_.profile_metrics_query = profile_metrics_query
