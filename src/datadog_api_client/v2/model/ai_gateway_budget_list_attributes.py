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
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.ai_gateway_budget_enforcement import AiGatewayBudgetEnforcement
    from datadog_api_client.v2.model.ai_gateway_monitor_status import AiGatewayMonitorStatus
    from datadog_api_client.v2.model.ai_gateway_budget_reporting_summary import AiGatewayBudgetReportingSummary
    from datadog_api_client.v2.model.ai_gateway_budget_selector_entry import AiGatewayBudgetSelectorEntry
    from datadog_api_client.v2.model.ai_gateway_budget_tags import AiGatewayBudgetTags
    from datadog_api_client.v2.model.ai_gateway_budget_window_policy import AiGatewayBudgetWindowPolicy


class AiGatewayBudgetListAttributes(ModelNormal):
    validations = {
        "monitor_tags": {
            "max_items": 20,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.ai_gateway_budget_enforcement import AiGatewayBudgetEnforcement
        from datadog_api_client.v2.model.ai_gateway_monitor_status import AiGatewayMonitorStatus
        from datadog_api_client.v2.model.ai_gateway_budget_reporting_summary import AiGatewayBudgetReportingSummary
        from datadog_api_client.v2.model.ai_gateway_budget_selector_entry import AiGatewayBudgetSelectorEntry
        from datadog_api_client.v2.model.ai_gateway_budget_tags import AiGatewayBudgetTags
        from datadog_api_client.v2.model.ai_gateway_budget_window_policy import AiGatewayBudgetWindowPolicy

        return {
            "capacity_microcents": (int,),
            "created_at": (datetime,),
            "created_by": (str,),
            "current_period_capacity_microcents": (int,),
            "current_spend_microcents": (int,),
            "enabled": (bool,),
            "enforcement": (AiGatewayBudgetEnforcement,),
            "monitor_id": (int, none_type),
            "monitor_status": (AiGatewayMonitorStatus,),
            "monitor_status_checked_at": (datetime,),
            "monitor_status_reason": (str,),
            "monitor_tags": ([str],),
            "name": (str,),
            "reporting_summary": (AiGatewayBudgetReportingSummary,),
            "scope_restricted": (bool,),
            "scope_updated_at": (datetime, none_type),
            "selector": ([AiGatewayBudgetSelectorEntry],),
            "tags": (AiGatewayBudgetTags,),
            "team_id": (UUID,),
            "updated_at": (datetime,),
            "user_id": (UUID,),
            "warning_threshold": (float,),
            "window_end": (datetime,),
            "window_policy": (AiGatewayBudgetWindowPolicy,),
            "window_start": (datetime,),
        }

    attribute_map = {
        "capacity_microcents": "capacity_microcents",
        "created_at": "created_at",
        "created_by": "created_by",
        "current_period_capacity_microcents": "current_period_capacity_microcents",
        "current_spend_microcents": "current_spend_microcents",
        "enabled": "enabled",
        "enforcement": "enforcement",
        "monitor_id": "monitor_id",
        "monitor_status": "monitor_status",
        "monitor_status_checked_at": "monitor_status_checked_at",
        "monitor_status_reason": "monitor_status_reason",
        "monitor_tags": "monitor_tags",
        "name": "name",
        "reporting_summary": "reporting_summary",
        "scope_restricted": "scope_restricted",
        "scope_updated_at": "scope_updated_at",
        "selector": "selector",
        "tags": "tags",
        "team_id": "team_id",
        "updated_at": "updated_at",
        "user_id": "user_id",
        "warning_threshold": "warning_threshold",
        "window_end": "window_end",
        "window_policy": "window_policy",
        "window_start": "window_start",
    }

    def __init__(
        self_,
        capacity_microcents: int,
        created_at: datetime,
        created_by: str,
        current_period_capacity_microcents: int,
        current_spend_microcents: int,
        enabled: bool,
        enforcement: AiGatewayBudgetEnforcement,
        monitor_id: Union[int, none_type],
        name: str,
        scope_restricted: bool,
        tags: AiGatewayBudgetTags,
        updated_at: datetime,
        warning_threshold: float,
        window_end: datetime,
        window_policy: AiGatewayBudgetWindowPolicy,
        window_start: datetime,
        monitor_status: Union[AiGatewayMonitorStatus, UnsetType] = unset,
        monitor_status_checked_at: Union[datetime, UnsetType] = unset,
        monitor_status_reason: Union[str, UnsetType] = unset,
        monitor_tags: Union[List[str], UnsetType] = unset,
        reporting_summary: Union[AiGatewayBudgetReportingSummary, UnsetType] = unset,
        scope_updated_at: Union[datetime, none_type, UnsetType] = unset,
        selector: Union[List[AiGatewayBudgetSelectorEntry], none_type, UnsetType] = unset,
        team_id: Union[UUID, UnsetType] = unset,
        user_id: Union[UUID, UnsetType] = unset,
        **kwargs,
    ):
        """
        Budget configuration including spend and capacity for the active accounting window.

        :param capacity_microcents: Budget capacity in microcents.
        :type capacity_microcents: int

        :param created_at: Time when the resource was created.
        :type created_at: datetime

        :param created_by: Identifier of the principal that created the resource.
        :type created_by: str

        :param current_period_capacity_microcents: Capacity enforced for the active window, in microcents.
        :type current_period_capacity_microcents: int

        :param current_spend_microcents: Spend currently counted against the active window, in microcents.
        :type current_spend_microcents: int

        :param enabled: Whether the resource is enabled.
        :type enabled: bool

        :param enforcement: Action taken when spend exceeds the budget.
        :type enforcement: AiGatewayBudgetEnforcement

        :param monitor_id: Datadog monitor ID provisioned for this budget. Null when monitor provisioning was skipped or failed.
        :type monitor_id: int, none_type

        :param monitor_status: Result of the last attempt to sync the Datadog monitor with this rule. ``rejected`` means Datadog refused the change, for example because of the organization's monitor tag policy, so the monitor doesn't reflect the latest saved rule. Saving the rule again retries the sync. Absent until the first attempt is recorded.
        :type monitor_status: AiGatewayMonitorStatus, optional

        :param monitor_status_checked_at: When the last attempt to sync the Datadog monitor finished. Absent until the first attempt is recorded.
        :type monitor_status_checked_at: datetime, optional

        :param monitor_status_reason: Why Datadog rejected the monitor change. Set only when ``monitor_status`` is ``rejected``.
        :type monitor_status_reason: str, optional

        :param monitor_tags: Tags added to the budget's Datadog monitor. Empty when there are none.
        :type monitor_tags: [str], optional

        :param name: Human-readable resource name.
        :type name: str

        :param reporting_summary: Health across all counters in the active accounting window. Includes hidden counters; contains no scope values or identities.
        :type reporting_summary: AiGatewayBudgetReportingSummary, optional

        :param scope_restricted: Whether provider or model scope metadata was withheld. Omit unchanged scope fields on an unrelated update to preserve their saved values.
        :type scope_restricted: bool

        :param scope_updated_at: Time when the budget's scope (its user, Team, tags, or selector values) last changed. Null if the scope
            has not changed since the budget was created. Send it back as ``expected_scope_updated_at`` , or send an empty
            string when it is null; the comparison uses millisecond precision, so a value that round-trips through a
            date type with millisecond precision still matches.
        :type scope_updated_at: datetime, none_type, optional

        :param selector: Dimension rules for a template budget. A nonempty selector creates independent counters for matched instances. Omit or pass an empty selector for a legacy fixed-scope budget.
        :type selector: [AiGatewayBudgetSelectorEntry], none_type, optional

        :param tags: Request tags that must match for the budget to apply.
        :type tags: AiGatewayBudgetTags

        :param team_id: Optional Datadog Team scope.
        :type team_id: UUID, optional

        :param updated_at: Time when the resource was last updated.
        :type updated_at: datetime

        :param user_id: User scope. Omitted when the budget is not user-scoped.
        :type user_id: UUID, optional

        :param warning_threshold: Fraction of capacity at which to issue a warning.
        :type warning_threshold: float

        :param window_end: End of the active accounting window.
        :type window_end: datetime

        :param window_policy: UTC accounting period for a budget.
        :type window_policy: AiGatewayBudgetWindowPolicy

        :param window_start: Start of the active accounting window.
        :type window_start: datetime
        """
        if monitor_status is not unset:
            kwargs["monitor_status"] = monitor_status
        if monitor_status_checked_at is not unset:
            kwargs["monitor_status_checked_at"] = monitor_status_checked_at
        if monitor_status_reason is not unset:
            kwargs["monitor_status_reason"] = monitor_status_reason
        if monitor_tags is not unset:
            kwargs["monitor_tags"] = monitor_tags
        if reporting_summary is not unset:
            kwargs["reporting_summary"] = reporting_summary
        if scope_updated_at is not unset:
            kwargs["scope_updated_at"] = scope_updated_at
        if selector is not unset:
            kwargs["selector"] = selector
        if team_id is not unset:
            kwargs["team_id"] = team_id
        if user_id is not unset:
            kwargs["user_id"] = user_id
        super().__init__(kwargs)

        self_.capacity_microcents = capacity_microcents
        self_.created_at = created_at
        self_.created_by = created_by
        self_.current_period_capacity_microcents = current_period_capacity_microcents
        self_.current_spend_microcents = current_spend_microcents
        self_.enabled = enabled
        self_.enforcement = enforcement
        self_.monitor_id = monitor_id
        self_.name = name
        self_.scope_restricted = scope_restricted
        self_.tags = tags
        self_.updated_at = updated_at
        self_.warning_threshold = warning_threshold
        self_.window_end = window_end
        self_.window_policy = window_policy
        self_.window_start = window_start
