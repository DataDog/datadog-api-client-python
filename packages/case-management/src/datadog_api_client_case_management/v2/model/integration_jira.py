# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_case_management.v2.model.integration_jira_inbound_creation import (
        IntegrationJiraInboundCreation,
    )


class IntegrationJira(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_case_management.v2.model.integration_jira_inbound_creation import (
            IntegrationJiraInboundCreation,
        )

        return {
            "inbound_creation": (IntegrationJiraInboundCreation,),
            "template_id": (str,),
        }

    attribute_map = {
        "inbound_creation": "inbound_creation",
        "template_id": "template_id",
    }

    def __init__(
        self_,
        inbound_creation: Union[IntegrationJiraInboundCreation, UnsetType] = unset,
        template_id: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Jira integration settings.

        :param inbound_creation: Configuration for creating Datadog work items from incoming Jira issues using the project's pinned Jira integration template.
        :type inbound_creation: IntegrationJiraInboundCreation, optional

        :param template_id: Identifier of the Jira integration template pinned to this project as its default destination. Set to an empty string on update to clear the pin.
        :type template_id: str, optional
        """
        if inbound_creation is not unset:
            kwargs["inbound_creation"] = inbound_creation
        if template_id is not unset:
            kwargs["template_id"] = template_id
        super().__init__(kwargs)
