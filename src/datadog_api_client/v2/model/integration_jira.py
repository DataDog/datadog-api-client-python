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
    from datadog_api_client.v2.model.integration_jira_auto_creation import IntegrationJiraAutoCreation
    from datadog_api_client.v2.model.integration_jira_inbound_creation import IntegrationJiraInboundCreation
    from datadog_api_client.v2.model.integration_jira_metadata import IntegrationJiraMetadata
    from datadog_api_client.v2.model.integration_jira_sync import IntegrationJiraSync


class IntegrationJira(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.integration_jira_auto_creation import IntegrationJiraAutoCreation
        from datadog_api_client.v2.model.integration_jira_inbound_creation import IntegrationJiraInboundCreation
        from datadog_api_client.v2.model.integration_jira_metadata import IntegrationJiraMetadata
        from datadog_api_client.v2.model.integration_jira_sync import IntegrationJiraSync

        return {
            "auto_creation": (IntegrationJiraAutoCreation,),
            "enabled": (bool,),
            "inbound_creation": (IntegrationJiraInboundCreation,),
            "metadata": (IntegrationJiraMetadata,),
            "sync": (IntegrationJiraSync,),
            "template_id": (str,),
        }

    attribute_map = {
        "auto_creation": "auto_creation",
        "enabled": "enabled",
        "inbound_creation": "inbound_creation",
        "metadata": "metadata",
        "sync": "sync",
        "template_id": "template_id",
    }

    def __init__(
        self_,
        auto_creation: Union[IntegrationJiraAutoCreation, UnsetType] = unset,
        enabled: Union[bool, UnsetType] = unset,
        inbound_creation: Union[IntegrationJiraInboundCreation, UnsetType] = unset,
        metadata: Union[IntegrationJiraMetadata, UnsetType] = unset,
        sync: Union[IntegrationJiraSync, UnsetType] = unset,
        template_id: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Jira integration settings. Use ``template_id`` and ``inbound_creation`` ; legacy sync fields are deprecated.

        :param auto_creation: Deprecated: Auto-creation settings for Jira issues from work items. Use automation rules with ``ROUTE_TO_INTEGRATION`` instead. **Deprecated**.
        :type auto_creation: IntegrationJiraAutoCreation, optional

        :param enabled: Deprecated: Whether Jira integration is enabled. Use ``template_id`` and integration templates instead. **Deprecated**.
        :type enabled: bool, optional

        :param inbound_creation: Configuration for creating Datadog work items from incoming Jira issues using the project's pinned Jira integration template.
        :type inbound_creation: IntegrationJiraInboundCreation, optional

        :param metadata: Deprecated: Metadata for connecting a Work Management project to a Jira project. Use ``template_id`` and integration templates instead. **Deprecated**.
        :type metadata: IntegrationJiraMetadata, optional

        :param sync: Deprecated: Synchronization configuration for Jira integration. Use ``template_id`` and integration templates instead. **Deprecated**.
        :type sync: IntegrationJiraSync, optional

        :param template_id: Identifier of the Jira integration template pinned to this project as its default destination. Set to an empty string on update to clear the pin.
        :type template_id: str, optional
        """
        if auto_creation is not unset:
            kwargs["auto_creation"] = auto_creation
        if enabled is not unset:
            kwargs["enabled"] = enabled
        if inbound_creation is not unset:
            kwargs["inbound_creation"] = inbound_creation
        if metadata is not unset:
            kwargs["metadata"] = metadata
        if sync is not unset:
            kwargs["sync"] = sync
        if template_id is not unset:
            kwargs["template_id"] = template_id
        super().__init__(kwargs)
