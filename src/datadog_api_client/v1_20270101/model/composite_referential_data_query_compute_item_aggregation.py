# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class CompositeReferentialDataQueryComputeItemAggregation(ModelSimple):
    """
    Composite Referential Data Query Compute Item Aggregation.

    :param value: Must be one of ["min", "avg", "sum", "max", "count"].
    :type value: str
    """

    allowed_values = {
        "min",
        "avg",
        "sum",
        "max",
        "count",
    }
    MIN: ClassVar["CompositeReferentialDataQueryComputeItemAggregation"]
    AVG: ClassVar["CompositeReferentialDataQueryComputeItemAggregation"]
    SUM: ClassVar["CompositeReferentialDataQueryComputeItemAggregation"]
    MAX: ClassVar["CompositeReferentialDataQueryComputeItemAggregation"]
    COUNT: ClassVar["CompositeReferentialDataQueryComputeItemAggregation"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


CompositeReferentialDataQueryComputeItemAggregation.MIN = CompositeReferentialDataQueryComputeItemAggregation("min")
CompositeReferentialDataQueryComputeItemAggregation.AVG = CompositeReferentialDataQueryComputeItemAggregation("avg")
CompositeReferentialDataQueryComputeItemAggregation.SUM = CompositeReferentialDataQueryComputeItemAggregation("sum")
CompositeReferentialDataQueryComputeItemAggregation.MAX = CompositeReferentialDataQueryComputeItemAggregation("max")
CompositeReferentialDataQueryComputeItemAggregation.COUNT = CompositeReferentialDataQueryComputeItemAggregation("count")
