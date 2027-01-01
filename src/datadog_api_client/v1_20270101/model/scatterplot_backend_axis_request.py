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
    from datadog_api_client.v1_20270101.model.widget_aggregator import WidgetAggregator


class ScatterplotBackendAxisRequest(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.widget_aggregator import WidgetAggregator

        return {
            "aggregator": (WidgetAggregator,),
            "q": (str,),
        }

    attribute_map = {
        "aggregator": "aggregator",
        "q": "q",
    }

    def __init__(self_, q: str, aggregator: Union[WidgetAggregator, UnsetType] = unset, **kwargs):
        """
        Scatterplot Backend Axis Request.

        :param aggregator: Widget Aggregator.
        :type aggregator: WidgetAggregator, optional

        :param q: Widget query. Deprecated - Use ``queries`` and ``formulas`` instead.
        :type q: str
        """
        if aggregator is not unset:
            kwargs["aggregator"] = aggregator
        super().__init__(kwargs)

        self_.q = q
