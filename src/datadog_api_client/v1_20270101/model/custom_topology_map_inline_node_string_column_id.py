# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class CustomTopologyMapInlineNodeStringColumnId(ModelSimple):
    """
    Column ID. Must be unique across the whole data table.

        - 'title': bolded text at the top of the node.
        - 'subtitle': smaller text directly below the title.

    :param value: Must be one of ["title", "subtitle"].
    :type value: str
    """

    allowed_values = {
        "title",
        "subtitle",
    }
    TITLE: ClassVar["CustomTopologyMapInlineNodeStringColumnId"]
    SUBTITLE: ClassVar["CustomTopologyMapInlineNodeStringColumnId"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


CustomTopologyMapInlineNodeStringColumnId.TITLE = CustomTopologyMapInlineNodeStringColumnId("title")
CustomTopologyMapInlineNodeStringColumnId.SUBTITLE = CustomTopologyMapInlineNodeStringColumnId("subtitle")
