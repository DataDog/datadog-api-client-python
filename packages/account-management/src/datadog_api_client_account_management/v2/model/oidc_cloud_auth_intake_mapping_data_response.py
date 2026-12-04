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
    from datadog_api_client_account_management.v2.model.oidc_cloud_auth_intake_mapping_attributes_response import (
        OIDCCloudAuthIntakeMappingAttributesResponse,
    )
    from datadog_api_client_account_management.v2.model.oidc_cloud_auth_intake_mapping_type import (
        OIDCCloudAuthIntakeMappingType,
    )


class OIDCCloudAuthIntakeMappingDataResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_account_management.v2.model.oidc_cloud_auth_intake_mapping_attributes_response import (
            OIDCCloudAuthIntakeMappingAttributesResponse,
        )
        from datadog_api_client_account_management.v2.model.oidc_cloud_auth_intake_mapping_type import (
            OIDCCloudAuthIntakeMappingType,
        )

        return {
            "attributes": (OIDCCloudAuthIntakeMappingAttributesResponse,),
            "id": (UUID,),
            "type": (OIDCCloudAuthIntakeMappingType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: OIDCCloudAuthIntakeMappingAttributesResponse,
        id: UUID,
        type: OIDCCloudAuthIntakeMappingType,
        **kwargs,
    ):
        """
        Custom OIDC intake mapping resource.

        :param attributes: Stored Custom OIDC intake mapping attributes.
        :type attributes: OIDCCloudAuthIntakeMappingAttributesResponse

        :param id: Unique resource identifier.
        :type id: UUID

        :param type: Resource type for a Custom OIDC intake mapping.
        :type type: OIDCCloudAuthIntakeMappingType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
