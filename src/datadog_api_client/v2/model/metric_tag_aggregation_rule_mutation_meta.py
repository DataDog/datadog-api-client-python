# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


class MetricTagAggregationRuleMutationMeta(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "metrics_without_config_count": (int,),
            "metrics_without_config_message": (str,),
            "unsupported_metric_type_count": (int,),
            "unsupported_metric_type_message": (str,),
        }

    attribute_map = {
        "metrics_without_config_count": "metrics_without_config_count",
        "metrics_without_config_message": "metrics_without_config_message",
        "unsupported_metric_type_count": "unsupported_metric_type_count",
        "unsupported_metric_type_message": "unsupported_metric_type_message",
    }

    def __init__(
        self_,
        metrics_without_config_count: Union[int, UnsetType] = unset,
        metrics_without_config_message: Union[str, UnsetType] = unset,
        unsupported_metric_type_count: Union[int, UnsetType] = unset,
        unsupported_metric_type_message: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Metrics skipped by a create or update of a tag aggregation rule. Counts and messages are omitted when no metric was skipped for that reason.

        :param metrics_without_config_count: Number of requested metrics skipped because they have no tag configuration.
        :type metrics_without_config_count: int, optional

        :param metrics_without_config_message: Message about the metrics skipped for having no tag configuration.
        :type metrics_without_config_message: str, optional

        :param unsupported_metric_type_count: Number of requested metrics skipped because they are not distributions or rates submitted through the Datadog Agent.
        :type unsupported_metric_type_count: int, optional

        :param unsupported_metric_type_message: Message about the metrics skipped for their type or origin.
        :type unsupported_metric_type_message: str, optional
        """
        if metrics_without_config_count is not unset:
            kwargs["metrics_without_config_count"] = metrics_without_config_count
        if metrics_without_config_message is not unset:
            kwargs["metrics_without_config_message"] = metrics_without_config_message
        if unsupported_metric_type_count is not unset:
            kwargs["unsupported_metric_type_count"] = unsupported_metric_type_count
        if unsupported_metric_type_message is not unset:
            kwargs["unsupported_metric_type_message"] = unsupported_metric_type_message
        super().__init__(kwargs)
