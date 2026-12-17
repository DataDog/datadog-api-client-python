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
    from datadog_api_client.v2.model.cloud_integration_account_response_attributes import (
        CloudIntegrationAccountResponseAttributes,
    )
    from datadog_api_client.v2.model.cloud_integration_account_type import CloudIntegrationAccountType


class CloudIntegrationAccountResponseData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.cloud_integration_account_response_attributes import (
            CloudIntegrationAccountResponseAttributes,
        )
        from datadog_api_client.v2.model.cloud_integration_account_type import CloudIntegrationAccountType

        return {
            "attributes": (CloudIntegrationAccountResponseAttributes,),
            "id": (str,),
            "type": (CloudIntegrationAccountType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }
    read_only_vars = {
        "id",
    }

    def __init__(
        self_,
        attributes: CloudIntegrationAccountResponseAttributes,
        id: str,
        type: CloudIntegrationAccountType,
        **kwargs,
    ):
        """
        Data envelope of a cloud integration account, including server-assigned identity.

        :param attributes: Attributes of a cloud integration account returned in responses. Secrets are never returned.
        :type attributes: CloudIntegrationAccountResponseAttributes

        :param id: Server-generated unique identifier of the cloud integration account.
        :type id: str

        :param type: The type of the cloud integration account resource. Always ``account``.
        :type type: CloudIntegrationAccountType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
