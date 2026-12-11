# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class IssueStateChangeByCaseCreationReason(ModelSimple):
    """
    Why the issue state changed.

    :param value: If omitted defaults to "CASE_CREATION". Must be one of ["CASE_CREATION"].
    :type value: str
    """

    allowed_values = {
        "CASE_CREATION",
    }
    CASE_CREATION: ClassVar["IssueStateChangeByCaseCreationReason"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


IssueStateChangeByCaseCreationReason.CASE_CREATION = IssueStateChangeByCaseCreationReason("CASE_CREATION")
