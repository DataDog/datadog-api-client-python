# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.ai_gateway_deletion_effect_action import AiGatewayDeletionEffectAction
    from datadog_api_client.v2.model.ai_gateway_deletion_effect_kind import AiGatewayDeletionEffectKind


class AiGatewayDeletionEffect(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.ai_gateway_deletion_effect_action import AiGatewayDeletionEffectAction
        from datadog_api_client.v2.model.ai_gateway_deletion_effect_kind import AiGatewayDeletionEffectKind

        return {
            "action": (AiGatewayDeletionEffectAction,),
            "detail": (str,),
            "id": (str,),
            "kind": (AiGatewayDeletionEffectKind,),
            "name": (str,),
            "resource_id": (str,),
        }

    attribute_map = {
        "action": "action",
        "detail": "detail",
        "id": "id",
        "kind": "kind",
        "name": "name",
        "resource_id": "resource_id",
    }

    def __init__(
        self_,
        action: AiGatewayDeletionEffectAction,
        detail: str,
        id: str,
        kind: AiGatewayDeletionEffectKind,
        name: str,
        resource_id: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        A saved resource the caller can view and how deletion will affect it.

        :param action: Change applied to the affected resource on confirmation.
        :type action: AiGatewayDeletionEffectAction

        :param detail: Explanation of the change.
        :type detail: str

        :param id: Resource link identifier. Routes use their slug.
        :type id: str

        :param kind: Kind of resource affected by deletion.
        :type kind: AiGatewayDeletionEffectKind

        :param name: Display label.
        :type name: str

        :param resource_id: Stable numeric identifier for looking up a visible route's editors.
        :type resource_id: str, optional
        """
        if resource_id is not unset:
            kwargs["resource_id"] = resource_id
        super().__init__(kwargs)

        self_.action = action
        self_.detail = detail
        self_.id = id
        self_.kind = kind
        self_.name = name
