# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class CaseTypeResourceType(ModelSimple):
    """
    JSON:API resource type for work item types.

    :param value: If omitted defaults to "case_type". Must be one of ["case_type"].
    :type value: str
    """

    allowed_values = {
        "case_type",
    }
    CASE_TYPE: ClassVar["CaseTypeResourceType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


CaseTypeResourceType.CASE_TYPE = CaseTypeResourceType("case_type")
