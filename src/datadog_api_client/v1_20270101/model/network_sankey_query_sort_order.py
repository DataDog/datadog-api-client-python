# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class NetworkSankeyQuerySortOrder(ModelSimple):
    """
    Network Sankey Query Sort Order.

    :param value: Must be one of ["desc", "asc"].
    :type value: str
    """

    allowed_values = {
        "desc",
        "asc",
    }
    DESC: ClassVar["NetworkSankeyQuerySortOrder"]
    ASC: ClassVar["NetworkSankeyQuerySortOrder"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


NetworkSankeyQuerySortOrder.DESC = NetworkSankeyQuerySortOrder("desc")
NetworkSankeyQuerySortOrder.ASC = NetworkSankeyQuerySortOrder("asc")
