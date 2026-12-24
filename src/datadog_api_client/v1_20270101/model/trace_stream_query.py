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
    from datadog_api_client.v1_20270101.model.events_context import EventsContext
    from datadog_api_client.v1_20270101.model.trace_stream_query_data_source import TraceStreamQueryDataSource
    from datadog_api_client.v1_20270101.model.formula_semantic_mode import FormulaSemanticMode
    from datadog_api_client.v1_20270101.model.list_stream_sort import ListStreamSort
    from datadog_api_client.v1_20270101.model.storage_type import StorageType


class TraceStreamQuery(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.events_context import EventsContext
        from datadog_api_client.v1_20270101.model.trace_stream_query_data_source import TraceStreamQueryDataSource
        from datadog_api_client.v1_20270101.model.formula_semantic_mode import FormulaSemanticMode
        from datadog_api_client.v1_20270101.model.list_stream_sort import ListStreamSort
        from datadog_api_client.v1_20270101.model.storage_type import StorageType

        return {
            "context": (EventsContext,),
            "cross_org_uuids": ([str],),
            "data_source": (TraceStreamQueryDataSource,),
            "indexes": ([str],),
            "query_snapshot": (bool,),
            "query_string": (str,),
            "semantic_mode": (FormulaSemanticMode,),
            "sort": (ListStreamSort,),
            "storage": (StorageType,),
        }

    attribute_map = {
        "context": "context",
        "cross_org_uuids": "cross_org_uuids",
        "data_source": "data_source",
        "indexes": "indexes",
        "query_snapshot": "query_snapshot",
        "query_string": "query_string",
        "semantic_mode": "semantic_mode",
        "sort": "sort",
        "storage": "storage",
    }

    def __init__(
        self_,
        data_source: TraceStreamQueryDataSource,
        query_string: str,
        context: Union[EventsContext, UnsetType] = unset,
        cross_org_uuids: Union[List[str], UnsetType] = unset,
        indexes: Union[List[str], UnsetType] = unset,
        query_snapshot: Union[bool, UnsetType] = unset,
        semantic_mode: Union[FormulaSemanticMode, UnsetType] = unset,
        sort: Union[ListStreamSort, UnsetType] = unset,
        storage: Union[StorageType, UnsetType] = unset,
        **kwargs,
    ):
        """
        Trace Stream Query.

        :param context: Used to support view-in-context on the events stream
        :type context: EventsContext, optional

        :param cross_org_uuids: Source organization UUIDs for cross-organization queries.
        :type cross_org_uuids: [str], optional

        :param data_source: Data source for the query.
        :type data_source: TraceStreamQueryDataSource

        :param indexes: List of indexes to query.
        :type indexes: [str], optional

        :param query_snapshot: When true, the query rewriter also queries snapshot data alongside live data.
        :type query_snapshot: bool, optional

        :param query_string: Query string used to filter results.
        :type query_string: str

        :param semantic_mode: Semantic mode for metrics queries.

            * ``native`` : Only include data matching the metric name specified in the query.
            * ``combined`` : Include data for the named metric as well as equivalent metrics from other naming schemes (such as OpenTelemetry).
        :type semantic_mode: FormulaSemanticMode, optional

        :param sort: List Stream Sort.
        :type sort: ListStreamSort, optional

        :param storage: Storage Type.
        :type storage: StorageType, optional
        """
        if context is not unset:
            kwargs["context"] = context
        if cross_org_uuids is not unset:
            kwargs["cross_org_uuids"] = cross_org_uuids
        if indexes is not unset:
            kwargs["indexes"] = indexes
        if query_snapshot is not unset:
            kwargs["query_snapshot"] = query_snapshot
        if semantic_mode is not unset:
            kwargs["semantic_mode"] = semantic_mode
        if sort is not unset:
            kwargs["sort"] = sort
        if storage is not unset:
            kwargs["storage"] = storage
        super().__init__(kwargs)

        self_.data_source = data_source
        self_.query_string = query_string
