# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.rum_retention_filter_suggestion_attributes import (
        RUMRetentionFilterSuggestionAttributes,
    )
    from datadog_api_client.v2.model.rum_retention_filter_suggestion_type import RUMRetentionFilterSuggestionType


class RUMRetentionFilterSuggestion(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.rum_retention_filter_suggestion_attributes import (
            RUMRetentionFilterSuggestionAttributes,
        )
        from datadog_api_client.v2.model.rum_retention_filter_suggestion_type import RUMRetentionFilterSuggestionType

        return {
            "attributes": (RUMRetentionFilterSuggestionAttributes,),
            "id": (UUID,),
            "type": (RUMRetentionFilterSuggestionType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: RUMRetentionFilterSuggestionAttributes,
        id: UUID,
        type: RUMRetentionFilterSuggestionType,
        **kwargs,
    ):
        """
        A suggested RUM retention filter.

        :param attributes: The filter configuration and coverage information for a suggestion.
        :type attributes: RUMRetentionFilterSuggestionAttributes

        :param id: The identifier of the suggestion.
        :type id: UUID

        :param type: The resource type for a RUM retention filter suggestion.
        :type type: RUMRetentionFilterSuggestionType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
