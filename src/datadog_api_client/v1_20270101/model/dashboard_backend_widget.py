# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelComposed,
    cached_property,
)


class DashboardBackendWidget(ModelComposed):
    def __init__(self, **kwargs):
        """
        Dashboard Backend Widget.

        :param definition: Definition of a dashboard widget.
        :type definition: DashboardBackendWidgetDefinition

        :param id: ID of the widget.
        :type id: float, optional

        :param layout: The layout for a widget on a `free` or **new dashboard layout** dashboard.
        :type layout: WidgetLayout, optional

        :param custom_links: List of custom links.
        :type custom_links: [WidgetCustomLink], optional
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
        from datadog_api_client.v1_20270101.model.standard_dashboard_backend_widget import (
            StandardDashboardBackendWidget,
        )
        from datadog_api_client.v1_20270101.model.wildcard_backend_widget import WildcardBackendWidget

        return {
            "oneOf": [
                StandardDashboardBackendWidget,
                WildcardBackendWidget,
            ],
        }
