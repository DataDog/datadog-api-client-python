# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v1_20270101.model.tree_widget_palette import TreeWidgetPalette


class TreemapRequestStyle(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.tree_widget_palette import TreeWidgetPalette

        return {
            "palette": (TreeWidgetPalette,),
        }

    attribute_map = {
        "palette": "palette",
    }

    def __init__(self_, palette: Union[TreeWidgetPalette, UnsetType] = unset, **kwargs):
        """
        Treemap Request Style.

        :param palette: Color palette for treemap and sunburst widgets.
        :type palette: TreeWidgetPalette, optional
        """
        if palette is not unset:
            kwargs["palette"] = palette
        super().__init__(kwargs)
