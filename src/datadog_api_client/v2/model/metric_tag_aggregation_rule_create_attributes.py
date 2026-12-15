# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


class MetricTagAggregationRuleCreateAttributes(ModelNormal):
    validations = {
        "rule_name": {
            "max_length": 200,
        },
    }

    @cached_property
    def openapi_types(_):
        return {
            "metric_names": ([str],),
            "rule_name": (str,),
        }

    attribute_map = {
        "metric_names": "metric_names",
        "rule_name": "rule_name",
    }

    def __init__(self_, metric_names: List[str], rule_name: str, **kwargs):
        """
        Tag aggregation rule create attributes.

        :param metric_names: Names of the metrics to aggregate. Only distributions and rates submitted through the Datadog Agent, with a tag configuration, are added; the others are skipped and counted in the response.
        :type metric_names: [str]

        :param rule_name: Name of the tag aggregation rule.
        :type rule_name: str
        """
        super().__init__(kwargs)

        self_.metric_names = metric_names
        self_.rule_name = rule_name
