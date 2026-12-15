# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class ExperimentsPropertyNullFilterInputOperation(ModelSimple):
    """
    Comparison applied by this filter.

    :param value: Must be one of ["IS_NULL", "IS_NOT_NULL"].
    :type value: str
    """

    allowed_values = {
        "IS_NULL",
        "IS_NOT_NULL",
    }
    IS_NULL: ClassVar["ExperimentsPropertyNullFilterInputOperation"]
    IS_NOT_NULL: ClassVar["ExperimentsPropertyNullFilterInputOperation"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


ExperimentsPropertyNullFilterInputOperation.IS_NULL = ExperimentsPropertyNullFilterInputOperation("IS_NULL")
ExperimentsPropertyNullFilterInputOperation.IS_NOT_NULL = ExperimentsPropertyNullFilterInputOperation("IS_NOT_NULL")
