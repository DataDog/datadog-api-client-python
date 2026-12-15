# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class CaseAggregateResourceType(ModelSimple):
    """
    JSON:API resource type for work item aggregation requests.

    :param value: If omitted defaults to "aggregate". Must be one of ["aggregate"].
    :type value: str
    """

    allowed_values = {
        "aggregate",
    }
    AGGREGATE: ClassVar["CaseAggregateResourceType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


CaseAggregateResourceType.AGGREGATE = CaseAggregateResourceType("aggregate")
