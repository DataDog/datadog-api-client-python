# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_integrations.v2.model.google_chat_update_organization_handle_request_attributes import (
        GoogleChatUpdateOrganizationHandleRequestAttributes,
    )


class GoogleChatUpdateOrganizationHandleRequestData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_integrations.v2.model.google_chat_update_organization_handle_request_attributes import (
            GoogleChatUpdateOrganizationHandleRequestAttributes,
        )

        return {
            "attributes": (GoogleChatUpdateOrganizationHandleRequestAttributes,),
        }

    attribute_map = {
        "attributes": "attributes",
    }

    def __init__(self_, attributes: GoogleChatUpdateOrganizationHandleRequestAttributes, **kwargs):
        """
        Organization handle data for an update request.

        :param attributes: Organization handle attributes for an update request.
        :type attributes: GoogleChatUpdateOrganizationHandleRequestAttributes
        """
        super().__init__(kwargs)

        self_.attributes = attributes
