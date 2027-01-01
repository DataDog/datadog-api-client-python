# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class MutedIndicatorScope(ModelSimple):
    """
    Where the indicator is muted: `global` for the Datadog known-good list, `org` for
        indicators muted by the organization, or `all` when both apply. To filter for `all`
        rows, query `scope:global AND scope:org`.

    :param value: Must be one of ["all", "global", "org"].
    :type value: str
    """

    allowed_values = {
        "all",
        "global",
        "org",
    }
    ALL: ClassVar["MutedIndicatorScope"]
    GLOBAL: ClassVar["MutedIndicatorScope"]
    ORG: ClassVar["MutedIndicatorScope"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


MutedIndicatorScope.ALL = MutedIndicatorScope("all")
MutedIndicatorScope.GLOBAL = MutedIndicatorScope("global")
MutedIndicatorScope.ORG = MutedIndicatorScope("org")
