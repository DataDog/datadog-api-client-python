# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class CommitmentsAzurePrePurchasePlanStatus(ModelSimple):
    """
    Status of an Azure pre-purchase plan. `null` when the expiration date is unknown.

    :param value: Must be one of ["active", "expired"].
    :type value: str
    """

    allowed_values = {
        "active",
        "expired",
    }
    ACTIVE: ClassVar["CommitmentsAzurePrePurchasePlanStatus"]
    EXPIRED: ClassVar["CommitmentsAzurePrePurchasePlanStatus"]

    _nullable = True

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


CommitmentsAzurePrePurchasePlanStatus.ACTIVE = CommitmentsAzurePrePurchasePlanStatus("active")
CommitmentsAzurePrePurchasePlanStatus.EXPIRED = CommitmentsAzurePrePurchasePlanStatus("expired")
