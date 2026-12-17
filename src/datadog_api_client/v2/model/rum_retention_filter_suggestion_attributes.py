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
    from datadog_api_client.v2.model.rum_retention_filter_suggestion_category import (
        RUMRetentionFilterSuggestionCategory,
    )
    from datadog_api_client.v2.model.rum_retention_filter_suggestion_event_type import (
        RUMRetentionFilterSuggestionEventType,
    )
    from datadog_api_client.v2.model.rum_retention_filter_suggestion_source import RUMRetentionFilterSuggestionSource


class RUMRetentionFilterSuggestionAttributes(ModelNormal):
    validations = {
        "sample_rate": {
            "inclusive_maximum": 100,
            "inclusive_minimum": 0.1,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.rum_retention_filter_suggestion_category import (
            RUMRetentionFilterSuggestionCategory,
        )
        from datadog_api_client.v2.model.rum_retention_filter_suggestion_event_type import (
            RUMRetentionFilterSuggestionEventType,
        )
        from datadog_api_client.v2.model.rum_retention_filter_suggestion_source import (
            RUMRetentionFilterSuggestionSource,
        )

        return {
            "category": (RUMRetentionFilterSuggestionCategory,),
            "event_type": (RUMRetentionFilterSuggestionEventType,),
            "matching_retention_filter_ids": ([str],),
            "name": (str,),
            "query": (str,),
            "retention_filter_to_edit_id": (str,),
            "sample_rate": (float,),
            "source": (RUMRetentionFilterSuggestionSource,),
        }

    attribute_map = {
        "category": "category",
        "event_type": "event_type",
        "matching_retention_filter_ids": "matching_retention_filter_ids",
        "name": "name",
        "query": "query",
        "retention_filter_to_edit_id": "retention_filter_to_edit_id",
        "sample_rate": "sample_rate",
        "source": "source",
    }

    def __init__(
        self_,
        category: RUMRetentionFilterSuggestionCategory,
        event_type: RUMRetentionFilterSuggestionEventType,
        name: str,
        query: str,
        sample_rate: float,
        source: RUMRetentionFilterSuggestionSource,
        matching_retention_filter_ids: Union[List[str], UnsetType] = unset,
        retention_filter_to_edit_id: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        The filter configuration and coverage information for a suggestion.

        :param category: The category that the suggestion appears under.
        :type category: RUMRetentionFilterSuggestionCategory

        :param event_type: The RUM event type that the suggested filter applies to.
        :type event_type: RUMRetentionFilterSuggestionEventType

        :param matching_retention_filter_ids: IDs of existing retention filters that cover this suggestion. Omitted when no filter matches
            or coverage could not be evaluated.
        :type matching_retention_filter_ids: [str], optional

        :param name: The suggested filter name.
        :type name: str

        :param query: The suggested filter query.
        :type query: str

        :param retention_filter_to_edit_id: The ID of the existing retention filter targeted by an edit suggestion. Omitted when there is no filter to edit.
        :type retention_filter_to_edit_id: str, optional

        :param sample_rate: The percentage of matching sessions the suggested filter should retain.
        :type sample_rate: float

        :param source: How the suggestion was generated. A ``static`` suggestion comes from a predefined set.
            A ``dynamic`` suggestion is based on the application's RUM data.
            An ``edit`` suggestion recommends changing the retention rate of an existing filter when one is available.
        :type source: RUMRetentionFilterSuggestionSource
        """
        if matching_retention_filter_ids is not unset:
            kwargs["matching_retention_filter_ids"] = matching_retention_filter_ids
        if retention_filter_to_edit_id is not unset:
            kwargs["retention_filter_to_edit_id"] = retention_filter_to_edit_id
        super().__init__(kwargs)

        self_.category = category
        self_.event_type = event_type
        self_.name = name
        self_.query = query
        self_.sample_rate = sample_rate
        self_.source = source
