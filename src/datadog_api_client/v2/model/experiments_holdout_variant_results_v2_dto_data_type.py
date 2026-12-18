# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class ExperimentsHoldoutVariantResultsV2DTODataType(ModelSimple):
    """
    Holdout variant results resource type.

    :param value: If omitted defaults to "holdout-variant-results". Must be one of ["holdout-variant-results"].
    :type value: str
    """

    allowed_values = {
        "holdout-variant-results",
    }
    HOLDOUT_VARIANT_RESULTS: ClassVar["ExperimentsHoldoutVariantResultsV2DTODataType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


ExperimentsHoldoutVariantResultsV2DTODataType.HOLDOUT_VARIANT_RESULTS = ExperimentsHoldoutVariantResultsV2DTODataType(
    "holdout-variant-results"
)
