# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


class MetricTagAggregationRuleUpdateAttributes(ModelNormal):
    validations = {
        "rule_name": {
            "max_length": 200,
        },
    }

    @cached_property
    def openapi_types(_):
        return {
            "metrics_to_add": ([str],),
            "metrics_to_remove": ([str],),
            "rule_name": (str,),
        }

    attribute_map = {
        "metrics_to_add": "metrics_to_add",
        "metrics_to_remove": "metrics_to_remove",
        "rule_name": "rule_name",
    }

    def __init__(
        self_,
        metrics_to_add: Union[List[str], UnsetType] = unset,
        metrics_to_remove: Union[List[str], UnsetType] = unset,
        rule_name: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Tag aggregation rule update attributes.

        :param metrics_to_add: Names of the metrics to add. Metrics already in the rule are ignored; the others are skipped as on create.
        :type metrics_to_add: [str], optional

        :param metrics_to_remove: Names of the metrics to remove.
        :type metrics_to_remove: [str], optional

        :param rule_name: New name of the tag aggregation rule. The name is kept when omitted or empty.
        :type rule_name: str, optional
        """
        if metrics_to_add is not unset:
            kwargs["metrics_to_add"] = metrics_to_add
        if metrics_to_remove is not unset:
            kwargs["metrics_to_remove"] = metrics_to_remove
        if rule_name is not unset:
            kwargs["rule_name"] = rule_name
        super().__init__(kwargs)
