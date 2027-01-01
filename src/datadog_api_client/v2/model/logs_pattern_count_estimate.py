# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.logs_pattern_count_estimate_kind import LogsPatternCountEstimateKind


class LogsPatternCountEstimate(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.logs_pattern_count_estimate_kind import LogsPatternCountEstimateKind

        return {
            "kind": (LogsPatternCountEstimateKind,),
            "value": (int,),
        }

    attribute_map = {
        "kind": "kind",
        "value": "value",
    }

    def __init__(self_, kind: LogsPatternCountEstimateKind, value: int, **kwargs):
        """
        Number of logs extrapolated from the sample to all matching logs.

        :param kind: How to read an estimated count: ``exact`` when the count is exact, ``approximate`` when it
            is about ``value`` , and ``less_than`` when it is below ``value``.
        :type kind: LogsPatternCountEstimateKind

        :param value: Estimated count. Use ``kind`` to determine how to interpret it.
        :type value: int
        """
        super().__init__(kwargs)

        self_.kind = kind
        self_.value = value
