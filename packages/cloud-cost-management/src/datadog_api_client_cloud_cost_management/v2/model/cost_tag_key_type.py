# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class CostTagKeyType(ModelSimple):
    """
    Type of the Cloud Cost Management tag key resource.

    :param value: If omitted defaults to "cost_tag_key". Must be one of ["cost_tag_key"].
    :type value: str
    """

    allowed_values = {
        "cost_tag_key",
    }
    COST_TAG_KEY: ClassVar["CostTagKeyType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


CostTagKeyType.COST_TAG_KEY = CostTagKeyType("cost_tag_key")
