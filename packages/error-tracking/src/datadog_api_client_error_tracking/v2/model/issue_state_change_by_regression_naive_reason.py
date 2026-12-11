# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class IssueStateChangeByRegressionNaiveReason(ModelSimple):
    """
    Why the issue state changed.

    :param value: If omitted defaults to "REGRESSION_NAIVE". Must be one of ["REGRESSION_NAIVE"].
    :type value: str
    """

    allowed_values = {
        "REGRESSION_NAIVE",
    }
    REGRESSION_NAIVE: ClassVar["IssueStateChangeByRegressionNaiveReason"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


IssueStateChangeByRegressionNaiveReason.REGRESSION_NAIVE = IssueStateChangeByRegressionNaiveReason("REGRESSION_NAIVE")
