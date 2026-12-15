# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class IssueStateChangeByRegressionVersionAwareReason(ModelSimple):
    """
    Why the issue state changed.

    :param value: If omitted defaults to "REGRESSION_VERSION_AWARE". Must be one of ["REGRESSION_VERSION_AWARE"].
    :type value: str
    """

    allowed_values = {
        "REGRESSION_VERSION_AWARE",
    }
    REGRESSION_VERSION_AWARE: ClassVar["IssueStateChangeByRegressionVersionAwareReason"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


IssueStateChangeByRegressionVersionAwareReason.REGRESSION_VERSION_AWARE = (
    IssueStateChangeByRegressionVersionAwareReason("REGRESSION_VERSION_AWARE")
)
