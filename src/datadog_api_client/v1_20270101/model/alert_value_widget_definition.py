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
    from datadog_api_client.v1_20270101.model.widget_text_align import WidgetTextAlign
    from datadog_api_client.v1_20270101.model.widget_time import WidgetTime
    from datadog_api_client.v1_20270101.model.alert_value_widget_definition_type import AlertValueWidgetDefinitionType
    from datadog_api_client.v1_20270101.model.widget_time_fixed import WidgetTimeFixed
    from datadog_api_client.v1_20270101.model.widget_time_live import WidgetTimeLive
    from datadog_api_client.v1_20270101.model.widget_time_variant3 import WidgetTimeVariant3
    from datadog_api_client.v1_20270101.model.widget_time_live_span import WidgetTimeLiveSpan
    from datadog_api_client.v1_20270101.model.widget_time_variant5 import WidgetTimeVariant5


class AlertValueWidgetDefinition(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.widget_text_align import WidgetTextAlign
        from datadog_api_client.v1_20270101.model.widget_time import WidgetTime
        from datadog_api_client.v1_20270101.model.alert_value_widget_definition_type import (
            AlertValueWidgetDefinitionType,
        )

        return {
            "alert_id": (str,),
            "description": (str,),
            "notes": (str,),
            "precision": (float,),
            "text_align": (WidgetTextAlign,),
            "text_size": (str,),
            "time": (WidgetTime,),
            "title": (str,),
            "title_align": (WidgetTextAlign,),
            "title_size": (str,),
            "type": (AlertValueWidgetDefinitionType,),
            "unit": (str,),
        }

    attribute_map = {
        "alert_id": "alert_id",
        "description": "description",
        "notes": "notes",
        "precision": "precision",
        "text_align": "text_align",
        "text_size": "text_size",
        "time": "time",
        "title": "title",
        "title_align": "title_align",
        "title_size": "title_size",
        "type": "type",
        "unit": "unit",
    }

    def __init__(
        self_,
        alert_id: str,
        type: AlertValueWidgetDefinitionType,
        description: Union[str, UnsetType] = unset,
        notes: Union[str, UnsetType] = unset,
        precision: Union[float, UnsetType] = unset,
        text_align: Union[WidgetTextAlign, UnsetType] = unset,
        text_size: Union[str, UnsetType] = unset,
        time: Union[
            WidgetTime,
            WidgetTimeFixed,
            WidgetTimeLive,
            WidgetTimeVariant3,
            WidgetTimeLiveSpan,
            WidgetTimeVariant5,
            UnsetType,
        ] = unset,
        title: Union[str, UnsetType] = unset,
        title_align: Union[WidgetTextAlign, UnsetType] = unset,
        title_size: Union[str, UnsetType] = unset,
        unit: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Alert values are query values showing the current value of the metric in any monitor defined on your system.

        :param alert_id: Alert id.
        :type alert_id: str

        :param description: The description of the widget.
        :type description: str, optional

        :param notes: Optional free-form notes associated with the widget.
        :type notes: str, optional

        :param precision: Number of decimal to show. If not defined, will use the raw value.
        :type precision: float, optional

        :param text_align: Widget Text Align.
        :type text_align: WidgetTextAlign, optional

        :param text_size: Text size.
        :type text_size: str, optional

        :param time: Widget Time.
        :type time: WidgetTime, optional

        :param title: Title of the widget.
        :type title: str, optional

        :param title_align: Widget Text Align.
        :type title_align: WidgetTextAlign, optional

        :param title_size: Size of the title.
        :type title_size: str, optional

        :param type: Type discriminator.
        :type type: AlertValueWidgetDefinitionType

        :param unit: Unit.
        :type unit: str, optional
        """
        if description is not unset:
            kwargs["description"] = description
        if notes is not unset:
            kwargs["notes"] = notes
        if precision is not unset:
            kwargs["precision"] = precision
        if text_align is not unset:
            kwargs["text_align"] = text_align
        if text_size is not unset:
            kwargs["text_size"] = text_size
        if time is not unset:
            kwargs["time"] = time
        if title is not unset:
            kwargs["title"] = title
        if title_align is not unset:
            kwargs["title_align"] = title_align
        if title_size is not unset:
            kwargs["title_size"] = title_size
        if unit is not unset:
            kwargs["unit"] = unit
        super().__init__(kwargs)

        self_.alert_id = alert_id
        self_.type = type
