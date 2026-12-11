# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class IssueStateChangeByAutoResolveNaiveReason(ModelSimple):
    """
    Why the issue state changed.

    :param value: If omitted defaults to "AUTO_RESOLVE_NAIVE". Must be one of ["AUTO_RESOLVE_NAIVE"].
    :type value: str
    """

    allowed_values = {
        "AUTO_RESOLVE_NAIVE",
    }
    AUTO_RESOLVE_NAIVE: ClassVar["IssueStateChangeByAutoResolveNaiveReason"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


IssueStateChangeByAutoResolveNaiveReason.AUTO_RESOLVE_NAIVE = IssueStateChangeByAutoResolveNaiveReason(
    "AUTO_RESOLVE_NAIVE"
)
