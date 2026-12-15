# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_security_findings.v2.model.finding_notification_rule_finding_type import (
        FindingNotificationRuleFindingType,
    )


class FindingNotificationRuleScope(ModelNormal):
    validations = {
        "finding_types": {
            "min_items": 1,
        },
        "query": {
            "max_length": 6000,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client_security_findings.v2.model.finding_notification_rule_finding_type import (
            FindingNotificationRuleFindingType,
        )

        return {
            "finding_types": ([FindingNotificationRuleFindingType],),
            "query": (str,),
        }

    attribute_map = {
        "finding_types": "finding_types",
        "query": "query",
    }

    def __init__(
        self_, finding_types: List[FindingNotificationRuleFindingType], query: Union[str, UnsetType] = unset, **kwargs
    ):
        """
        The findings the rule sends notifications for, by finding types and an optional search query.

        :param finding_types: The finding types that the notification rule applies to. The rule matches any finding whose type is in the list. At least one is required, and each type may appear only once. Allowed values: ``api_security`` , ``attack_path`` , ``host_and_container_vulnerability`` , ``iac_misconfiguration`` , ``identity_risk`` , ``library_vulnerability`` , ``misconfiguration`` , ``runtime_code_vulnerability`` , ``secret`` , ``sensitive_data`` , ``static_code_vulnerability`` , and ``workload_activity``.
        :type finding_types: [FindingNotificationRuleFindingType]

        :param query: The search query following the findings search syntax. Severity can be filtered directly in the query, for example ``@severity:critical``. When empty, the rule matches all findings of the selected finding types. The ``@workflow.*`` and ``@_dd.*`` namespaces and the ``@compliance.evaluation`` and ``@status`` fields are not permitted. For a reference of available fields, see the `Security Findings schema documentation <https://docs.datadoghq.com/security/guide/findings-schema/>`_.
        :type query: str, optional
        """
        if query is not unset:
            kwargs["query"] = query
        super().__init__(kwargs)

        self_.finding_types = finding_types
