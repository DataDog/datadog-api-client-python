# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelComposed,
    cached_property,
)


class EmbeddedAppWidgetDefinition(ModelComposed):
    def __init__(self, **kwargs):
        """
        The embedded app widget displays an App Builder app on a dashboard. Exactly one of ``app_id`` or ``template_id`` must be provided; they cannot be provided together.

        :param app_id: UUID of the App Builder app to embed.
        :type app_id: str

        :param description: The description of the widget.
        :type description: str, optional

        :param inputs: Inputs.
        :type inputs: [AppBuilderInputValue], optional

        :param notes: Optional free-form notes associated with the widget.
        :type notes: str, optional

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

        :param template_id: ID of the built-in app template to embed.
        :type template_id: str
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
        from datadog_api_client.v1_20270101.model.embedded_app_widget_definition_app_id import (
            EmbeddedAppWidgetDefinitionAppId,
        )
        from datadog_api_client.v1_20270101.model.embedded_app_widget_definition_template_id import (
            EmbeddedAppWidgetDefinitionTemplateId,
        )

        return {
            "oneOf": [
                EmbeddedAppWidgetDefinitionAppId,
                EmbeddedAppWidgetDefinitionTemplateId,
            ],
        }
