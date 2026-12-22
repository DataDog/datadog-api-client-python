# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class AiGatewayDeletionEffectKind(ModelSimple):
    """
    Kind of resource affected by deletion.

    :param value: Must be one of ["route", "policy", "binding", "catalog"].
    :type value: str
    """

    allowed_values = {
        "route",
        "policy",
        "binding",
        "catalog",
    }
    ROUTE: ClassVar["AiGatewayDeletionEffectKind"]
    POLICY: ClassVar["AiGatewayDeletionEffectKind"]
    BINDING: ClassVar["AiGatewayDeletionEffectKind"]
    CATALOG: ClassVar["AiGatewayDeletionEffectKind"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


AiGatewayDeletionEffectKind.ROUTE = AiGatewayDeletionEffectKind("route")
AiGatewayDeletionEffectKind.POLICY = AiGatewayDeletionEffectKind("policy")
AiGatewayDeletionEffectKind.BINDING = AiGatewayDeletionEffectKind("binding")
AiGatewayDeletionEffectKind.CATALOG = AiGatewayDeletionEffectKind("catalog")
