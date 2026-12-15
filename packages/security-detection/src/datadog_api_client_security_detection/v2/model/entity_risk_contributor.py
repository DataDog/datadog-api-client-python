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
    from datadog_api_client_security_detection.v2.model.entity_risk_contributor_custom import (
        EntityRiskContributorCustom,
    )
    from datadog_api_client_security_detection.v2.model.security_entity_risk_score_attributes_severity import (
        SecurityEntityRiskScoreAttributesSeverity,
    )
    from datadog_api_client_security_detection.v2.model.entity_risk_contributor_type import EntityRiskContributorType


class EntityRiskContributor(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_security_detection.v2.model.entity_risk_contributor_custom import (
            EntityRiskContributorCustom,
        )
        from datadog_api_client_security_detection.v2.model.security_entity_risk_score_attributes_severity import (
            SecurityEntityRiskScoreAttributesSeverity,
        )
        from datadog_api_client_security_detection.v2.model.entity_risk_contributor_type import (
            EntityRiskContributorType,
        )

        return {
            "custom": (EntityRiskContributorCustom,),
            "finding_id": (str,),
            "last_seen_at": (int,),
            "rule_id": (str,),
            "rule_name": (str,),
            "severity": (SecurityEntityRiskScoreAttributesSeverity,),
            "signal_ids": ([str],),
            "type": (EntityRiskContributorType,),
        }

    attribute_map = {
        "custom": "custom",
        "finding_id": "finding_id",
        "last_seen_at": "last_seen_at",
        "rule_id": "rule_id",
        "rule_name": "rule_name",
        "severity": "severity",
        "signal_ids": "signal_ids",
        "type": "type",
    }

    def __init__(
        self_,
        custom: EntityRiskContributorCustom,
        last_seen_at: int,
        severity: SecurityEntityRiskScoreAttributesSeverity,
        type: EntityRiskContributorType,
        finding_id: Union[str, UnsetType] = unset,
        rule_id: Union[str, UnsetType] = unset,
        rule_name: Union[str, UnsetType] = unset,
        signal_ids: Union[List[str], UnsetType] = unset,
        **kwargs,
    ):
        """
        A single contributor to an entity's risk score.

        :param custom: Cloud SIEM-specific scoring fields for a single contributor.
        :type custom: EntityRiskContributorCustom

        :param finding_id: Identifier of the finding behind this contributor. Only set for misconfiguration and identity-risk contributors.
        :type finding_id: str, optional

        :param last_seen_at: Timestamp when the contributor was last seen (Unix milliseconds). For misconfiguration and identity-risk contributors, this value is the timestamp when the finding was first seen.
        :type last_seen_at: int

        :param rule_id: Identifier of the detection rule. Only set for detection-rule contributors.
        :type rule_id: str, optional

        :param rule_name: Name of the rule or policy behind this contributor.
        :type rule_name: str, optional

        :param severity: Severity level based on risk score
        :type severity: SecurityEntityRiskScoreAttributesSeverity

        :param signal_ids: Identifiers of the security signals behind this contributor. Only set for detection-rule contributors.
        :type signal_ids: [str], optional

        :param type: The contributor type.
        :type type: EntityRiskContributorType
        """
        if finding_id is not unset:
            kwargs["finding_id"] = finding_id
        if rule_id is not unset:
            kwargs["rule_id"] = rule_id
        if rule_name is not unset:
            kwargs["rule_name"] = rule_name
        if signal_ids is not unset:
            kwargs["signal_ids"] = signal_ids
        super().__init__(kwargs)

        self_.custom = custom
        self_.last_seen_at = last_seen_at
        self_.severity = severity
        self_.type = type
