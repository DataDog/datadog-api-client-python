# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.signal_grouping_strategy_key_part import SignalGroupingStrategyKeyPart


class SignalGroupingStrategyDefinition(ModelNormal):
    validations = {
        "key_parts": {
            "min_items": 1,
        },
        "lookback": {
            "inclusive_minimum": 1,
        },
        "matching_expression": {
            "min_length": 1,
        },
        "query_template": {
            "min_length": 1,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.signal_grouping_strategy_key_part import SignalGroupingStrategyKeyPart

        return {
            "key_parts": ([SignalGroupingStrategyKeyPart],),
            "lookback": (int,),
            "matching_expression": (str,),
            "query_template": (str,),
        }

    attribute_map = {
        "key_parts": "key_parts",
        "lookback": "lookback",
        "matching_expression": "matching_expression",
        "query_template": "query_template",
    }

    def __init__(
        self_,
        key_parts: List[SignalGroupingStrategyKeyPart],
        lookback: int,
        matching_expression: str,
        query_template: str,
        **kwargs,
    ):
        """
        The resolved strategy definition.

        :param key_parts: Values extracted from a matching security signal for the query template.
        :type key_parts: [SignalGroupingStrategyKeyPart]

        :param lookback: The period, in seconds, used to search for related security signals.
        :type lookback: int

        :param matching_expression: The Event Platform expression used to match a triggering security signal.
        :type matching_expression: str

        :param query_template: The Event Platform query template used to find related security signals.
        :type query_template: str
        """
        super().__init__(kwargs)

        self_.key_parts = key_parts
        self_.lookback = lookback
        self_.matching_expression = matching_expression
        self_.query_template = query_template
