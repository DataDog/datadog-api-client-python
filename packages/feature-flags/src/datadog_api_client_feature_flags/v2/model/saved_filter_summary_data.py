# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client_feature_flags.v2.model.saved_filter_summary_attributes import SavedFilterSummaryAttributes
    from datadog_api_client_feature_flags.v2.model.saved_filter_data_type import SavedFilterDataType


class SavedFilterSummaryData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_feature_flags.v2.model.saved_filter_summary_attributes import (
            SavedFilterSummaryAttributes,
        )
        from datadog_api_client_feature_flags.v2.model.saved_filter_data_type import SavedFilterDataType

        return {
            "attributes": (SavedFilterSummaryAttributes,),
            "id": (UUID,),
            "type": (SavedFilterDataType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(self_, attributes: SavedFilterSummaryAttributes, id: UUID, type: SavedFilterDataType, **kwargs):
        """
        A saved filter in a list response.

        :param attributes: Saved filter details in a list response, including how many feature flags reference the filter. Targeting rules are included only when the request sets ``include_rules`` to true.
        :type attributes: SavedFilterSummaryAttributes

        :param id: The ID of the saved filter.
        :type id: UUID

        :param type: The saved filter resource type.
        :type type: SavedFilterDataType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
