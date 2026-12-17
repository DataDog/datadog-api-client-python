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
    from datadog_api_client.v2.model.security_monitoring_rule_health_field_gates import (
        SecurityMonitoringRuleHealthFieldGates,
    )
    from datadog_api_client.v2.model.security_monitoring_rule_health_log_count import (
        SecurityMonitoringRuleHealthLogCount,
    )
    from datadog_api_client.v2.model.security_monitoring_rule_health_field_presence_status import (
        SecurityMonitoringRuleHealthFieldPresenceStatus,
    )


class SecurityMonitoringRuleHealthFieldPresence(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_monitoring_rule_health_field_gates import (
            SecurityMonitoringRuleHealthFieldGates,
        )
        from datadog_api_client.v2.model.security_monitoring_rule_health_log_count import (
            SecurityMonitoringRuleHealthLogCount,
        )
        from datadog_api_client.v2.model.security_monitoring_rule_health_field_presence_status import (
            SecurityMonitoringRuleHealthFieldPresenceStatus,
        )

        return {
            "field_name": (str,),
            "field_value": (str,),
            "gates": (SecurityMonitoringRuleHealthFieldGates,),
            "log_count": (int,),
            "log_counts": ([SecurityMonitoringRuleHealthLogCount],),
            "presence_rate": (float,),
            "presence_rate_change": (float, none_type),
            "scope": (str,),
            "status": (SecurityMonitoringRuleHealthFieldPresenceStatus,),
        }

    attribute_map = {
        "field_name": "fieldName",
        "field_value": "fieldValue",
        "gates": "gates",
        "log_count": "logCount",
        "log_counts": "logCounts",
        "presence_rate": "presenceRate",
        "presence_rate_change": "presenceRateChange",
        "scope": "scope",
        "status": "status",
    }

    def __init__(
        self_,
        field_name: str,
        presence_rate_change: Union[float, none_type],
        scope: str,
        status: SecurityMonitoringRuleHealthFieldPresenceStatus,
        field_value: Union[str, UnsetType] = unset,
        gates: Union[SecurityMonitoringRuleHealthFieldGates, UnsetType] = unset,
        log_count: Union[int, UnsetType] = unset,
        log_counts: Union[List[SecurityMonitoringRuleHealthLogCount], UnsetType] = unset,
        presence_rate: Union[float, UnsetType] = unset,
        **kwargs,
    ):
        """
        The presence of a field the rule's queries rely on, within a scope.

        :param field_name: The name of the field.
        :type field_name: str

        :param field_value: The field value the rule's query matches, as it appears in logs. Only present when the query matches a value.
        :type field_value: str, optional

        :param gates: The drift gates evaluated on the field, each ``true`` when the gate fired. Only present when
            ``includeFieldGates`` is ``true``.
        :type gates: SecurityMonitoringRuleHealthFieldGates, optional

        :param log_count: The number of logs containing the field in the latest evaluation. Only present when available.
        :type log_count: int, optional

        :param log_counts: The field's daily log counts over the last 30 days, in ascending date order. Days
            without data are omitted. Only present when ``includeLogCounts`` is ``true``.
        :type log_counts: [SecurityMonitoringRuleHealthLogCount], optional

        :param presence_rate: The rate at which the field is present in the scope's logs. Only present when available.
        :type presence_rate: float, optional

        :param presence_rate_change: The relative change between ``logCount`` and the field's 29-day baseline average log count,
            or ``null`` if either value is missing.
        :type presence_rate_change: float, none_type

        :param scope: The log scope the field presence is measured in, as a ``source`` , ``service`` , or ``@ocsf.class_uid``
            query, such as ``source:cloudtrail``.
        :type scope: str

        :param status: The presence status of a field.

            * ``MONITORING`` : no issue was found with the field.
            * ``DRIFTING`` : the field's log volume drifted from its baseline.
            * ``TRAILING_SILENCE`` : the field stopped appearing in recent logs.
            * ``NO_MATCHES`` : the field did not appear in any log of the period.
            * ``UNSUPPORTED`` : the field has no presence data.
        :type status: SecurityMonitoringRuleHealthFieldPresenceStatus
        """
        if field_value is not unset:
            kwargs["field_value"] = field_value
        if gates is not unset:
            kwargs["gates"] = gates
        if log_count is not unset:
            kwargs["log_count"] = log_count
        if log_counts is not unset:
            kwargs["log_counts"] = log_counts
        if presence_rate is not unset:
            kwargs["presence_rate"] = presence_rate
        super().__init__(kwargs)

        self_.field_name = field_name
        self_.presence_rate_change = presence_rate_change
        self_.scope = scope
        self_.status = status
