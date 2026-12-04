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
    from datadog_api_client_product_analytics.v2.model.update_connection_request_data_attributes import (
        UpdateConnectionRequestDataAttributes,
    )
    from datadog_api_client_product_analytics.v2.model.update_connection_request_data_type import (
        UpdateConnectionRequestDataType,
    )


class UpdateConnectionRequestData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_product_analytics.v2.model.update_connection_request_data_attributes import (
            UpdateConnectionRequestDataAttributes,
        )
        from datadog_api_client_product_analytics.v2.model.update_connection_request_data_type import (
            UpdateConnectionRequestDataType,
        )

        return {
            "attributes": (UpdateConnectionRequestDataAttributes,),
            "id": (str,),
            "type": (UpdateConnectionRequestDataType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        id: str,
        type: UpdateConnectionRequestDataType,
        attributes: Union[UpdateConnectionRequestDataAttributes, UnsetType] = unset,
        **kwargs,
    ):
        """
        The data object containing the resource identifier and attributes for updating an existing connection.

        :param attributes: Attributes specifying the field modifications to apply to an existing connection.
        :type attributes: UpdateConnectionRequestDataAttributes, optional

        :param id: The unique identifier of the connection to update.
        :type id: str

        :param type: Connection id resource type.
        :type type: UpdateConnectionRequestDataType
        """
        if attributes is not unset:
            kwargs["attributes"] = attributes
        super().__init__(kwargs)

        self_.id = id
        self_.type = type
