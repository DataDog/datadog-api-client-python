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
    from datadog_api_client_product_analytics.v2.model.query_event_filtered_users_request_data_attributes import (
        QueryEventFilteredUsersRequestDataAttributes,
    )
    from datadog_api_client_product_analytics.v2.model.query_event_filtered_users_request_data_type import (
        QueryEventFilteredUsersRequestDataType,
    )


class QueryEventFilteredUsersRequestData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_product_analytics.v2.model.query_event_filtered_users_request_data_attributes import (
            QueryEventFilteredUsersRequestDataAttributes,
        )
        from datadog_api_client_product_analytics.v2.model.query_event_filtered_users_request_data_type import (
            QueryEventFilteredUsersRequestDataType,
        )

        return {
            "attributes": (QueryEventFilteredUsersRequestDataAttributes,),
            "id": (str,),
            "type": (QueryEventFilteredUsersRequestDataType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        type: QueryEventFilteredUsersRequestDataType,
        attributes: Union[QueryEventFilteredUsersRequestDataAttributes, UnsetType] = unset,
        id: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        The data object containing the resource type and attributes for querying event-filtered users.

        :param attributes: Attributes for filtering users by both user properties and event platform activity.
        :type attributes: QueryEventFilteredUsersRequestDataAttributes, optional

        :param id: Unique identifier for the query event filtered users request resource.
        :type id: str, optional

        :param type: Query event filtered users request resource type.
        :type type: QueryEventFilteredUsersRequestDataType
        """
        if attributes is not unset:
            kwargs["attributes"] = attributes
        if id is not unset:
            kwargs["id"] = id
        super().__init__(kwargs)

        self_.type = type
