# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_product_analytics.v2.model.query_event_filtered_users_request_data_attributes_event_query import (
        QueryEventFilteredUsersRequestDataAttributesEventQuery,
    )


class QueryEventFilteredUsersRequestDataAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_product_analytics.v2.model.query_event_filtered_users_request_data_attributes_event_query import (
            QueryEventFilteredUsersRequestDataAttributesEventQuery,
        )

        return {
            "event_query": (QueryEventFilteredUsersRequestDataAttributesEventQuery,),
            "include_row_count": (bool,),
            "limit": (int,),
            "query": (str,),
            "select_columns": ([str],),
        }

    attribute_map = {
        "event_query": "event_query",
        "include_row_count": "include_row_count",
        "limit": "limit",
        "query": "query",
        "select_columns": "select_columns",
    }

    def __init__(
        self_,
        event_query: Union[QueryEventFilteredUsersRequestDataAttributesEventQuery, UnsetType] = unset,
        include_row_count: Union[bool, UnsetType] = unset,
        limit: Union[int, UnsetType] = unset,
        query: Union[str, UnsetType] = unset,
        select_columns: Union[List[str], UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes for filtering users by both user properties and event platform activity.

        :param event_query: Event platform query used to filter users based on their event activity within a specified time window.
        :type event_query: QueryEventFilteredUsersRequestDataAttributesEventQuery, optional

        :param include_row_count: Whether to include the total count of matching users in the response.
        :type include_row_count: bool, optional

        :param limit: Maximum number of user records to return in the response.
        :type limit: int, optional

        :param query: Filter expression on user profile attributes, such as ``first_country_code:US``.
            It uses the same attribute names as ``select_columns``.
            To filter timestamp attributes such as ``first_seen`` or ``last_seen`` , use Unix timestamps in milliseconds,
            such as ``first_seen:>=1793750400000`` or ``first_seen:[1793750400000 TO 1794355200000]``. You can also use
            offsets in milliseconds relative to now, such as ``first_seen:[-604800000 TO 0]`` for the last 7 days. A range
            needs an upper bound. Date strings such as ``2026-10-26T00:00:00Z`` are not supported because their colons
            break the query syntax.
        :type query: str, optional

        :param select_columns: User profile attribute names to include in the response, such as ``user_id`` , ``user_email`` , ``user_name`` ,
            ``first_seen`` , ``last_seen`` , or ``first_country_code``. These are profile attributes, not event facets or
            computed metrics. An unknown name returns a 400 error. Use the Get mapping endpoint with entity ``users`` to
            list the attributes available in your organization. Omit ``select_columns`` to return every attribute.
        :type select_columns: [str], optional
        """
        if event_query is not unset:
            kwargs["event_query"] = event_query
        if include_row_count is not unset:
            kwargs["include_row_count"] = include_row_count
        if limit is not unset:
            kwargs["limit"] = limit
        if query is not unset:
            kwargs["query"] = query
        if select_columns is not unset:
            kwargs["select_columns"] = select_columns
        super().__init__(kwargs)
