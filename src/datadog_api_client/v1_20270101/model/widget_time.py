# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelComposed,
    cached_property,
)


class WidgetTime(ModelComposed):
    def __init__(self, **kwargs):
        """
        Widget Time.

        :param _from: Start of the time range.
        :type _from: float

        :param hide_incomplete_cost_data: Hide incomplete cost data.
        :type hide_incomplete_cost_data: bool, optional

        :param to: End of the time range.
        :type to: float

        :param type: Fixed time span type discriminator.
        :type type: WidgetNewFixedSpanType

        :param unit: Unit.
        :type unit: str

        :param value: Value.
        :type value: float

        :param offset: Offset.
        :type offset: float

        :param live_span: Legacy Live Span.
        :type live_span: LegacyLiveSpan
        """
        super().__init__(kwargs)

    @cached_property
    def _composed_schemas(_):
        # we need this here to make our import statements work
        # we must store _composed_schemas in here so the code is only run
        # when we invoke this method. If we kept this at the class
        # level we would get an error because the class level
        # code would be run when this module is imported, and these composed
        # classes don't exist yet because their module has not finished
        # loading
        from datadog_api_client.v1_20270101.model.widget_time_fixed import WidgetTimeFixed
        from datadog_api_client.v1_20270101.model.widget_time_live import WidgetTimeLive
        from datadog_api_client.v1_20270101.model.widget_time_variant3 import WidgetTimeVariant3
        from datadog_api_client.v1_20270101.model.widget_time_live_span import WidgetTimeLiveSpan
        from datadog_api_client.v1_20270101.model.widget_time_variant5 import WidgetTimeVariant5

        return {
            "oneOf": [
                WidgetTimeFixed,
                WidgetTimeLive,
                WidgetTimeVariant3,
                WidgetTimeLiveSpan,
                WidgetTimeVariant5,
            ],
        }
