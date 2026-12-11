# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class TimelineCellResourceType(ModelSimple):
    """
    JSON:API resource type for timeline cells.

    :param value: If omitted defaults to "timeline_cell". Must be one of ["timeline_cell"].
    :type value: str
    """

    allowed_values = {
        "timeline_cell",
    }
    TIMELINE_CELL: ClassVar["TimelineCellResourceType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


TimelineCellResourceType.TIMELINE_CELL = TimelineCellResourceType("timeline_cell")
