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
    from datadog_api_client.v1_20270101.model.audience_filters import AudienceFilters
    from datadog_api_client.v1_20270101.model.rum_source_sankey_query_data_source import RumSourceSankeyQueryDataSource
    from datadog_api_client.v1_20270101.model.rum_source_sankey_query_join_keys import RumSourceSankeyQueryJoinKeys
    from datadog_api_client.v1_20270101.model.rum_source_sankey_query_mode import RumSourceSankeyQueryMode
    from datadog_api_client.v1_20270101.model.occurrence_filter import OccurrenceFilter
    from datadog_api_client.v1_20270101.model.rum_source_sankey_query_sampling import RumSourceSankeyQuerySampling


class RumSourceSankeyQuery(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.audience_filters import AudienceFilters
        from datadog_api_client.v1_20270101.model.rum_source_sankey_query_data_source import (
            RumSourceSankeyQueryDataSource,
        )
        from datadog_api_client.v1_20270101.model.rum_source_sankey_query_join_keys import RumSourceSankeyQueryJoinKeys
        from datadog_api_client.v1_20270101.model.rum_source_sankey_query_mode import RumSourceSankeyQueryMode
        from datadog_api_client.v1_20270101.model.occurrence_filter import OccurrenceFilter
        from datadog_api_client.v1_20270101.model.rum_source_sankey_query_sampling import RumSourceSankeyQuerySampling

        return {
            "audience_filters": (AudienceFilters,),
            "data_source": (RumSourceSankeyQueryDataSource,),
            "entries_per_step": (float,),
            "event_filter": (str,),
            "join_keys": (RumSourceSankeyQueryJoinKeys,),
            "mode": (RumSourceSankeyQueryMode,),
            "number_of_steps": (float,),
            "occurrences": (OccurrenceFilter,),
            "query_string": (str,),
            "sampling": (RumSourceSankeyQuerySampling,),
            "source": (str,),
            "subquery_id": (str,),
        }

    attribute_map = {
        "audience_filters": "audience_filters",
        "data_source": "data_source",
        "entries_per_step": "entries_per_step",
        "event_filter": "event_filter",
        "join_keys": "join_keys",
        "mode": "mode",
        "number_of_steps": "number_of_steps",
        "occurrences": "occurrences",
        "query_string": "query_string",
        "sampling": "sampling",
        "source": "source",
        "subquery_id": "subquery_id",
    }

    def __init__(
        self_,
        data_source: RumSourceSankeyQueryDataSource,
        mode: RumSourceSankeyQueryMode,
        query_string: str,
        source: str,
        audience_filters: Union[AudienceFilters, UnsetType] = unset,
        entries_per_step: Union[float, UnsetType] = unset,
        event_filter: Union[str, UnsetType] = unset,
        join_keys: Union[RumSourceSankeyQueryJoinKeys, UnsetType] = unset,
        number_of_steps: Union[float, UnsetType] = unset,
        occurrences: Union[OccurrenceFilter, UnsetType] = unset,
        sampling: Union[RumSourceSankeyQuerySampling, UnsetType] = unset,
        subquery_id: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        When only the source is set, we can customize the number of steps of the sankey.

        :param audience_filters: Audience Filters.
        :type audience_filters: AudienceFilters, optional

        :param data_source: Data source for the query.
        :type data_source: RumSourceSankeyQueryDataSource

        :param entries_per_step: Entries per step.
        :type entries_per_step: float, optional

        :param event_filter: Event filter.
        :type event_filter: str, optional

        :param join_keys: Rum Source Sankey Query Join Keys.
        :type join_keys: RumSourceSankeyQueryJoinKeys, optional

        :param mode: Display or operating mode.
        :type mode: RumSourceSankeyQueryMode

        :param number_of_steps: Maximum number of steps after the source. Default is 5 in the backend.
        :type number_of_steps: float, optional

        :param occurrences: Occurrence Filter.
        :type occurrences: OccurrenceFilter, optional

        :param query_string: Query string used to filter results.
        :type query_string: str

        :param sampling: Rum Source Sankey Query Sampling.
        :type sampling: RumSourceSankeyQuerySampling, optional

        :param source: Determines the start of the sankey
        :type source: str

        :param subquery_id: Subquery id.
        :type subquery_id: str, optional
        """
        if audience_filters is not unset:
            kwargs["audience_filters"] = audience_filters
        if entries_per_step is not unset:
            kwargs["entries_per_step"] = entries_per_step
        if event_filter is not unset:
            kwargs["event_filter"] = event_filter
        if join_keys is not unset:
            kwargs["join_keys"] = join_keys
        if number_of_steps is not unset:
            kwargs["number_of_steps"] = number_of_steps
        if occurrences is not unset:
            kwargs["occurrences"] = occurrences
        if sampling is not unset:
            kwargs["sampling"] = sampling
        if subquery_id is not unset:
            kwargs["subquery_id"] = subquery_id
        super().__init__(kwargs)

        self_.data_source = data_source
        self_.mode = mode
        self_.query_string = query_string
        self_.source = source
