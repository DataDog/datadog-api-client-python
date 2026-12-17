# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class RUMRetentionFilterSuggestionSource(ModelSimple):
    """
    How the suggestion was generated. A `static` suggestion comes from a predefined set.
        A `dynamic` suggestion is based on the application's RUM data.
        An `edit` suggestion recommends changing the retention rate of an existing filter when one is available.

    :param value: Must be one of ["static", "dynamic", "edit"].
    :type value: str
    """

    allowed_values = {
        "static",
        "dynamic",
        "edit",
    }
    STATIC: ClassVar["RUMRetentionFilterSuggestionSource"]
    DYNAMIC: ClassVar["RUMRetentionFilterSuggestionSource"]
    EDIT: ClassVar["RUMRetentionFilterSuggestionSource"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


RUMRetentionFilterSuggestionSource.STATIC = RUMRetentionFilterSuggestionSource("static")
RUMRetentionFilterSuggestionSource.DYNAMIC = RUMRetentionFilterSuggestionSource("dynamic")
RUMRetentionFilterSuggestionSource.EDIT = RUMRetentionFilterSuggestionSource("edit")
