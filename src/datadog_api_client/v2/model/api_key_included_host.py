# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.api_key_included_host_attributes import APIKeyIncludedHostAttributes
    from datadog_api_client.v2.model.api_key_included_host_type import APIKeyIncludedHostType


class APIKeyIncludedHost(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.api_key_included_host_attributes import APIKeyIncludedHostAttributes
        from datadog_api_client.v2.model.api_key_included_host_type import APIKeyIncludedHostType

        return {
            "attributes": (APIKeyIncludedHostAttributes,),
            "id": (str,),
            "type": (APIKeyIncludedHostType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(self_, attributes: APIKeyIncludedHostAttributes, id: str, type: APIKeyIncludedHostType, **kwargs):
        """
        Host associated with an API key.

        :param attributes: Attributes of a host associated with an API key.
        :type attributes: APIKeyIncludedHostAttributes

        :param id: ID of the host.
        :type id: str

        :param type: Hosts resource type.
        :type type: APIKeyIncludedHostType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
