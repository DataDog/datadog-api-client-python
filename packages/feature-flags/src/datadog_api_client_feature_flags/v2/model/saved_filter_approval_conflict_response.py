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
    from datadog_api_client_feature_flags.v2.model.saved_filter_approval_conflict_data import (
        SavedFilterApprovalConflictData,
    )


class SavedFilterApprovalConflictResponse(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client_feature_flags.v2.model.saved_filter_approval_conflict_data import (
            SavedFilterApprovalConflictData,
        )

        return {
            "data": (SavedFilterApprovalConflictData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: SavedFilterApprovalConflictData, **kwargs):
        """
        One or more feature flags that reference this saved filter require approval for the rule update.

        :param data: One or more feature flags that reference this saved filter require approval for the rule update.
        :type data: SavedFilterApprovalConflictData
        """
        super().__init__(kwargs)

        self_.data = data
