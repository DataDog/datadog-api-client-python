# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class AiGatewayRoutingRepairReason(ModelSimple):
    """
    A route paused with `decision_provider_removed` needs a replacement decision provider. A route paused with `unsupported_ordering` needs a supported routing order. Saving a valid routing configuration resumes the route.

    :param value: Must be one of ["decision_provider_removed", "unsupported_ordering"].
    :type value: str
    """

    allowed_values = {
        "decision_provider_removed",
        "unsupported_ordering",
    }
    DECISION_PROVIDER_REMOVED: ClassVar["AiGatewayRoutingRepairReason"]
    UNSUPPORTED_ORDERING: ClassVar["AiGatewayRoutingRepairReason"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


AiGatewayRoutingRepairReason.DECISION_PROVIDER_REMOVED = AiGatewayRoutingRepairReason("decision_provider_removed")
AiGatewayRoutingRepairReason.UNSUPPORTED_ORDERING = AiGatewayRoutingRepairReason("unsupported_ordering")
