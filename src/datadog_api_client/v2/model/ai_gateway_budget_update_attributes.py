# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    none_type,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.ai_gateway_budget_enforcement import AiGatewayBudgetEnforcement
    from datadog_api_client.v2.model.ai_gateway_budget_selector_entry import AiGatewayBudgetSelectorEntry
    from datadog_api_client.v2.model.ai_gateway_budget_update_tags import AiGatewayBudgetUpdateTags


class AiGatewayBudgetUpdateAttributes(ModelNormal):
    validations = {
        "capacity_microcents": {
            "inclusive_minimum": 1,
        },
        "expected_scope_updated_at": {
            "max_length": 64,
        },
        "monitor_tags": {
            "max_items": 20,
        },
        "name": {
            "min_length": 1,
        },
        "reason": {
            "max_length": 1024,
        },
        "selector": {
            "min_items": 1,
        },
        "team_id": {
            "max_length": 36,
        },
        "user_id": {
            "max_length": 36,
        },
        "warning_threshold": {
            "inclusive_maximum": 1,
            "exclusive_minimum": 0,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.ai_gateway_budget_enforcement import AiGatewayBudgetEnforcement
        from datadog_api_client.v2.model.ai_gateway_budget_selector_entry import AiGatewayBudgetSelectorEntry
        from datadog_api_client.v2.model.ai_gateway_budget_update_tags import AiGatewayBudgetUpdateTags

        return {
            "apply_to_current_period": (bool,),
            "capacity_microcents": (int,),
            "enabled": (bool,),
            "enforcement": (AiGatewayBudgetEnforcement,),
            "expected_scope_updated_at": (str,),
            "monitor_tags": ([str], none_type),
            "name": (str,),
            "reason": (str,),
            "selector": ([AiGatewayBudgetSelectorEntry],),
            "tags": (AiGatewayBudgetUpdateTags,),
            "team_id": (str,),
            "track_existing": (bool,),
            "user_id": (str,),
            "warning_threshold": (float,),
        }

    attribute_map = {
        "apply_to_current_period": "apply_to_current_period",
        "capacity_microcents": "capacity_microcents",
        "enabled": "enabled",
        "enforcement": "enforcement",
        "expected_scope_updated_at": "expected_scope_updated_at",
        "monitor_tags": "monitor_tags",
        "name": "name",
        "reason": "reason",
        "selector": "selector",
        "tags": "tags",
        "team_id": "team_id",
        "track_existing": "track_existing",
        "user_id": "user_id",
        "warning_threshold": "warning_threshold",
    }

    def __init__(
        self_,
        apply_to_current_period: Union[bool, UnsetType] = unset,
        capacity_microcents: Union[int, UnsetType] = unset,
        enabled: Union[bool, UnsetType] = unset,
        enforcement: Union[AiGatewayBudgetEnforcement, UnsetType] = unset,
        expected_scope_updated_at: Union[str, UnsetType] = unset,
        monitor_tags: Union[List[str], none_type, UnsetType] = unset,
        name: Union[str, UnsetType] = unset,
        reason: Union[str, UnsetType] = unset,
        selector: Union[List[AiGatewayBudgetSelectorEntry], UnsetType] = unset,
        tags: Union[AiGatewayBudgetUpdateTags, UnsetType] = unset,
        team_id: Union[str, UnsetType] = unset,
        track_existing: Union[bool, UnsetType] = unset,
        user_id: Union[str, UnsetType] = unset,
        warning_threshold: Union[float, UnsetType] = unset,
        **kwargs,
    ):
        """
        Mutable attributes of an AI Gateway budget. Only the attributes sent are changed.

        :param apply_to_current_period: Whether a capacity change also applies to the active accounting period. Requires capacity_microcents. Unsupported for template budgets.
        :type apply_to_current_period: bool, optional

        :param capacity_microcents: Default capacity for future accounting periods, in microcents.
        :type capacity_microcents: int, optional

        :param enabled: Whether the budget is enabled.
        :type enabled: bool, optional

        :param enforcement: Action taken when spend exceeds the budget.
        :type enforcement: AiGatewayBudgetEnforcement, optional

        :param expected_scope_updated_at: The ``scope_updated_at`` value the client last read, in RFC 3339 format, or an empty string if the scope has
            never changed. Omit to skip the check. The comparison uses millisecond precision, so a value that
            round-trips through a date type with millisecond precision still matches. When the update sends a scope
            attribute or sets ``track_existing`` to ``true`` , and the saved scope has changed since, the update returns 409.
            The check detects only scope changes whose timestamps differ at millisecond precision.
        :type expected_scope_updated_at: str, optional

        :param monitor_tags: Replaces the tags added to the budget's Datadog monitor and updates the monitor. An empty array removes them. Null or omitted keeps them. The rules on create apply. Returns 400 when Monitor Gateway rejects the monitor with the new tags.
        :type monitor_tags: [str], none_type, optional

        :param name: Human-readable resource name.
        :type name: str, optional

        :param reason: Optional reason recorded with an active-period capacity adjustment.
        :type reason: str, optional

        :param selector: Replaces the selector of a template budget. Applies only to budgets with a selector. Send the same
            dimensions with the same ``per_value`` flags as the saved selector; only the ``values`` of each entry can
            change. An entry with ``per_value`` set to ``true`` can switch between a list and any value ( ``values``
            omitted), and its list must keep at least two values. An entry with ``per_value`` set to ``false`` that lists
            values must keep a list. Omit to keep the current selector.
        :type selector: [AiGatewayBudgetSelectorEntry], optional

        :param tags: Replaces all scope tags of a budget without a selector. An empty object clears them. Omit to keep the
            current tags. Keys must be nonempty and at most 256 characters, and reserved metadata keys are rejected.
        :type tags: AiGatewayBudgetUpdateTags, optional

        :param team_id: Replaces the Datadog Team scope with a Team UUID. An empty string clears it. Omit to keep the current
            Team scope. Applies only to budgets without a selector.
        :type team_id: str, optional

        :param track_existing: Recount current-period spend from historical priced LLM Observability spans. Each counter is adjusted by
            the difference between the spend that matches the budget's current scope this period and the spend already
            charged to the budget, and never goes below zero. Charges recorded after the recount starts are kept. After
            a scope change, the recount adds earlier spend that now matches and removes spend that no longer matches,
            down to zero when the new scope has none. For a template budget, each counter is recounted. Defaults to
            false. When false, spend already counted in the current period is kept. The response's
            ``track_existing_status`` reports whether the recount succeeded. To retry a failed recount, including one that
            followed a scope change, send an update with ``track_existing`` set to ``true`` and the ``scope_updated_at`` from
            the failed recount's response as ``expected_scope_updated_at`` , so the retry recounts the same scope. A 409
            means the scope changed since; read the budget again before retrying.
        :type track_existing: bool, optional

        :param user_id: Replaces the user scope with a user UUID. An empty string clears it. Omit to keep the current user scope.
            Applies only to budgets without a selector.
        :type user_id: str, optional

        :param warning_threshold: Fraction of capacity at which to issue a warning.
        :type warning_threshold: float, optional
        """
        if apply_to_current_period is not unset:
            kwargs["apply_to_current_period"] = apply_to_current_period
        if capacity_microcents is not unset:
            kwargs["capacity_microcents"] = capacity_microcents
        if enabled is not unset:
            kwargs["enabled"] = enabled
        if enforcement is not unset:
            kwargs["enforcement"] = enforcement
        if expected_scope_updated_at is not unset:
            kwargs["expected_scope_updated_at"] = expected_scope_updated_at
        if monitor_tags is not unset:
            kwargs["monitor_tags"] = monitor_tags
        if name is not unset:
            kwargs["name"] = name
        if reason is not unset:
            kwargs["reason"] = reason
        if selector is not unset:
            kwargs["selector"] = selector
        if tags is not unset:
            kwargs["tags"] = tags
        if team_id is not unset:
            kwargs["team_id"] = team_id
        if track_existing is not unset:
            kwargs["track_existing"] = track_existing
        if user_id is not unset:
            kwargs["user_id"] = user_id
        if warning_threshold is not unset:
            kwargs["warning_threshold"] = warning_threshold
        super().__init__(kwargs)
