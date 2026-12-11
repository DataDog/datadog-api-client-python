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
    from datadog_api_client_product_analytics.v2.model.query_event_filtered_users_request_data import (
        QueryEventFilteredUsersRequestData,
    )


class QueryEventFilteredUsersRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_product_analytics.v2.model.query_event_filtered_users_request_data import (
            QueryEventFilteredUsersRequestData,
        )

        return {
            "data": (QueryEventFilteredUsersRequestData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: Union[QueryEventFilteredUsersRequestData, UnsetType] = unset, **kwargs):
        """
        Request body for querying users filtered by user properties combined with event platform activity.

        :param data: The data object containing the resource type and attributes for querying event-filtered users.
        :type data: QueryEventFilteredUsersRequestData, optional
        """
        if data is not unset:
            kwargs["data"] = data
        super().__init__(kwargs)
