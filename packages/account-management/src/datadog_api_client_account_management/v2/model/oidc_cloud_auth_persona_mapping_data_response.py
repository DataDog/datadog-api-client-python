# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client_account_management.v2.model.oidc_cloud_auth_persona_mapping_attributes_response import (
        OIDCCloudAuthPersonaMappingAttributesResponse,
    )
    from datadog_api_client_account_management.v2.model.oidc_cloud_auth_persona_mapping_type import (
        OIDCCloudAuthPersonaMappingType,
    )


class OIDCCloudAuthPersonaMappingDataResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_account_management.v2.model.oidc_cloud_auth_persona_mapping_attributes_response import (
            OIDCCloudAuthPersonaMappingAttributesResponse,
        )
        from datadog_api_client_account_management.v2.model.oidc_cloud_auth_persona_mapping_type import (
            OIDCCloudAuthPersonaMappingType,
        )

        return {
            "attributes": (OIDCCloudAuthPersonaMappingAttributesResponse,),
            "id": (UUID,),
            "type": (OIDCCloudAuthPersonaMappingType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: OIDCCloudAuthPersonaMappingAttributesResponse,
        id: UUID,
        type: OIDCCloudAuthPersonaMappingType,
        **kwargs,
    ):
        """
        Custom OIDC persona mapping resource.

        :param attributes: Stored Custom OIDC persona mapping attributes.
        :type attributes: OIDCCloudAuthPersonaMappingAttributesResponse

        :param id: Unique resource identifier.
        :type id: UUID

        :param type: Resource type returned by the existing Custom OIDC persona mapping API.
        :type type: OIDCCloudAuthPersonaMappingType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
