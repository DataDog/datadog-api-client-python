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
    from datadog_api_client.v2.model.cloud_integration_schema_attributes import CloudIntegrationSchemaAttributes
    from datadog_api_client.v2.model.cloud_integration_schema_type import CloudIntegrationSchemaType


class CloudIntegrationSchemaResponseData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.cloud_integration_schema_attributes import CloudIntegrationSchemaAttributes
        from datadog_api_client.v2.model.cloud_integration_schema_type import CloudIntegrationSchemaType

        return {
            "attributes": (CloudIntegrationSchemaAttributes,),
            "id": (str,),
            "type": (CloudIntegrationSchemaType,),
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
        self_, attributes: CloudIntegrationSchemaAttributes, id: str, type: CloudIntegrationSchemaType, **kwargs
    ):
        """
        Data envelope of a cloud integration schema.

        :param attributes: Attributes of a cloud integration schema.
        :type attributes: CloudIntegrationSchemaAttributes

        :param id: The integration slug the schema belongs to.
        :type id: str

        :param type: The type of the cloud integration schema resource. Always ``integration-schema``.
        :type type: CloudIntegrationSchemaType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
