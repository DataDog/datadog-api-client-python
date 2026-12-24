# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class NoteWidgetDefinitionTickEdge(ModelSimple):
    """
    Note Widget Definition Tick Edge.

    :param value: Must be one of ["left", "right", "top", "bottom"].
    :type value: str
    """

    allowed_values = {
        "left",
        "right",
        "top",
        "bottom",
    }
    LEFT: ClassVar["NoteWidgetDefinitionTickEdge"]
    RIGHT: ClassVar["NoteWidgetDefinitionTickEdge"]
    TOP: ClassVar["NoteWidgetDefinitionTickEdge"]
    BOTTOM: ClassVar["NoteWidgetDefinitionTickEdge"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


NoteWidgetDefinitionTickEdge.LEFT = NoteWidgetDefinitionTickEdge("left")
NoteWidgetDefinitionTickEdge.RIGHT = NoteWidgetDefinitionTickEdge("right")
NoteWidgetDefinitionTickEdge.TOP = NoteWidgetDefinitionTickEdge("top")
NoteWidgetDefinitionTickEdge.BOTTOM = NoteWidgetDefinitionTickEdge("bottom")
