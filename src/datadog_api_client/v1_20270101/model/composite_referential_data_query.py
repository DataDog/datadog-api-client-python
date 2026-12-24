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
    from datadog_api_client.v1_20270101.model.list_column import ListColumn
    from datadog_api_client.v1_20270101.model.composite_referential_data_query_compute_item import (
        CompositeReferentialDataQueryComputeItem,
    )
    from datadog_api_client.v1_20270101.model.composite_referential_data_query_data_source import (
        CompositeReferentialDataQueryDataSource,
    )


class CompositeReferentialDataQuery(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.list_column import ListColumn
        from datadog_api_client.v1_20270101.model.composite_referential_data_query_compute_item import (
            CompositeReferentialDataQueryComputeItem,
        )
        from datadog_api_client.v1_20270101.model.composite_referential_data_query_data_source import (
            CompositeReferentialDataQueryDataSource,
        )

        return {
            "columns": ([ListColumn],),
            "compute": ([CompositeReferentialDataQueryComputeItem],),
            "data_source": (CompositeReferentialDataQueryDataSource,),
            "group_by": ([str],),
            "name": (str,),
            "query_filter": (str,),
            "table_name": (str,),
        }

    attribute_map = {
        "columns": "columns",
        "compute": "compute",
        "data_source": "data_source",
        "group_by": "group_by",
        "name": "name",
        "query_filter": "query_filter",
        "table_name": "table_name",
    }

    def __init__(
        self_,
        data_source: CompositeReferentialDataQueryDataSource,
        name: str,
        table_name: str,
        columns: Union[List[ListColumn], UnsetType] = unset,
        compute: Union[List[CompositeReferentialDataQueryComputeItem], UnsetType] = unset,
        group_by: Union[List[str], UnsetType] = unset,
        query_filter: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Query a reference table for rows with optional aggregation.

        :param columns: columns to select from the table. The default when nothing is specified is 'SELECT *'
        :type columns: [ListColumn], optional

        :param compute: Aggregation computation configuration.
        :type compute: [CompositeReferentialDataQueryComputeItem], optional

        :param data_source: Data source for the query.
        :type data_source: CompositeReferentialDataQueryDataSource

        :param group_by: Grouping rules for aggregating results.
        :type group_by: [str], optional

        :param name: Name for this query when used in formulas
        :type name: str

        :param query_filter: A query string used to filter the table to a subset of its rows.
            This string would use the events-platform search grammar and the filter semantics would match that of the events filter system.
        :type query_filter: str, optional

        :param table_name: Table name.
        :type table_name: str
        """
        if columns is not unset:
            kwargs["columns"] = columns
        if compute is not unset:
            kwargs["compute"] = compute
        if group_by is not unset:
            kwargs["group_by"] = group_by
        if query_filter is not unset:
            kwargs["query_filter"] = query_filter
        super().__init__(kwargs)

        self_.data_source = data_source
        self_.name = name
        self_.table_name = table_name
