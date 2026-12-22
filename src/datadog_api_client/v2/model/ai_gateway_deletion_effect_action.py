# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class AiGatewayDeletionEffectAction(ModelSimple):
    """
    Change applied to the affected resource on confirmation.

    :param value: Must be one of ["delete", "pause", "update"].
    :type value: str
    """

    allowed_values = {
        "delete",
        "pause",
        "update",
    }
    DELETE: ClassVar["AiGatewayDeletionEffectAction"]
    PAUSE: ClassVar["AiGatewayDeletionEffectAction"]
    UPDATE: ClassVar["AiGatewayDeletionEffectAction"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


AiGatewayDeletionEffectAction.DELETE = AiGatewayDeletionEffectAction("delete")
AiGatewayDeletionEffectAction.PAUSE = AiGatewayDeletionEffectAction("pause")
AiGatewayDeletionEffectAction.UPDATE = AiGatewayDeletionEffectAction("update")
