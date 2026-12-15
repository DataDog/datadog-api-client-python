# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class RecommendationsAggregateSortType(ModelSimple):
    """
    `alphabetical` orders by the field's value; `measure` orders by one of the request's computes.

    :param value: If omitted defaults to "alphabetical". Must be one of ["alphabetical", "measure"].
    :type value: str
    """

    allowed_values = {
        "alphabetical",
        "measure",
    }
    ALPHABETICAL: ClassVar["RecommendationsAggregateSortType"]
    MEASURE: ClassVar["RecommendationsAggregateSortType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


RecommendationsAggregateSortType.ALPHABETICAL = RecommendationsAggregateSortType("alphabetical")
RecommendationsAggregateSortType.MEASURE = RecommendationsAggregateSortType("measure")
