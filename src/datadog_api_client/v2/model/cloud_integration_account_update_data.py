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
    from datadog_api_client.v2.model.cloud_integration_account_update_attributes import (
        CloudIntegrationAccountUpdateAttributes,
    )
    from datadog_api_client.v2.model.cloud_integration_account_type import CloudIntegrationAccountType


class CloudIntegrationAccountUpdateData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.cloud_integration_account_update_attributes import (
            CloudIntegrationAccountUpdateAttributes,
        )
        from datadog_api_client.v2.model.cloud_integration_account_type import CloudIntegrationAccountType

        return {
            "attributes": (CloudIntegrationAccountUpdateAttributes,),
            "id": (str,),
            "type": (CloudIntegrationAccountType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        type: CloudIntegrationAccountType,
        attributes: Union[CloudIntegrationAccountUpdateAttributes, UnsetType] = unset,
        id: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Data envelope for updating a cloud integration account.

        :param attributes: Writable attributes used to update a cloud integration account. Only the attributes provided are changed.
        :type attributes: CloudIntegrationAccountUpdateAttributes, optional

        :param id: Unique identifier of the cloud integration account to update.
        :type id: str, optional

        :param type: The type of the cloud integration account resource. Always ``account``.
        :type type: CloudIntegrationAccountType
        """
        if attributes is not unset:
            kwargs["attributes"] = attributes
        if id is not unset:
            kwargs["id"] = id
        super().__init__(kwargs)

        self_.type = type
