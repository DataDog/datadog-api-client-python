# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class IncidentOnCallPageType(ModelSimple):
    """
    On-call page resource type.

    :param value: If omitted defaults to "page". Must be one of ["page"].
    :type value: str
    """

    allowed_values = {
        "page",
    }
    PAGE: ClassVar["IncidentOnCallPageType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


IncidentOnCallPageType.PAGE = IncidentOnCallPageType("page")
