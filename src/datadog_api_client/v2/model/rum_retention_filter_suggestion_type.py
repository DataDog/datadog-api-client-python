# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class RUMRetentionFilterSuggestionType(ModelSimple):
    """
    The resource type for a RUM retention filter suggestion.

    :param value: If omitted defaults to "retention_filter_suggestions". Must be one of ["retention_filter_suggestions"].
    :type value: str
    """

    allowed_values = {
        "retention_filter_suggestions",
    }
    RETENTION_FILTER_SUGGESTIONS: ClassVar["RUMRetentionFilterSuggestionType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


RUMRetentionFilterSuggestionType.RETENTION_FILTER_SUGGESTIONS = RUMRetentionFilterSuggestionType(
    "retention_filter_suggestions"
)
