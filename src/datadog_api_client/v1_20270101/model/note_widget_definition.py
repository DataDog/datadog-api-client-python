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
    from datadog_api_client.v1_20270101.model.note_widget_definition_tick_edge import NoteWidgetDefinitionTickEdge
    from datadog_api_client.v1_20270101.model.note_widget_definition_type import NoteWidgetDefinitionType
    from datadog_api_client.v1_20270101.model.widget_vertical_align import WidgetVerticalAlign


class NoteWidgetDefinition(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.widget_text_align import WidgetTextAlign
        from datadog_api_client.v1_20270101.model.note_widget_definition_tick_edge import NoteWidgetDefinitionTickEdge
        from datadog_api_client.v1_20270101.model.note_widget_definition_type import NoteWidgetDefinitionType
        from datadog_api_client.v1_20270101.model.widget_vertical_align import WidgetVerticalAlign

        return {
            "background_color": (str,),
            "content": (str,),
            "description": (str,),
            "font_size": (str,),
            "has_padding": (bool,),
            "notes": (str,),
            "show_tick": (bool,),
            "text_align": (WidgetTextAlign,),
            "tick_edge": (NoteWidgetDefinitionTickEdge,),
            "tick_pos": (str,),
            "title": (str,),
            "title_align": (WidgetTextAlign,),
            "title_size": (str,),
            "type": (NoteWidgetDefinitionType,),
            "vertical_align": (WidgetVerticalAlign,),
        }

    attribute_map = {
        "background_color": "background_color",
        "content": "content",
        "description": "description",
        "font_size": "font_size",
        "has_padding": "has_padding",
        "notes": "notes",
        "show_tick": "show_tick",
        "text_align": "text_align",
        "tick_edge": "tick_edge",
        "tick_pos": "tick_pos",
        "title": "title",
        "title_align": "title_align",
        "title_size": "title_size",
        "type": "type",
        "vertical_align": "vertical_align",
    }

    def __init__(
        self_,
        content: str,
        type: NoteWidgetDefinitionType,
        background_color: Union[str, UnsetType] = unset,
        description: Union[str, UnsetType] = unset,
        font_size: Union[str, UnsetType] = unset,
        has_padding: Union[bool, UnsetType] = unset,
        notes: Union[str, UnsetType] = unset,
        show_tick: Union[bool, UnsetType] = unset,
        text_align: Union[WidgetTextAlign, UnsetType] = unset,
        tick_edge: Union[NoteWidgetDefinitionTickEdge, UnsetType] = unset,
        tick_pos: Union[str, UnsetType] = unset,
        title: Union[str, UnsetType] = unset,
        title_align: Union[WidgetTextAlign, UnsetType] = unset,
        title_size: Union[str, UnsetType] = unset,
        vertical_align: Union[WidgetVerticalAlign, UnsetType] = unset,
        **kwargs,
    ):
        """
        The notes and links widget is similar to free text widget, but allows for more formatting options.

        :param background_color: Background color.
        :type background_color: str, optional

        :param content: Content.
        :type content: str

        :param description: The description of the widget.
        :type description: str, optional

        :param font_size: Font size.
        :type font_size: str, optional

        :param has_padding: Has padding.
        :type has_padding: bool, optional

        :param notes: Optional free-form notes associated with the widget.
        :type notes: str, optional

        :param show_tick: Show tick.
        :type show_tick: bool, optional

        :param text_align: Widget Text Align.
        :type text_align: WidgetTextAlign, optional

        :param tick_edge: Note Widget Definition Tick Edge.
        :type tick_edge: NoteWidgetDefinitionTickEdge, optional

        :param tick_pos: Tick pos.
        :type tick_pos: str, optional

        :param title: Title of the widget.
        :type title: str, optional

        :param title_align: Widget Text Align.
        :type title_align: WidgetTextAlign, optional

        :param title_size: Size of the title.
        :type title_size: str, optional

        :param type: Type discriminator.
        :type type: NoteWidgetDefinitionType

        :param vertical_align: How to align the widget content vertically.
        :type vertical_align: WidgetVerticalAlign, optional
        """
        if background_color is not unset:
            kwargs["background_color"] = background_color
        if description is not unset:
            kwargs["description"] = description
        if font_size is not unset:
            kwargs["font_size"] = font_size
        if has_padding is not unset:
            kwargs["has_padding"] = has_padding
        if notes is not unset:
            kwargs["notes"] = notes
        if show_tick is not unset:
            kwargs["show_tick"] = show_tick
        if text_align is not unset:
            kwargs["text_align"] = text_align
        if tick_edge is not unset:
            kwargs["tick_edge"] = tick_edge
        if tick_pos is not unset:
            kwargs["tick_pos"] = tick_pos
        if title is not unset:
            kwargs["title"] = title
        if title_align is not unset:
            kwargs["title_align"] = title_align
        if title_size is not unset:
            kwargs["title_size"] = title_size
        if vertical_align is not unset:
            kwargs["vertical_align"] = vertical_align
        super().__init__(kwargs)

        self_.content = content
        self_.type = type
