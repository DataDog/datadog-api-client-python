# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class TreeMapWidgetDefinitionSizeBy(ModelSimple):
    """
    Tree Map Widget Definition Size By.

    :param value: Must be one of ["pct_cpu", "pct_mem"].
    :type value: str
    """

    allowed_values = {
        "pct_cpu",
        "pct_mem",
    }
    PCT_CPU: ClassVar["TreeMapWidgetDefinitionSizeBy"]
    PCT_MEM: ClassVar["TreeMapWidgetDefinitionSizeBy"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


TreeMapWidgetDefinitionSizeBy.PCT_CPU = TreeMapWidgetDefinitionSizeBy("pct_cpu")
TreeMapWidgetDefinitionSizeBy.PCT_MEM = TreeMapWidgetDefinitionSizeBy("pct_mem")
