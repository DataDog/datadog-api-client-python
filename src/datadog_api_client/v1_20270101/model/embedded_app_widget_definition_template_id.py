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
    from datadog_api_client.v1_20270101.model.app_builder_input_value import AppBuilderInputValue
    from datadog_api_client.v1_20270101.model.widget_time import WidgetTime
    from datadog_api_client.v1_20270101.model.widget_text_align import WidgetTextAlign
    from datadog_api_client.v1_20270101.model.embedded_app_widget_definition_type import EmbeddedAppWidgetDefinitionType
    from datadog_api_client.v1_20270101.model.widget_time_fixed import WidgetTimeFixed
    from datadog_api_client.v1_20270101.model.widget_time_live import WidgetTimeLive
    from datadog_api_client.v1_20270101.model.widget_time_variant3 import WidgetTimeVariant3
    from datadog_api_client.v1_20270101.model.widget_time_live_span import WidgetTimeLiveSpan
    from datadog_api_client.v1_20270101.model.widget_time_variant5 import WidgetTimeVariant5


class EmbeddedAppWidgetDefinitionTemplateId(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.app_builder_input_value import AppBuilderInputValue
        from datadog_api_client.v1_20270101.model.widget_time import WidgetTime
        from datadog_api_client.v1_20270101.model.widget_text_align import WidgetTextAlign
        from datadog_api_client.v1_20270101.model.embedded_app_widget_definition_type import (
            EmbeddedAppWidgetDefinitionType,
        )

        return {
            "description": (str,),
            "inputs": ([AppBuilderInputValue],),
            "notes": (str,),
            "template_id": (str,),
            "time": (WidgetTime,),
            "title": (str,),
            "title_align": (WidgetTextAlign,),
            "title_size": (str,),
            "type": (EmbeddedAppWidgetDefinitionType,),
        }

    attribute_map = {
        "description": "description",
        "inputs": "inputs",
        "notes": "notes",
        "template_id": "template_id",
        "time": "time",
        "title": "title",
        "title_align": "title_align",
        "title_size": "title_size",
        "type": "type",
    }

    def __init__(
        self_,
        template_id: str,
        type: EmbeddedAppWidgetDefinitionType,
        description: Union[str, UnsetType] = unset,
        inputs: Union[List[AppBuilderInputValue], UnsetType] = unset,
        notes: Union[str, UnsetType] = unset,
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
        **kwargs,
    ):
        """
        The embedded app widget displays an App Builder app on a dashboard. Exactly one of ``app_id`` or ``template_id`` must be provided; they cannot be provided together.

        :param description: The description of the widget.
        :type description: str, optional

        :param inputs: Inputs.
        :type inputs: [AppBuilderInputValue], optional

        :param notes: Optional free-form notes associated with the widget.
        :type notes: str, optional

        :param template_id: ID of the built-in app template to embed.
        :type template_id: str

        :param time: Widget Time.
        :type time: WidgetTime, optional

        :param title: Title of the widget.
        :type title: str, optional

        :param title_align: Widget Text Align.
        :type title_align: WidgetTextAlign, optional

        :param title_size: Size of the title.
        :type title_size: str, optional

        :param type: Type of the embedded app widget.
        :type type: EmbeddedAppWidgetDefinitionType
        """
        if description is not unset:
            kwargs["description"] = description
        if inputs is not unset:
            kwargs["inputs"] = inputs
        if notes is not unset:
            kwargs["notes"] = notes
        if time is not unset:
            kwargs["time"] = time
        if title is not unset:
            kwargs["title"] = title
        if title_align is not unset:
            kwargs["title_align"] = title_align
        if title_size is not unset:
            kwargs["title_size"] = title_size
        super().__init__(kwargs)

        self_.template_id = template_id
        self_.type = type
