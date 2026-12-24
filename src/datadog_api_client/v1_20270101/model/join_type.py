# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class JoinType(ModelSimple):
    """
    The join type (in SQL terms) to use. Inner will return a row only if both sides of the join have values, i.e. only when a match is found between base_attribute and augment_attribute. Left will return a row for every row of the base query, even when a corresponding row cannot be found in the augment query (if that happens, the fields from the augment query will all be null).

    :param value: Must be one of ["left", "inner"].
    :type value: str
    """

    allowed_values = {
        "left",
        "inner",
    }
    LEFT: ClassVar["JoinType"]
    INNER: ClassVar["JoinType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


JoinType.LEFT = JoinType("left")
JoinType.INNER = JoinType("inner")
