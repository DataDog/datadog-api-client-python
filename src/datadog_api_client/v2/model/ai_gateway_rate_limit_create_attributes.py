# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Dict, List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    none_type,
    unset,
    UnsetType,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.ai_gateway_rate_limit_mode import AiGatewayRateLimitMode
    from datadog_api_client.v2.model.ai_gateway_rate_limit_selector_entry import AiGatewayRateLimitSelectorEntry
    from datadog_api_client.v2.model.ai_gateway_rate_limit_window_limit import AiGatewayRateLimitWindowLimit


class AiGatewayRateLimitCreateAttributes(ModelNormal):
    validations = {
        "cost_microcents_per_minute": {
            "inclusive_minimum": 1,
        },
        "input_tokens_per_minute": {
            "inclusive_maximum": 100000000000,
            "inclusive_minimum": 1,
        },
        "monitor_tags": {
            "max_items": 20,
        },
        "output_tokens_per_minute": {
            "inclusive_maximum": 100000000000,
            "inclusive_minimum": 1,
        },
        "requests_per_minute": {
            "inclusive_maximum": 10000000,
            "inclusive_minimum": 1,
        },
        "window_limits": {
            "max_items": 4,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.ai_gateway_rate_limit_mode import AiGatewayRateLimitMode
        from datadog_api_client.v2.model.ai_gateway_rate_limit_selector_entry import AiGatewayRateLimitSelectorEntry
        from datadog_api_client.v2.model.ai_gateway_rate_limit_window_limit import AiGatewayRateLimitWindowLimit

        return {
            "cost_microcents_per_minute": (int, none_type),
            "input_tokens_per_minute": (int, none_type),
            "mode": (AiGatewayRateLimitMode,),
            "monitor_tags": ([str],),
            "name": (str,),
            "output_tokens_per_minute": (int, none_type),
            "requests_per_minute": (int, none_type),
            "selector": ([AiGatewayRateLimitSelectorEntry],),
            "tags": ({str: (str,)},),
            "team_id": (UUID,),
            "user_id": (UUID,),
            "window_limits": ([AiGatewayRateLimitWindowLimit],),
        }

    attribute_map = {
        "cost_microcents_per_minute": "cost_microcents_per_minute",
        "input_tokens_per_minute": "input_tokens_per_minute",
        "mode": "mode",
        "monitor_tags": "monitor_tags",
        "name": "name",
        "output_tokens_per_minute": "output_tokens_per_minute",
        "requests_per_minute": "requests_per_minute",
        "selector": "selector",
        "tags": "tags",
        "team_id": "team_id",
        "user_id": "user_id",
        "window_limits": "window_limits",
    }

    def __init__(
        self_,
        name: str,
        cost_microcents_per_minute: Union[int, none_type, UnsetType] = unset,
        input_tokens_per_minute: Union[int, none_type, UnsetType] = unset,
        mode: Union[AiGatewayRateLimitMode, UnsetType] = unset,
        monitor_tags: Union[List[str], UnsetType] = unset,
        output_tokens_per_minute: Union[int, none_type, UnsetType] = unset,
        requests_per_minute: Union[int, none_type, UnsetType] = unset,
        selector: Union[List[AiGatewayRateLimitSelectorEntry], none_type, UnsetType] = unset,
        tags: Union[Dict[str, str], UnsetType] = unset,
        team_id: Union[UUID, UnsetType] = unset,
        user_id: Union[UUID, UnsetType] = unset,
        window_limits: Union[List[AiGatewayRateLimitWindowLimit], UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes used to create an AI Gateway rate limit.

        :param cost_microcents_per_minute: Maximum priced spend per rolling minute, in microcents of 1e-8 USD each. In ``ENFORCE`` mode, the gateway rejects requests to models with no pricing because their cost can't be counted.
        :type cost_microcents_per_minute: int, none_type, optional

        :param input_tokens_per_minute: Maximum input tokens per rolling minute.
        :type input_tokens_per_minute: int, none_type, optional

        :param mode: Action taken when request rate exceeds the limit.
        :type mode: AiGatewayRateLimitMode, optional

        :param monitor_tags: Tags added to the Datadog monitor that alerts on this rate limit as ``key:value`` strings, for example to meet the organization's monitor tag policy. At most 20, lowercased and deduplicated. The keys ``managed_by`` , ``rate_limit_id`` , ``budget_id`` , ``aigw_rl_revision`` and ``aigw_rl_msg`` are reserved.
        :type monitor_tags: [str], optional

        :param name: Rate limit name. Must not be empty.
        :type name: str

        :param output_tokens_per_minute: Maximum output tokens per rolling minute.
        :type output_tokens_per_minute: int, none_type, optional

        :param requests_per_minute: Maximum requests per rolling minute. At least one of ``requests_per_minute`` , ``input_tokens_per_minute`` , ``output_tokens_per_minute`` , ``cost_microcents_per_minute`` , or a non-empty ``window_limits`` is required.
        :type requests_per_minute: int, none_type, optional

        :param selector: Dimension rules for a template rate limit, which gives each matched user, Team, or value its own allowance with the rule's limits. Can't be combined with user_id, team_id, or tags, and can't be changed after creation. Omit for a rule with one shared allowance.
        :type selector: [AiGatewayRateLimitSelectorEntry], none_type, optional

        :param tags: Optional scope tags, such as ``provider`` , ``model`` , ``ml_app`` , or custom dimensions. A request matches when it has all of these tags. The reserved metadata keys ``name`` , ``budget_name`` , and ``span_filter`` are rejected.
        :type tags: {str: (str,)}, optional

        :param team_id: Optional UUID. Count only requests attributed to this Datadog Team.
        :type team_id: UUID, optional

        :param user_id: Optional UUID. Count only this user's requests.
        :type user_id: UUID, optional

        :param window_limits: Limits over rolling windows longer than a minute, such as $20 of spend per 24 hours. This field is available only to organizations with the feature enabled. Other organizations receive a 400 Bad Request response for a non-empty list. Each limit counts the rule's matching traffic, or each counter of a template rate limit, over its window. Set per-minute limits in the ``*_per_minute`` fields. A rule can have at most four limits in total, including any per-minute limits that are set. Each metric and window pair can appear only once, and for the same metric, a longer window must have a larger amount. In ``ENFORCE`` mode, the gateway rejects a request that exceeds any limit with HTTP 429 and a ``Retry-After`` header. If the list includes a ``cost`` limit, the gateway also rejects requests to models with no pricing because their cost can't be counted.
        :type window_limits: [AiGatewayRateLimitWindowLimit], optional
        """
        if cost_microcents_per_minute is not unset:
            kwargs["cost_microcents_per_minute"] = cost_microcents_per_minute
        if input_tokens_per_minute is not unset:
            kwargs["input_tokens_per_minute"] = input_tokens_per_minute
        if mode is not unset:
            kwargs["mode"] = mode
        if monitor_tags is not unset:
            kwargs["monitor_tags"] = monitor_tags
        if output_tokens_per_minute is not unset:
            kwargs["output_tokens_per_minute"] = output_tokens_per_minute
        if requests_per_minute is not unset:
            kwargs["requests_per_minute"] = requests_per_minute
        if selector is not unset:
            kwargs["selector"] = selector
        if tags is not unset:
            kwargs["tags"] = tags
        if team_id is not unset:
            kwargs["team_id"] = team_id
        if user_id is not unset:
            kwargs["user_id"] = user_id
        if window_limits is not unset:
            kwargs["window_limits"] = window_limits
        super().__init__(kwargs)

        self_.name = name
