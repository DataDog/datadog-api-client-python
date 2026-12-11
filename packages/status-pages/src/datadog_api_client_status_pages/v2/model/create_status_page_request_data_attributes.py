# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_status_pages.v2.model.create_status_page_request_data_attributes_components_items import (
        CreateStatusPageRequestDataAttributesComponentsItems,
    )
    from datadog_api_client_status_pages.v2.model.create_status_page_request_data_attributes_type import (
        CreateStatusPageRequestDataAttributesType,
    )
    from datadog_api_client_status_pages.v2.model.create_status_page_request_data_attributes_visualization_layout import (
        CreateStatusPageRequestDataAttributesVisualizationLayout,
    )
    from datadog_api_client_status_pages.v2.model.create_status_page_request_data_attributes_visualization_type import (
        CreateStatusPageRequestDataAttributesVisualizationType,
    )


class CreateStatusPageRequestDataAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_status_pages.v2.model.create_status_page_request_data_attributes_components_items import (
            CreateStatusPageRequestDataAttributesComponentsItems,
        )
        from datadog_api_client_status_pages.v2.model.create_status_page_request_data_attributes_type import (
            CreateStatusPageRequestDataAttributesType,
        )
        from datadog_api_client_status_pages.v2.model.create_status_page_request_data_attributes_visualization_layout import (
            CreateStatusPageRequestDataAttributesVisualizationLayout,
        )
        from datadog_api_client_status_pages.v2.model.create_status_page_request_data_attributes_visualization_type import (
            CreateStatusPageRequestDataAttributesVisualizationType,
        )

        return {
            "company_logo": (str,),
            "components": ([CreateStatusPageRequestDataAttributesComponentsItems],),
            "domain_prefix": (str,),
            "email_header_image": (str,),
            "email_notifications_enabled": (bool,),
            "favicon": (str,),
            "ms_teams_subscriptions_enabled": (bool,),
            "name": (str,),
            "rss_feed_enabled": (bool,),
            "slack_app_icon": (str,),
            "slack_subscriptions_enabled": (bool,),
            "subscriptions_enabled": (bool,),
            "type": (CreateStatusPageRequestDataAttributesType,),
            "visualization_layout": (CreateStatusPageRequestDataAttributesVisualizationLayout,),
            "visualization_type": (CreateStatusPageRequestDataAttributesVisualizationType,),
        }

    attribute_map = {
        "company_logo": "company_logo",
        "components": "components",
        "domain_prefix": "domain_prefix",
        "email_header_image": "email_header_image",
        "email_notifications_enabled": "email_notifications_enabled",
        "favicon": "favicon",
        "ms_teams_subscriptions_enabled": "ms_teams_subscriptions_enabled",
        "name": "name",
        "rss_feed_enabled": "rss_feed_enabled",
        "slack_app_icon": "slack_app_icon",
        "slack_subscriptions_enabled": "slack_subscriptions_enabled",
        "subscriptions_enabled": "subscriptions_enabled",
        "type": "type",
        "visualization_layout": "visualization_layout",
        "visualization_type": "visualization_type",
    }

    def __init__(
        self_,
        domain_prefix: str,
        name: str,
        type: CreateStatusPageRequestDataAttributesType,
        visualization_type: CreateStatusPageRequestDataAttributesVisualizationType,
        company_logo: Union[str, UnsetType] = unset,
        components: Union[List[CreateStatusPageRequestDataAttributesComponentsItems], UnsetType] = unset,
        email_header_image: Union[str, UnsetType] = unset,
        email_notifications_enabled: Union[bool, UnsetType] = unset,
        favicon: Union[str, UnsetType] = unset,
        ms_teams_subscriptions_enabled: Union[bool, UnsetType] = unset,
        rss_feed_enabled: Union[bool, UnsetType] = unset,
        slack_app_icon: Union[str, UnsetType] = unset,
        slack_subscriptions_enabled: Union[bool, UnsetType] = unset,
        subscriptions_enabled: Union[bool, UnsetType] = unset,
        visualization_layout: Union[CreateStatusPageRequestDataAttributesVisualizationLayout, UnsetType] = unset,
        **kwargs,
    ):
        """
        The supported attributes for creating a status page.

        :param company_logo: The base64-encoded image data displayed on the status page.
        :type company_logo: str, optional

        :param components: The components displayed on the status page.
        :type components: [CreateStatusPageRequestDataAttributesComponentsItems], optional

        :param domain_prefix: The subdomain of the status page URL. Public pages use ``https://{domain_prefix}.statuspage.datadoghq.com`` , while private pages use ``https://{domain_prefix}.private.statuspage.datadoghq.com``. Globally unique across Datadog Status Pages.
        :type domain_prefix: str

        :param email_header_image: Base64-encoded image data included in email notifications sent to status page subscribers.
        :type email_header_image: str, optional

        :param email_notifications_enabled: Whether email notifications are enabled for the status page. Must be enabled when ``subscriptions_enabled`` is ``true``.
        :type email_notifications_enabled: bool, optional

        :param favicon: Base64-encoded image data displayed in the browser tab.
        :type favicon: str, optional

        :param ms_teams_subscriptions_enabled: Whether Microsoft Teams subscriptions are enabled for the status page.
        :type ms_teams_subscriptions_enabled: bool, optional

        :param name: The name of the status page.
        :type name: str

        :param rss_feed_enabled: Whether the RSS feed is enabled for the status page.
        :type rss_feed_enabled: bool, optional

        :param slack_app_icon: The base64-encoded image data used as the Slack app icon.
        :type slack_app_icon: str, optional

        :param slack_subscriptions_enabled: Whether Slack subscriptions are enabled for the status page.
        :type slack_subscriptions_enabled: bool, optional

        :param subscriptions_enabled: Whether users can subscribe to the status page.
        :type subscriptions_enabled: bool, optional

        :param type: The type of the status page controlling how the status page is accessed. Public pages are accessible to anyone, internal pages are accessible to authenticated users in the Datadog organization, and private pages are accessible only to users matching an allow email access policy and no deny email access policy.
        :type type: CreateStatusPageRequestDataAttributesType

        :param visualization_layout: The layout of components on the status page. Defaults to ``list``. ``grid`` requires ``visualization_type`` to be ``component_name_only`` ; changing ``visualization_type`` to any other value resets the layout to ``list``.
        :type visualization_layout: CreateStatusPageRequestDataAttributesVisualizationLayout, optional

        :param visualization_type: The visualization type of the status page.
        :type visualization_type: CreateStatusPageRequestDataAttributesVisualizationType
        """
        if company_logo is not unset:
            kwargs["company_logo"] = company_logo
        if components is not unset:
            kwargs["components"] = components
        if email_header_image is not unset:
            kwargs["email_header_image"] = email_header_image
        if email_notifications_enabled is not unset:
            kwargs["email_notifications_enabled"] = email_notifications_enabled
        if favicon is not unset:
            kwargs["favicon"] = favicon
        if ms_teams_subscriptions_enabled is not unset:
            kwargs["ms_teams_subscriptions_enabled"] = ms_teams_subscriptions_enabled
        if rss_feed_enabled is not unset:
            kwargs["rss_feed_enabled"] = rss_feed_enabled
        if slack_app_icon is not unset:
            kwargs["slack_app_icon"] = slack_app_icon
        if slack_subscriptions_enabled is not unset:
            kwargs["slack_subscriptions_enabled"] = slack_subscriptions_enabled
        if subscriptions_enabled is not unset:
            kwargs["subscriptions_enabled"] = subscriptions_enabled
        if visualization_layout is not unset:
            kwargs["visualization_layout"] = visualization_layout
        super().__init__(kwargs)

        self_.domain_prefix = domain_prefix
        self_.name = name
        self_.type = type
        self_.visualization_type = visualization_type
