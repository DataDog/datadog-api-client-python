# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class IssueStateChangeByAutoResolveVersionAwareReason(ModelSimple):
    """
    Why the issue state changed.

    :param value: If omitted defaults to "AUTO_RESOLVE_VERSION_AWARE". Must be one of ["AUTO_RESOLVE_VERSION_AWARE"].
    :type value: str
    """

    allowed_values = {
        "AUTO_RESOLVE_VERSION_AWARE",
    }
    AUTO_RESOLVE_VERSION_AWARE: ClassVar["IssueStateChangeByAutoResolveVersionAwareReason"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


IssueStateChangeByAutoResolveVersionAwareReason.AUTO_RESOLVE_VERSION_AWARE = (
    IssueStateChangeByAutoResolveVersionAwareReason("AUTO_RESOLVE_VERSION_AWARE")
)
