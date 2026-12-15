# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    none_type,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.ai_gateway_nullable_max_reasoning_level import AiGatewayNullableMaxReasoningLevel
    from datadog_api_client.v2.model.ai_gateway_model_group_model import AiGatewayModelGroupModel
    from datadog_api_client.v2.model.ai_gateway_model_group_provider import AiGatewayModelGroupProvider
    from datadog_api_client.v2.model.ai_gateway_model_group_routing_rule import AiGatewayModelGroupRoutingRule


class AiGatewayModelGroupAttributes(ModelNormal):
    validations = {
        "revision": {
            "inclusive_minimum": 0,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.ai_gateway_nullable_max_reasoning_level import (
            AiGatewayNullableMaxReasoningLevel,
        )
        from datadog_api_client.v2.model.ai_gateway_model_group_model import AiGatewayModelGroupModel
        from datadog_api_client.v2.model.ai_gateway_model_group_provider import AiGatewayModelGroupProvider
        from datadog_api_client.v2.model.ai_gateway_model_group_routing_rule import AiGatewayModelGroupRoutingRule

        return {
            "allow_fast_mode": (bool,),
            "created_at": (datetime,),
            "expired": (bool,),
            "expires_at": (datetime, none_type),
            "max_reasoning_level": (AiGatewayNullableMaxReasoningLevel,),
            "model_ids": ([int],),
            "models": ([AiGatewayModelGroupModel],),
            "models_restricted": (bool,),
            "name": (str,),
            "provider_ids": ([int],),
            "providers": ([AiGatewayModelGroupProvider],),
            "providers_restricted": (bool,),
            "revision": (int,),
            "routing_rules": ([AiGatewayModelGroupRoutingRule],),
            "routing_rules_restricted": (bool,),
            "updated_at": (datetime,),
        }

    attribute_map = {
        "allow_fast_mode": "allow_fast_mode",
        "created_at": "created_at",
        "expired": "expired",
        "expires_at": "expires_at",
        "max_reasoning_level": "max_reasoning_level",
        "model_ids": "model_ids",
        "models": "models",
        "models_restricted": "models_restricted",
        "name": "name",
        "provider_ids": "provider_ids",
        "providers": "providers",
        "providers_restricted": "providers_restricted",
        "revision": "revision",
        "routing_rules": "routing_rules",
        "routing_rules_restricted": "routing_rules_restricted",
        "updated_at": "updated_at",
    }
    read_only_vars = {
        "expired",
        "models_restricted",
        "providers_restricted",
        "routing_rules_restricted",
    }

    def __init__(
        self_,
        allow_fast_mode: bool,
        created_at: datetime,
        max_reasoning_level: Union[AiGatewayNullableMaxReasoningLevel, none_type],
        model_ids: List[int],
        models: List[AiGatewayModelGroupModel],
        name: str,
        provider_ids: List[int],
        providers: List[AiGatewayModelGroupProvider],
        routing_rules: List[AiGatewayModelGroupRoutingRule],
        updated_at: datetime,
        expired: Union[bool, UnsetType] = unset,
        expires_at: Union[datetime, none_type, UnsetType] = unset,
        models_restricted: Union[bool, UnsetType] = unset,
        providers_restricted: Union[bool, UnsetType] = unset,
        revision: Union[int, UnsetType] = unset,
        routing_rules_restricted: Union[bool, UnsetType] = unset,
        **kwargs,
    ):
        """
        Complete AI Gateway model group configuration.

        :param allow_fast_mode: Whether fast mode is allowed for models and routing rules in the group.
        :type allow_fast_mode: bool

        :param created_at: Time when the resource was created.
        :type created_at: datetime

        :param expired: Whether ``expires_at`` has passed. An expired model group grants no access until its expiry is moved or
            removed; its members fall back to their other model groups or the default model group.
        :type expired: bool, optional

        :param expires_at: Time when the model group stops granting access, for a time-limited trial. Null means the model group never
            expires. Always null for the default model group.
        :type expires_at: datetime, none_type, optional

        :param max_reasoning_level: Maximum reasoning level permitted by a model group.
        :type max_reasoning_level: AiGatewayNullableMaxReasoningLevel, none_type

        :param model_ids: Saved model catalog IDs whose providers the caller can view. Hidden identities are omitted. The
            ``models_restricted`` field indicates hidden membership.
        :type model_ids: [int]

        :param models: Metadata for saved model selections whose providers the caller can view. Hidden model identities and metadata are omitted.
        :type models: [AiGatewayModelGroupModel]

        :param models_restricted: Whether some saved models are hidden from the caller. Hidden identities, names, and counts are omitted. Editing visible selections preserves hidden memberships.
        :type models_restricted: bool, optional

        :param name: Human-readable resource name.
        :type name: str

        :param provider_ids: Explicitly selected provider IDs the caller can view. Hidden identities are omitted. The
            ``providers_restricted`` field indicates hidden membership.
        :type provider_ids: [int]

        :param providers: Viewable explicitly selected providers, separate from individually selected models. Hidden provider identities and metadata are omitted.
        :type providers: [AiGatewayModelGroupProvider]

        :param providers_restricted: Whether some saved providers are hidden from the caller. Hidden identities, names, and counts are omitted. Editing visible selections preserves hidden memberships.
        :type providers_restricted: bool, optional

        :param revision: Revision of the organization-wide policy. Present for the default model group and absent for named policies.
        :type revision: int, optional

        :param routing_rules:
        :type routing_rules: [AiGatewayModelGroupRoutingRule]

        :param routing_rules_restricted: Whether some saved routes are hidden from the caller. Omit routing_rule_slugs to preserve all memberships; replacing the visible selection also preserves saved hidden memberships.
        :type routing_rules_restricted: bool, optional

        :param updated_at: Time when the resource was last updated.
        :type updated_at: datetime
        """
        if expired is not unset:
            kwargs["expired"] = expired
        if expires_at is not unset:
            kwargs["expires_at"] = expires_at
        if models_restricted is not unset:
            kwargs["models_restricted"] = models_restricted
        if providers_restricted is not unset:
            kwargs["providers_restricted"] = providers_restricted
        if revision is not unset:
            kwargs["revision"] = revision
        if routing_rules_restricted is not unset:
            kwargs["routing_rules_restricted"] = routing_rules_restricted
        super().__init__(kwargs)

        self_.allow_fast_mode = allow_fast_mode
        self_.created_at = created_at
        self_.max_reasoning_level = max_reasoning_level
        self_.model_ids = model_ids
        self_.models = models
        self_.name = name
        self_.provider_ids = provider_ids
        self_.providers = providers
        self_.routing_rules = routing_rules
        self_.updated_at = updated_at
