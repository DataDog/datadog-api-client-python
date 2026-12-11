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
    from datadog_api_client_feature_flags.v2.model.feature_flag_suggestion import FeatureFlagSuggestion


class FeatureFlagSuggestionResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_feature_flags.v2.model.feature_flag_suggestion import FeatureFlagSuggestion

        return {
            "data": (FeatureFlagSuggestion,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: FeatureFlagSuggestion, **kwargs):
        """
        Response containing a feature flag change suggestion.

        :param data: A proposed feature flag change and its approval lifecycle.
        :type data: FeatureFlagSuggestion
        """
        super().__init__(kwargs)

        self_.data = data
