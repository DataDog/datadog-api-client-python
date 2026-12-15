# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class AiGatewayBudgetTrackExistingStatus(ModelSimple):
    """
    Result of the `track_existing` recount. Present on update responses only when the request sets
        `track_existing` to `true`. A failed recount leaves the other changes, including a scope change, saved.
        Retry it with another update.

    :param value: Must be one of ["succeeded", "failed"].
    :type value: str
    """

    allowed_values = {
        "succeeded",
        "failed",
    }
    SUCCEEDED: ClassVar["AiGatewayBudgetTrackExistingStatus"]
    FAILED: ClassVar["AiGatewayBudgetTrackExistingStatus"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


AiGatewayBudgetTrackExistingStatus.SUCCEEDED = AiGatewayBudgetTrackExistingStatus("succeeded")
AiGatewayBudgetTrackExistingStatus.FAILED = AiGatewayBudgetTrackExistingStatus("failed")
