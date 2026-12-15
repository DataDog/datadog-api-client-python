# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class IssueTeamOwnershipReason(ModelSimple):
    """
    Why the team owns the issue: `manual` when a user added it, `codeowners` from the repository's CODEOWNERS file,
        or `attribute` from the `team` attribute of the issue's errors.

    :param value: Must be one of ["manual", "codeowners", "attribute"].
    :type value: str
    """

    allowed_values = {
        "manual",
        "codeowners",
        "attribute",
    }
    MANUAL: ClassVar["IssueTeamOwnershipReason"]
    CODEOWNERS: ClassVar["IssueTeamOwnershipReason"]
    ATTRIBUTE: ClassVar["IssueTeamOwnershipReason"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


IssueTeamOwnershipReason.MANUAL = IssueTeamOwnershipReason("manual")
IssueTeamOwnershipReason.CODEOWNERS = IssueTeamOwnershipReason("codeowners")
IssueTeamOwnershipReason.ATTRIBUTE = IssueTeamOwnershipReason("attribute")
