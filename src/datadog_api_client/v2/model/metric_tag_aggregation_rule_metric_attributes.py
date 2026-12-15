# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


class MetricTagAggregationRuleMetricAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "exclude_tags_mode": (bool,),
            "tags": ([str],),
            "updated_timestamp": (int,),
        }

    attribute_map = {
        "exclude_tags_mode": "exclude_tags_mode",
        "tags": "tags",
        "updated_timestamp": "updated_timestamp",
    }

    def __init__(self_, exclude_tags_mode: bool, tags: List[str], updated_timestamp: int, **kwargs):
        """
        Attributes of a metric in a tag aggregation rule.

        :param exclude_tags_mode: Whether ``tags`` is an exclude list instead of an include list.
        :type exclude_tags_mode: bool

        :param tags: Tags the Agent aggregates the metric down to, copied from the metric's tag configuration when the metric was added to the rule. Empty when that tag configuration had no tags. The Agent always keeps ``host``.
        :type tags: [str]

        :param updated_timestamp: When the metric was added to the rule in Unix seconds.
        :type updated_timestamp: int
        """
        super().__init__(kwargs)

        self_.exclude_tags_mode = exclude_tags_mode
        self_.tags = tags
        self_.updated_timestamp = updated_timestamp
