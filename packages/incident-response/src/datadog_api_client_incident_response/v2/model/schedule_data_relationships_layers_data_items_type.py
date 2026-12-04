# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class ScheduleDataRelationshipsLayersDataItemsType(ModelSimple):
    """
    Layers resource type.

    :param value: If omitted defaults to "layers". Must be one of ["layers"].
    :type value: str
    """

    allowed_values = {
        "layers",
    }
    LAYERS: ClassVar["ScheduleDataRelationshipsLayersDataItemsType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


ScheduleDataRelationshipsLayersDataItemsType.LAYERS = ScheduleDataRelationshipsLayersDataItemsType("layers")
