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
    from datadog_api_client.v1_20270101.model.image_margin import ImageMargin
    from datadog_api_client.v1_20270101.model.image_widget_definition_sizing import ImageWidgetDefinitionSizing
    from datadog_api_client.v1_20270101.model.image_widget_definition_type import ImageWidgetDefinitionType
    from datadog_api_client.v1_20270101.model.widget_vertical_align import WidgetVerticalAlign


class ImageWidgetDefinition(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.widget_text_align import WidgetTextAlign
        from datadog_api_client.v1_20270101.model.image_margin import ImageMargin
        from datadog_api_client.v1_20270101.model.image_widget_definition_sizing import ImageWidgetDefinitionSizing
        from datadog_api_client.v1_20270101.model.image_widget_definition_type import ImageWidgetDefinitionType
        from datadog_api_client.v1_20270101.model.widget_vertical_align import WidgetVerticalAlign

        return {
            "caption": (str,),
            "has_background": (bool,),
            "has_border": (bool,),
            "horizontal_align": (WidgetTextAlign,),
            "margin": (ImageMargin,),
            "sizing": (ImageWidgetDefinitionSizing,),
            "type": (ImageWidgetDefinitionType,),
            "url": (str,),
            "url_dark_theme": (str,),
            "vertical_align": (WidgetVerticalAlign,),
        }

    attribute_map = {
        "caption": "caption",
        "has_background": "has_background",
        "has_border": "has_border",
        "horizontal_align": "horizontal_align",
        "margin": "margin",
        "sizing": "sizing",
        "type": "type",
        "url": "url",
        "url_dark_theme": "url_dark_theme",
        "vertical_align": "vertical_align",
    }

    def __init__(
        self_,
        type: ImageWidgetDefinitionType,
        url: str,
        caption: Union[str, UnsetType] = unset,
        has_background: Union[bool, UnsetType] = unset,
        has_border: Union[bool, UnsetType] = unset,
        horizontal_align: Union[WidgetTextAlign, UnsetType] = unset,
        margin: Union[ImageMargin, UnsetType] = unset,
        sizing: Union[ImageWidgetDefinitionSizing, float, str, UnsetType] = unset,
        url_dark_theme: Union[str, UnsetType] = unset,
        vertical_align: Union[WidgetVerticalAlign, UnsetType] = unset,
        **kwargs,
    ):
        """
        The image widget allows you to embed an image on your dashboard. An image can be a PNG, JPG, or animated GIF.

        :param caption: Caption.
        :type caption: str, optional

        :param has_background: Has background.
        :type has_background: bool, optional

        :param has_border: Has border.
        :type has_border: bool, optional

        :param horizontal_align: Widget Text Align.
        :type horizontal_align: WidgetTextAlign, optional

        :param margin: Image Margin.
        :type margin: ImageMargin, optional

        :param sizing: How to size the image in the widget, mapped to CSS ``object-fit`` : ``fill`` , ``contain`` (default), ``cover`` , ``none`` , or ``scale-down``. Legacy aliases ``zoom`` , ``fit`` , and ``center`` are also accepted; numeric values are accepted for legacy compatibility but have no effect.
        :type sizing: ImageWidgetDefinitionSizing, optional

        :param type: Type discriminator.
        :type type: ImageWidgetDefinitionType

        :param url: Url.
        :type url: str

        :param url_dark_theme: Url dark theme.
        :type url_dark_theme: str, optional

        :param vertical_align: How to align the widget content vertically.
        :type vertical_align: WidgetVerticalAlign, optional
        """
        if caption is not unset:
            kwargs["caption"] = caption
        if has_background is not unset:
            kwargs["has_background"] = has_background
        if has_border is not unset:
            kwargs["has_border"] = has_border
        if horizontal_align is not unset:
            kwargs["horizontal_align"] = horizontal_align
        if margin is not unset:
            kwargs["margin"] = margin
        if sizing is not unset:
            kwargs["sizing"] = sizing
        if url_dark_theme is not unset:
            kwargs["url_dark_theme"] = url_dark_theme
        if vertical_align is not unset:
            kwargs["vertical_align"] = vertical_align
        super().__init__(kwargs)

        self_.type = type
        self_.url = url
