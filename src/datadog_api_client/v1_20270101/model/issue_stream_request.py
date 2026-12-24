# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v1_20270101.model.issue_stream_column import IssueStreamColumn
    from datadog_api_client.v1_20270101.model.issue_stream_query import IssueStreamQuery
    from datadog_api_client.v1_20270101.model.list_stream_response_format import ListStreamResponseFormat


class IssueStreamRequest(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.issue_stream_column import IssueStreamColumn
        from datadog_api_client.v1_20270101.model.issue_stream_query import IssueStreamQuery
        from datadog_api_client.v1_20270101.model.list_stream_response_format import ListStreamResponseFormat

        return {
            "columns": ([IssueStreamColumn],),
            "query": (IssueStreamQuery,),
            "response_format": (ListStreamResponseFormat,),
        }

    attribute_map = {
        "columns": "columns",
        "query": "query",
        "response_format": "response_format",
    }

    def __init__(
        self_,
        columns: List[IssueStreamColumn],
        query: IssueStreamQuery,
        response_format: ListStreamResponseFormat,
        **kwargs,
    ):
        """
        List stream widget request for Error Tracking issues.

        :param columns: Columns to display.
        :type columns: [IssueStreamColumn]

        :param query: List stream query for Error Tracking issues.
        :type query: IssueStreamQuery

        :param response_format: Event list response format discriminator.
        :type response_format: ListStreamResponseFormat
        """
        super().__init__(kwargs)

        self_.columns = columns
        self_.query = query
        self_.response_format = response_format
