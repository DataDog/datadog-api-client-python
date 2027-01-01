# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class LogsPatternCountEstimateKind(ModelSimple):
    """
    How to read an estimated count: `exact` when the count is exact, `approximate` when it
        is about `value`, and `less_than` when it is below `value`.

    :param value: Must be one of ["exact", "approximate", "less_than"].
    :type value: str
    """

    allowed_values = {
        "exact",
        "approximate",
        "less_than",
    }
    EXACT: ClassVar["LogsPatternCountEstimateKind"]
    APPROXIMATE: ClassVar["LogsPatternCountEstimateKind"]
    LESS_THAN: ClassVar["LogsPatternCountEstimateKind"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


LogsPatternCountEstimateKind.EXACT = LogsPatternCountEstimateKind("exact")
LogsPatternCountEstimateKind.APPROXIMATE = LogsPatternCountEstimateKind("approximate")
LogsPatternCountEstimateKind.LESS_THAN = LogsPatternCountEstimateKind("less_than")
