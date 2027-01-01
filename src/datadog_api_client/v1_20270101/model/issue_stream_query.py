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
)


if TYPE_CHECKING:
    from datadog_api_client.v1_20270101.model.issue_stream_data_source import IssueStreamDataSource
    from datadog_api_client.v1_20270101.model.issue_stream_persona import IssueStreamPersona
    from datadog_api_client.v1_20270101.model.issue_stream_sort import IssueStreamSort
    from datadog_api_client.v1_20270101.model.issue_stream_state import IssueStreamState


class IssueStreamQuery(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.issue_stream_data_source import IssueStreamDataSource
        from datadog_api_client.v1_20270101.model.issue_stream_persona import IssueStreamPersona
        from datadog_api_client.v1_20270101.model.issue_stream_sort import IssueStreamSort
        from datadog_api_client.v1_20270101.model.issue_stream_state import IssueStreamState

        return {
            "assignee_uuids": ([str],),
            "code_gen_fix_states": ([str],),
            "cross_org_uuids": ([str],),
            "data_source": (IssueStreamDataSource,),
            "indexes": ([str],),
            "muted": (bool,),
            "persona": (IssueStreamPersona,),
            "query_string": (str,),
            "sort": (IssueStreamSort,),
            "states": ([IssueStreamState],),
            "suspected_causes": ([str],),
            "team_handles": ([str],),
        }

    attribute_map = {
        "assignee_uuids": "assignee_uuids",
        "code_gen_fix_states": "code_gen_fix_states",
        "cross_org_uuids": "cross_org_uuids",
        "data_source": "data_source",
        "indexes": "indexes",
        "muted": "muted",
        "persona": "persona",
        "query_string": "query_string",
        "sort": "sort",
        "states": "states",
        "suspected_causes": "suspected_causes",
        "team_handles": "team_handles",
    }

    def __init__(
        self_,
        data_source: IssueStreamDataSource,
        query_string: str,
        assignee_uuids: Union[List[str], UnsetType] = unset,
        code_gen_fix_states: Union[List[str], UnsetType] = unset,
        cross_org_uuids: Union[List[str], UnsetType] = unset,
        indexes: Union[List[str], UnsetType] = unset,
        muted: Union[bool, UnsetType] = unset,
        persona: Union[IssueStreamPersona, UnsetType] = unset,
        sort: Union[IssueStreamSort, UnsetType] = unset,
        states: Union[List[IssueStreamState], UnsetType] = unset,
        suspected_causes: Union[List[str], UnsetType] = unset,
        team_handles: Union[List[str], UnsetType] = unset,
        **kwargs,
    ):
        """
        List stream query for Error Tracking issues.

        :param assignee_uuids: Assignee uuids.
        :type assignee_uuids: [str], optional

        :param code_gen_fix_states: Code gen fix states.
        :type code_gen_fix_states: [str], optional

        :param cross_org_uuids: Source organization UUIDs for cross-organization queries.
        :type cross_org_uuids: [str], optional

        :param data_source: Data source for Error Tracking issue stream queries.
        :type data_source: IssueStreamDataSource

        :param indexes: List of indexes to query.
        :type indexes: [str], optional

        :param muted: Muted.
        :type muted: bool, optional

        :param persona: Issues search persona filter.
            While we unified the issues search by returning issues regardless of track,
            We should still be able to serve each individual persona with the Data they understand
            eg. by applying browser, widget renders only issues related to/from browser.
        :type persona: IssueStreamPersona, optional

        :param query_string: Query string used to filter results.
        :type query_string: str

        :param sort: Issue Stream Sort.
        :type sort: IssueStreamSort, optional

        :param states: States.
        :type states: [IssueStreamState], optional

        :param suspected_causes: Suspected causes.
        :type suspected_causes: [str], optional

        :param team_handles: Team handles.
        :type team_handles: [str], optional
        """
        if assignee_uuids is not unset:
            kwargs["assignee_uuids"] = assignee_uuids
        if code_gen_fix_states is not unset:
            kwargs["code_gen_fix_states"] = code_gen_fix_states
        if cross_org_uuids is not unset:
            kwargs["cross_org_uuids"] = cross_org_uuids
        if indexes is not unset:
            kwargs["indexes"] = indexes
        if muted is not unset:
            kwargs["muted"] = muted
        if persona is not unset:
            kwargs["persona"] = persona
        if sort is not unset:
            kwargs["sort"] = sort
        if states is not unset:
            kwargs["states"] = states
        if suspected_causes is not unset:
            kwargs["suspected_causes"] = suspected_causes
        if team_handles is not unset:
            kwargs["team_handles"] = team_handles
        super().__init__(kwargs)

        self_.data_source = data_source
        self_.query_string = query_string
