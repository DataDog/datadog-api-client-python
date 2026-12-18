# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class ExperimentsHoldoutResultsRefreshV2DTODataType(ModelSimple):
    """
    Holdout results refresh resource type.

    :param value: If omitted defaults to "holdout-results-refresh". Must be one of ["holdout-results-refresh"].
    :type value: str
    """

    allowed_values = {
        "holdout-results-refresh",
    }
    HOLDOUT_RESULTS_REFRESH: ClassVar["ExperimentsHoldoutResultsRefreshV2DTODataType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


ExperimentsHoldoutResultsRefreshV2DTODataType.HOLDOUT_RESULTS_REFRESH = ExperimentsHoldoutResultsRefreshV2DTODataType(
    "holdout-results-refresh"
)
