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
    from datadog_api_client_dashboards.v2.model.secure_embed_create_request_attributes import (
        SecureEmbedCreateRequestAttributes,
    )
    from datadog_api_client_dashboards.v2.model.secure_embed_request_type import SecureEmbedRequestType


class SecureEmbedCreateRequestData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_dashboards.v2.model.secure_embed_create_request_attributes import (
            SecureEmbedCreateRequestAttributes,
        )
        from datadog_api_client_dashboards.v2.model.secure_embed_request_type import SecureEmbedRequestType

        return {
            "attributes": (SecureEmbedCreateRequestAttributes,),
            "type": (SecureEmbedRequestType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(self_, attributes: SecureEmbedCreateRequestAttributes, type: SecureEmbedRequestType, **kwargs):
        """
        Data object for creating a secure embed.

        :param attributes: Attributes for creating a secure embed shared dashboard.
        :type attributes: SecureEmbedCreateRequestAttributes

        :param type: Resource type for secure embed create requests.
        :type type: SecureEmbedRequestType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
