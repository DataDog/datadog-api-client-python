# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_feature_flags.v2.model.create_saved_filter_attributes import CreateSavedFilterAttributes
    from datadog_api_client_feature_flags.v2.model.saved_filter_data_type import SavedFilterDataType


class CreateSavedFilterData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_feature_flags.v2.model.create_saved_filter_attributes import CreateSavedFilterAttributes
        from datadog_api_client_feature_flags.v2.model.saved_filter_data_type import SavedFilterDataType

        return {
            "attributes": (CreateSavedFilterAttributes,),
            "type": (SavedFilterDataType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(self_, attributes: CreateSavedFilterAttributes, type: SavedFilterDataType, **kwargs):
        """
        The saved filter to create.

        :param attributes: The fields of the saved filter to create.
        :type attributes: CreateSavedFilterAttributes

        :param type: The saved filter resource type.
        :type type: SavedFilterDataType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
