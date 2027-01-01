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
    from datadog_api_client.v1_20270101.model.issue_stream_column_name import IssueStreamColumnName
    from datadog_api_client.v1_20270101.model.list_stream_column_width import ListStreamColumnWidth


class IssueStreamColumn(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.issue_stream_column_name import IssueStreamColumnName
        from datadog_api_client.v1_20270101.model.list_stream_column_width import ListStreamColumnWidth

        return {
            "alias": (str,),
            "field": (IssueStreamColumnName,),
            "width": (ListStreamColumnWidth,),
        }

    attribute_map = {
        "alias": "alias",
        "field": "field",
        "width": "width",
    }

    def __init__(
        self_,
        field: IssueStreamColumnName,
        width: Union[ListStreamColumnWidth, float, str],
        alias: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Issue Stream Column.

        :param alias: Optional human-readable display alias.
        :type alias: str, optional

        :param field: Issue Stream Column Name.
        :type field: IssueStreamColumnName

        :param width: Column width configuration for list stream widgets.
        :type width: ListStreamColumnWidth
        """
        if alias is not unset:
            kwargs["alias"] = alias
        super().__init__(kwargs)

        self_.field = field
        self_.width = width
