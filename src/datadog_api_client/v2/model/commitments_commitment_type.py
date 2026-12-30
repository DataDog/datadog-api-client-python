# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class CommitmentsCommitmentType(ModelSimple):
    """
    Type of commitment: `ri` for Reserved Instances, `sp` for Savings Plans, `ppp` for Azure pre-purchase plans,
        or `flex-cud` for GCP Flex committed use discounts.

    :param value: Must be one of ["ri", "sp", "ppp", "flex-cud"].
    :type value: str
    """

    allowed_values = {
        "ri",
        "sp",
        "ppp",
        "flex-cud",
    }
    RESERVED_INSTANCES: ClassVar["CommitmentsCommitmentType"]
    SAVINGS_PLANS: ClassVar["CommitmentsCommitmentType"]
    PRE_PURCHASE_PLANS: ClassVar["CommitmentsCommitmentType"]
    FLEX_CUD: ClassVar["CommitmentsCommitmentType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


CommitmentsCommitmentType.RESERVED_INSTANCES = CommitmentsCommitmentType("ri")
CommitmentsCommitmentType.SAVINGS_PLANS = CommitmentsCommitmentType("sp")
CommitmentsCommitmentType.PRE_PURCHASE_PLANS = CommitmentsCommitmentType("ppp")
CommitmentsCommitmentType.FLEX_CUD = CommitmentsCommitmentType("flex-cud")
