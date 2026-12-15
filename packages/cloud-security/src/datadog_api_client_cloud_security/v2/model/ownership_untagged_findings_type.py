# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class OwnershipUntaggedFindingsType(ModelSimple):
    """
    The type of the ownership untagged findings resource. The value should always be `ownership_untagged_findings`.

    :param value: If omitted defaults to "ownership_untagged_findings". Must be one of ["ownership_untagged_findings"].
    :type value: str
    """

    allowed_values = {
        "ownership_untagged_findings",
    }
    OWNERSHIP_UNTAGGED_FINDINGS: ClassVar["OwnershipUntaggedFindingsType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


OwnershipUntaggedFindingsType.OWNERSHIP_UNTAGGED_FINDINGS = OwnershipUntaggedFindingsType("ownership_untagged_findings")
