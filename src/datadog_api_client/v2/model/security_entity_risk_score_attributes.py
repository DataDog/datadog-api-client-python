# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.security_entity_config_risks import SecurityEntityConfigRisks
    from datadog_api_client.v2.model.security_entity_metadata import SecurityEntityMetadata
    from datadog_api_client.v2.model.security_entity_identity_attributes import SecurityEntityIdentityAttributes
    from datadog_api_client.v2.model.security_entity_risk_score_attributes_severity import (
        SecurityEntityRiskScoreAttributesSeverity,
    )


class SecurityEntityRiskScoreAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_entity_config_risks import SecurityEntityConfigRisks
        from datadog_api_client.v2.model.security_entity_metadata import SecurityEntityMetadata
        from datadog_api_client.v2.model.security_entity_identity_attributes import SecurityEntityIdentityAttributes
        from datadog_api_client.v2.model.security_entity_risk_score_attributes_severity import (
            SecurityEntityRiskScoreAttributesSeverity,
        )

        return {
            "account_ids": ([str],),
            "base_risk_score": (float,),
            "child_entity_count": (int,),
            "config_risks": (SecurityEntityConfigRisks,),
            "entity_metadata": (SecurityEntityMetadata,),
            "entity_name": (str,),
            "entity_providers": ([str],),
            "entity_roles": ([str],),
            "entity_sub_types": ([str],),
            "entity_type": (str,),
            "entity_types": ([str],),
            "first_detected": (int,),
            "identity_attributes": (SecurityEntityIdentityAttributes,),
            "last_activity_title": (str,),
            "last_detected": (int,),
            "resolved_entity_id": (str,),
            "resolved_entity_name": (str,),
            "resource_i_ds": ([str],),
            "risk_score": (float,),
            "risk_score_evolution": (float,),
            "severity": (SecurityEntityRiskScoreAttributesSeverity,),
            "signals_detected": (int,),
            "top_contributor_names": ([str],),
            "top_contributor_scores": ([float],),
        }

    attribute_map = {
        "account_ids": "accountIds",
        "base_risk_score": "baseRiskScore",
        "child_entity_count": "childEntityCount",
        "config_risks": "configRisks",
        "entity_metadata": "entityMetadata",
        "entity_name": "entityName",
        "entity_providers": "entityProviders",
        "entity_roles": "entityRoles",
        "entity_sub_types": "entitySubTypes",
        "entity_type": "entityType",
        "entity_types": "entityTypes",
        "first_detected": "firstDetected",
        "identity_attributes": "identityAttributes",
        "last_activity_title": "lastActivityTitle",
        "last_detected": "lastDetected",
        "resolved_entity_id": "resolvedEntityID",
        "resolved_entity_name": "resolvedEntityName",
        "resource_i_ds": "resourceIDs",
        "risk_score": "riskScore",
        "risk_score_evolution": "riskScoreEvolution",
        "severity": "severity",
        "signals_detected": "signalsDetected",
        "top_contributor_names": "topContributorNames",
        "top_contributor_scores": "topContributorScores",
    }

    def __init__(
        self_,
        account_ids: List[str],
        config_risks: SecurityEntityConfigRisks,
        entity_metadata: SecurityEntityMetadata,
        entity_providers: List[str],
        entity_sub_types: List[str],
        first_detected: int,
        last_activity_title: str,
        last_detected: int,
        risk_score: float,
        risk_score_evolution: float,
        severity: SecurityEntityRiskScoreAttributesSeverity,
        signals_detected: int,
        base_risk_score: Union[float, UnsetType] = unset,
        child_entity_count: Union[int, UnsetType] = unset,
        entity_name: Union[str, UnsetType] = unset,
        entity_roles: Union[List[str], UnsetType] = unset,
        entity_type: Union[str, UnsetType] = unset,
        entity_types: Union[List[str], UnsetType] = unset,
        identity_attributes: Union[SecurityEntityIdentityAttributes, UnsetType] = unset,
        resolved_entity_id: Union[str, UnsetType] = unset,
        resolved_entity_name: Union[str, UnsetType] = unset,
        resource_i_ds: Union[List[str], UnsetType] = unset,
        top_contributor_names: Union[List[str], UnsetType] = unset,
        top_contributor_scores: Union[List[float], UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes of an entity risk score.

        :param account_ids: Cloud account IDs associated with the entity.
        :type account_ids: [str]

        :param base_risk_score: Pre-modifier risk score, before any entity-level multipliers are applied.
        :type base_risk_score: float, optional

        :param child_entity_count: Number of raw entities collapsed under this resolved identity. Absent on unresolved rows.
        :type child_entity_count: int, optional

        :param config_risks: Configuration risks associated with the entity
        :type config_risks: SecurityEntityConfigRisks

        :param entity_metadata: Metadata about the entity from cloud providers
        :type entity_metadata: SecurityEntityMetadata

        :param entity_name: Human-readable name of the entity.
        :type entity_name: str, optional

        :param entity_providers: Cloud providers associated with the entity.
        :type entity_providers: [str]

        :param entity_roles: Roles associated with the entity.
        :type entity_roles: [str], optional

        :param entity_sub_types: Sub-types associated with the entity.
        :type entity_sub_types: [str]

        :param entity_type: Type of the entity (for example, aws_iam_user, aws_ec2_instance).
        :type entity_type: str, optional

        :param entity_types: All types associated with the entity.
        :type entity_types: [str], optional

        :param first_detected: Timestamp when the entity was first detected (Unix milliseconds).
        :type first_detected: int

        :param identity_attributes: Identity-provider attributes associated with the entity.
            Every field is optional and only present when the underlying identity source provides it.
            Array-valued fields can hold multiple values when several identity sources map to the same entity.
        :type identity_attributes: SecurityEntityIdentityAttributes, optional

        :param last_activity_title: Title of the most recent signal detected for this entity.
        :type last_activity_title: str

        :param last_detected: Timestamp when the entity was last detected (Unix milliseconds).
        :type last_detected: int

        :param resolved_entity_id: Grouping key for entities resolved against an identity provider.
            Set to the resolved identity (for example, an email address) for grouped rows,
            and absent for unresolved entities.
        :type resolved_entity_id: str, optional

        :param resolved_entity_name: Human-readable name of the resolved identity, when the row represents a group of entities collapsed under a single identity.
        :type resolved_entity_name: str, optional

        :param resource_i_ds: Identifiers of the cloud resources tied to the entity, collected from its security signals and from its misconfiguration and identity-risk findings. Omitted when the entity has no linked resources.
        :type resource_i_ds: [str], optional

        :param risk_score: Current risk score for the entity.
        :type risk_score: float

        :param risk_score_evolution: Change in risk score compared to previous period.
        :type risk_score_evolution: float

        :param severity: Severity level based on risk score
        :type severity: SecurityEntityRiskScoreAttributesSeverity

        :param signals_detected: Number of risk-contributing security signals detected for this entity.
        :type signals_detected: int

        :param top_contributor_names: Names of the top contributing entities, ordered by contribution. Populated only in grouped-mode responses.
        :type top_contributor_names: [str], optional

        :param top_contributor_scores: Risk scores of the top contributing entities, aligned by index with the top contributor names. Populated only in grouped-mode responses.
        :type top_contributor_scores: [float], optional
        """
        if base_risk_score is not unset:
            kwargs["base_risk_score"] = base_risk_score
        if child_entity_count is not unset:
            kwargs["child_entity_count"] = child_entity_count
        if entity_name is not unset:
            kwargs["entity_name"] = entity_name
        if entity_roles is not unset:
            kwargs["entity_roles"] = entity_roles
        if entity_type is not unset:
            kwargs["entity_type"] = entity_type
        if entity_types is not unset:
            kwargs["entity_types"] = entity_types
        if identity_attributes is not unset:
            kwargs["identity_attributes"] = identity_attributes
        if resolved_entity_id is not unset:
            kwargs["resolved_entity_id"] = resolved_entity_id
        if resolved_entity_name is not unset:
            kwargs["resolved_entity_name"] = resolved_entity_name
        if resource_i_ds is not unset:
            kwargs["resource_i_ds"] = resource_i_ds
        if top_contributor_names is not unset:
            kwargs["top_contributor_names"] = top_contributor_names
        if top_contributor_scores is not unset:
            kwargs["top_contributor_scores"] = top_contributor_scores
        super().__init__(kwargs)

        self_.account_ids = account_ids
        self_.config_risks = config_risks
        self_.entity_metadata = entity_metadata
        self_.entity_providers = entity_providers
        self_.entity_sub_types = entity_sub_types
        self_.first_detected = first_detected
        self_.last_activity_title = last_activity_title
        self_.last_detected = last_detected
        self_.risk_score = risk_score
        self_.risk_score_evolution = risk_score_evolution
        self_.severity = severity
        self_.signals_detected = signals_detected
