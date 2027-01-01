# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.issues_search_request_data_attributes_order_by import (
        IssuesSearchRequestDataAttributesOrderBy,
    )
    from datadog_api_client.v2.model.issues_search_request_data_attributes_persona import (
        IssuesSearchRequestDataAttributesPersona,
    )
    from datadog_api_client.v2.model.issue_state import IssueState
    from datadog_api_client.v2.model.issues_search_request_data_attributes_track import (
        IssuesSearchRequestDataAttributesTrack,
    )


class IssuesSearchRequestDataAttributes(ModelNormal):
    validations = {
        "assignee_ids": {
            "max_items": 50,
        },
        "states": {
            "max_items": 20,
        },
        "team_ids": {
            "max_items": 50,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.issues_search_request_data_attributes_order_by import (
            IssuesSearchRequestDataAttributesOrderBy,
        )
        from datadog_api_client.v2.model.issues_search_request_data_attributes_persona import (
            IssuesSearchRequestDataAttributesPersona,
        )
        from datadog_api_client.v2.model.issue_state import IssueState
        from datadog_api_client.v2.model.issues_search_request_data_attributes_track import (
            IssuesSearchRequestDataAttributesTrack,
        )

        return {
            "assignee_ids": ([UUID],),
            "_from": (int,),
            "order_by": (IssuesSearchRequestDataAttributesOrderBy,),
            "persona": (IssuesSearchRequestDataAttributesPersona,),
            "query": (str,),
            "states": ([IssueState],),
            "team_ids": ([UUID],),
            "to": (int,),
            "track": (IssuesSearchRequestDataAttributesTrack,),
        }

    attribute_map = {
        "assignee_ids": "assignee_ids",
        "_from": "from",
        "order_by": "order_by",
        "persona": "persona",
        "query": "query",
        "states": "states",
        "team_ids": "team_ids",
        "to": "to",
        "track": "track",
    }

    def __init__(
        self_,
        _from: int,
        query: str,
        to: int,
        assignee_ids: Union[List[UUID], UnsetType] = unset,
        order_by: Union[IssuesSearchRequestDataAttributesOrderBy, UnsetType] = unset,
        persona: Union[IssuesSearchRequestDataAttributesPersona, UnsetType] = unset,
        states: Union[List[IssueState], UnsetType] = unset,
        team_ids: Union[List[UUID], UnsetType] = unset,
        track: Union[IssuesSearchRequestDataAttributesTrack, UnsetType] = unset,
        **kwargs,
    ):
        """
        Object describing a search issue request.

        :param assignee_ids: Filter issues by assignee IDs. Multiple values are combined with OR logic.
        :type assignee_ids: [UUID], optional

        :param _from: Start date (inclusive) of the query in milliseconds since the Unix epoch.
        :type _from: int

        :param order_by: The attribute to sort the search results by, in descending order. Defaults to ``TOTAL_COUNT``.
            ``IMPACTED_ACCOUNTS`` and ``IMPACTED_USERS`` sort by the number of distinct ``account.id`` or ``usr.id`` values in the
            issue's errors over the time range.
        :type order_by: IssuesSearchRequestDataAttributesOrderBy, optional

        :param persona: Type of application to search errors from: ``BROWSER`` , ``MOBILE`` , ``BACKEND`` , ``AGENT`` for Agent Observability,
            or ``ALL``. Unlike ``track`` , ``persona`` also matches errors sent directly to Error Tracking.
            Specify ``track`` or ``persona``. If you specify both, the search uses ``track``.
        :type persona: IssuesSearchRequestDataAttributesPersona, optional

        :param query: Search query following the event search syntax.
        :type query: str

        :param states: States to filter issues by. The search returns issues in any of the listed states, and in all states
            if you omit this field.
        :type states: [IssueState], optional

        :param team_ids: Filter issues by team IDs. Multiple values are combined with OR logic.
        :type team_ids: [UUID], optional

        :param to: End date (exclusive) of the query in milliseconds since the Unix epoch.
        :type to: int

        :param track: Track of the events to query. Either ``track`` or ``persona`` must be specified.
            If both are specified, ``persona`` is ignored.
        :type track: IssuesSearchRequestDataAttributesTrack, optional
        """
        if assignee_ids is not unset:
            kwargs["assignee_ids"] = assignee_ids
        if order_by is not unset:
            kwargs["order_by"] = order_by
        if persona is not unset:
            kwargs["persona"] = persona
        if states is not unset:
            kwargs["states"] = states
        if team_ids is not unset:
            kwargs["team_ids"] = team_ids
        if track is not unset:
            kwargs["track"] = track
        super().__init__(kwargs)

        self_._from = _from
        self_.query = query
        self_.to = to
