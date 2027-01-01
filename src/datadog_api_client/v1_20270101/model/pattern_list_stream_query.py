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
    from datadog_api_client.v1_20270101.model.events_calculated_field import EventsCalculatedField
    from datadog_api_client.v1_20270101.model.pattern_list_stream_data_source import PatternListStreamDataSource
    from datadog_api_client.v1_20270101.model.event_pattern_group_by import EventPatternGroupBy
    from datadog_api_client.v1_20270101.model.list_stream_sort import ListStreamSort


class PatternListStreamQuery(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.events_calculated_field import EventsCalculatedField
        from datadog_api_client.v1_20270101.model.pattern_list_stream_data_source import PatternListStreamDataSource
        from datadog_api_client.v1_20270101.model.event_pattern_group_by import EventPatternGroupBy
        from datadog_api_client.v1_20270101.model.list_stream_sort import ListStreamSort

        return {
            "calculated_fields": ([EventsCalculatedField],),
            "clustering_pattern_field_path": (str,),
            "cross_org_uuids": ([str],),
            "data_source": (PatternListStreamDataSource,),
            "group_by": ([EventPatternGroupBy],),
            "indexes": ([str],),
            "query_string": (str,),
            "sort": (ListStreamSort,),
        }

    attribute_map = {
        "calculated_fields": "calculated_fields",
        "clustering_pattern_field_path": "clustering_pattern_field_path",
        "cross_org_uuids": "cross_org_uuids",
        "data_source": "data_source",
        "group_by": "group_by",
        "indexes": "indexes",
        "query_string": "query_string",
        "sort": "sort",
    }

    def __init__(
        self_,
        data_source: PatternListStreamDataSource,
        query_string: str,
        calculated_fields: Union[List[EventsCalculatedField], UnsetType] = unset,
        clustering_pattern_field_path: Union[str, UnsetType] = unset,
        cross_org_uuids: Union[List[str], UnsetType] = unset,
        group_by: Union[List[EventPatternGroupBy], UnsetType] = unset,
        indexes: Union[List[str], UnsetType] = unset,
        sort: Union[ListStreamSort, UnsetType] = unset,
        **kwargs,
    ):
        """
        Query type for the events pattern list query — mirrors LogsPatternStreamQuery but routes to the events track

        :param calculated_fields: Optional computed fields derived from raw event attributes, evaluated at query time
        :type calculated_fields: [EventsCalculatedField], optional

        :param clustering_pattern_field_path: Determines the value to cluster events into patterns on. Default value is 'message' but this field can be any attribute of an event
        :type clustering_pattern_field_path: str, optional

        :param cross_org_uuids: Source organization UUIDs for cross-organization queries.
        :type cross_org_uuids: [str], optional

        :param data_source: Data source for pattern-clustered list stream queries.
        :type data_source: PatternListStreamDataSource

        :param group_by: Facet fields to group pattern results by, producing one row per unique facet combination
        :type group_by: [EventPatternGroupBy], optional

        :param indexes: List of indexes to query.
        :type indexes: [str], optional

        :param query_string: Query string used to filter results.
        :type query_string: str

        :param sort: List Stream Sort.
        :type sort: ListStreamSort, optional
        """
        if calculated_fields is not unset:
            kwargs["calculated_fields"] = calculated_fields
        if clustering_pattern_field_path is not unset:
            kwargs["clustering_pattern_field_path"] = clustering_pattern_field_path
        if cross_org_uuids is not unset:
            kwargs["cross_org_uuids"] = cross_org_uuids
        if group_by is not unset:
            kwargs["group_by"] = group_by
        if indexes is not unset:
            kwargs["indexes"] = indexes
        if sort is not unset:
            kwargs["sort"] = sort
        super().__init__(kwargs)

        self_.data_source = data_source
        self_.query_string = query_string
