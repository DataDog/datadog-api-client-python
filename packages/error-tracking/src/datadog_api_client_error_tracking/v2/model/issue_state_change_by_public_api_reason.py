# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class IssueStateChangeByPublicApiReason(ModelSimple):
    """
    Why the issue state changed.

    :param value: If omitted defaults to "PUBLIC_API". Must be one of ["PUBLIC_API"].
    :type value: str
    """

    allowed_values = {
        "PUBLIC_API",
    }
    PUBLIC_API: ClassVar["IssueStateChangeByPublicApiReason"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


IssueStateChangeByPublicApiReason.PUBLIC_API = IssueStateChangeByPublicApiReason("PUBLIC_API")
