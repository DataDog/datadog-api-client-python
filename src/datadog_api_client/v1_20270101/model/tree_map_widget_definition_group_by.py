# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class TreeMapWidgetDefinitionGroupBy(ModelSimple):
    """
    Grouping for process-memory treemaps: `process`, `user`, or `family`.

    :param value: Must be one of ["process", "user", "family"].
    :type value: str
    """

    allowed_values = {
        "process",
        "user",
        "family",
    }
    PROCESS: ClassVar["TreeMapWidgetDefinitionGroupBy"]
    USER: ClassVar["TreeMapWidgetDefinitionGroupBy"]
    FAMILY: ClassVar["TreeMapWidgetDefinitionGroupBy"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


TreeMapWidgetDefinitionGroupBy.PROCESS = TreeMapWidgetDefinitionGroupBy("process")
TreeMapWidgetDefinitionGroupBy.USER = TreeMapWidgetDefinitionGroupBy("user")
TreeMapWidgetDefinitionGroupBy.FAMILY = TreeMapWidgetDefinitionGroupBy("family")
