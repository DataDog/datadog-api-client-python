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
    from datadog_api_client.v1_20270101.model.widget_number_format import WidgetNumberFormat
    from datadog_api_client.v1_20270101.model.formula_events_query import FormulaEventsQuery
    from datadog_api_client.v1_20270101.model.histogram_request_type import HistogramRequestType


class EventsHistogramRequest(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.widget_number_format import WidgetNumberFormat
        from datadog_api_client.v1_20270101.model.formula_events_query import FormulaEventsQuery
        from datadog_api_client.v1_20270101.model.histogram_request_type import HistogramRequestType

        return {
            "number_format": (WidgetNumberFormat,),
            "query": (FormulaEventsQuery,),
            "request_type": (HistogramRequestType,),
        }

    attribute_map = {
        "number_format": "number_format",
        "query": "query",
        "request_type": "request_type",
    }

    def __init__(
        self_,
        query: FormulaEventsQuery,
        request_type: HistogramRequestType,
        number_format: Union[WidgetNumberFormat, UnsetType] = unset,
        **kwargs,
    ):
        """
        Defines a histogram-of-points query over an events platform track
        This returns a histogram that counts the number of raw events that fall into each histogram value bucket, based on the values of the facet used in the 'compute' aggregation

        :param number_format: Widget Number Format.
        :type number_format: WidgetNumberFormat, optional

        :param query: Formula Events Query.
        :type query: FormulaEventsQuery

        :param request_type: Histogram request type discriminator.
        :type request_type: HistogramRequestType
        """
        if number_format is not unset:
            kwargs["number_format"] = number_format
        super().__init__(kwargs)

        self_.query = query
        self_.request_type = request_type
