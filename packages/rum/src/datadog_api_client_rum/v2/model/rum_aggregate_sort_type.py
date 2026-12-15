# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class RUMAggregateSortType(ModelSimple):
    """
    The type of sorting algorithm. `alphabetical` sorts buckets by the facet value, while `measure` sorts them by a computed aggregation. A sort that sets `aggregation` or `metric` must use `measure`.

    :param value: If omitted defaults to "alphabetical". Must be one of ["alphabetical", "measure"].
    :type value: str
    """

    allowed_values = {
        "alphabetical",
        "measure",
    }
    ALPHABETICAL: ClassVar["RUMAggregateSortType"]
    MEASURE: ClassVar["RUMAggregateSortType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


RUMAggregateSortType.ALPHABETICAL = RUMAggregateSortType("alphabetical")
RUMAggregateSortType.MEASURE = RUMAggregateSortType("measure")
