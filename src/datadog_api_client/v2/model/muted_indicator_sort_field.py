# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class MutedIndicatorSortField(ModelSimple):
    """
    Field to sort muted indicators by.

    :param value: Must be one of ["indicator", "indicator_type", "source", "reason"].
    :type value: str
    """

    allowed_values = {
        "indicator",
        "indicator_type",
        "source",
        "reason",
    }
    INDICATOR: ClassVar["MutedIndicatorSortField"]
    INDICATOR_TYPE: ClassVar["MutedIndicatorSortField"]
    SOURCE: ClassVar["MutedIndicatorSortField"]
    REASON: ClassVar["MutedIndicatorSortField"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


MutedIndicatorSortField.INDICATOR = MutedIndicatorSortField("indicator")
MutedIndicatorSortField.INDICATOR_TYPE = MutedIndicatorSortField("indicator_type")
MutedIndicatorSortField.SOURCE = MutedIndicatorSortField("source")
MutedIndicatorSortField.REASON = MutedIndicatorSortField("reason")
