# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v1_20270101.model.threshold_formatting_rule import ThresholdFormattingRule


class HostmapTileDefFillRequest(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.threshold_formatting_rule import ThresholdFormattingRule

        return {
            "conditional_formats": ([ThresholdFormattingRule],),
            "q": (str,),
        }

    attribute_map = {
        "conditional_formats": "conditional_formats",
        "q": "q",
    }

    def __init__(self_, q: str, conditional_formats: Union[List[ThresholdFormattingRule], UnsetType] = unset, **kwargs):
        """
        Product type for combining the data-specific part of a widget request with the widget-specific part

        :param conditional_formats: Conditional formatting rules.
        :type conditional_formats: [ThresholdFormattingRule], optional

        :param q: Widget query. Deprecated - Use ``queries`` and ``formulas`` instead.
        :type q: str
        """
        if conditional_formats is not unset:
            kwargs["conditional_formats"] = conditional_formats
        super().__init__(kwargs)

        self_.q = q
