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
    from datadog_api_client_feature_flags.v2.model.reject_flag_suggestion_data import RejectFlagSuggestionData


class RejectFlagSuggestionRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_feature_flags.v2.model.reject_flag_suggestion_data import RejectFlagSuggestionData

        return {
            "data": (RejectFlagSuggestionData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: RejectFlagSuggestionData, **kwargs):
        """
        Request to reject a feature flag change suggestion.

        :param data: The rejection event to create.
        :type data: RejectFlagSuggestionData
        """
        super().__init__(kwargs)

        self_.data = data
