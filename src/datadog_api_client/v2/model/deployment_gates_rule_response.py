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
    from datadog_api_client.v2.model.deployment_gate_rule_failure_evidence import DeploymentGateRuleFailureEvidence
    from datadog_api_client.v2.model.deployment_gates_rule_recommendation import DeploymentGatesRuleRecommendation
    from datadog_api_client.v2.model.deployment_gates_rule_root_cause import DeploymentGatesRuleRootCause
    from datadog_api_client.v2.model.deployment_gates_evaluation_result_response_attributes_gate_status import (
        DeploymentGatesEvaluationResultResponseAttributesGateStatus,
    )
    from datadog_api_client.v2.model.deployment_gates_rule_code_change_root_cause import (
        DeploymentGatesRuleCodeChangeRootCause,
    )
    from datadog_api_client.v2.model.deployment_gates_rule_infra_root_cause import DeploymentGatesRuleInfraRootCause
    from datadog_api_client.v2.model.deployment_gates_rule_service_root_cause import DeploymentGatesRuleServiceRootCause


class DeploymentGatesRuleResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.deployment_gate_rule_failure_evidence import DeploymentGateRuleFailureEvidence
        from datadog_api_client.v2.model.deployment_gates_rule_recommendation import DeploymentGatesRuleRecommendation
        from datadog_api_client.v2.model.deployment_gates_rule_root_cause import DeploymentGatesRuleRootCause
        from datadog_api_client.v2.model.deployment_gates_evaluation_result_response_attributes_gate_status import (
            DeploymentGatesEvaluationResultResponseAttributesGateStatus,
        )

        return {
            "dry_run": (bool,),
            "evidence": ([DeploymentGateRuleFailureEvidence],),
            "name": (str,),
            "reason": (str,),
            "recommendation": (DeploymentGatesRuleRecommendation,),
            "relevant_signals": ([str],),
            "root_cause": ([DeploymentGatesRuleRootCause],),
            "status": (DeploymentGatesEvaluationResultResponseAttributesGateStatus,),
        }

    attribute_map = {
        "dry_run": "dry_run",
        "evidence": "evidence",
        "name": "name",
        "reason": "reason",
        "recommendation": "recommendation",
        "relevant_signals": "relevant_signals",
        "root_cause": "root_cause",
        "status": "status",
    }

    def __init__(
        self_,
        dry_run: Union[bool, UnsetType] = unset,
        evidence: Union[List[DeploymentGateRuleFailureEvidence], UnsetType] = unset,
        name: Union[str, UnsetType] = unset,
        reason: Union[str, UnsetType] = unset,
        recommendation: Union[DeploymentGatesRuleRecommendation, UnsetType] = unset,
        relevant_signals: Union[List[str], UnsetType] = unset,
        root_cause: Union[
            List[
                Union[
                    DeploymentGatesRuleRootCause,
                    DeploymentGatesRuleCodeChangeRootCause,
                    DeploymentGatesRuleInfraRootCause,
                    DeploymentGatesRuleServiceRootCause,
                ]
            ],
            UnsetType,
        ] = unset,
        status: Union[DeploymentGatesEvaluationResultResponseAttributesGateStatus, UnsetType] = unset,
        **kwargs,
    ):
        """
        The result of a single rule evaluation.

        :param dry_run: Whether this rule was evaluated in dry-run mode.
        :type dry_run: bool, optional

        :param evidence: Supporting evidence items for a Bits Deployment Analysis rule failure.
        :type evidence: [DeploymentGateRuleFailureEvidence], optional

        :param name: The name of the rule.
        :type name: str, optional

        :param reason: The reason for the rule result, if applicable.
        :type reason: str, optional

        :param recommendation: The follow-up action suggested for a failed Bits Deployment Analysis rule.
            Only set when a Bits Deployment Analysis rule fails, including in dry-run mode.
            Recommendations from dry-run rules or gates are informational; check both
            the rule-level and gate-level ``dry_run`` flags before acting on the action.
        :type recommendation: DeploymentGatesRuleRecommendation, optional

        :param relevant_signals: Summaries of the signals that Bits Deployment Analysis found relevant to the rule evaluation.
        :type relevant_signals: [str], optional

        :param root_cause: The causes of a failed Bits Deployment Analysis rule, as attributed by the evaluation.
            Only set when a Bits Deployment Analysis rule fails and names at least one cause.
        :type root_cause: [DeploymentGatesRuleRootCause], optional

        :param status: The recorded result of a gate or rule evaluation.

            * ``in_progress`` : The evaluation is still running.
            * ``pass`` : All rules passed successfully.
            * ``fail`` : One or more rules did not pass.
        :type status: DeploymentGatesEvaluationResultResponseAttributesGateStatus, optional
        """
        if dry_run is not unset:
            kwargs["dry_run"] = dry_run
        if evidence is not unset:
            kwargs["evidence"] = evidence
        if name is not unset:
            kwargs["name"] = name
        if reason is not unset:
            kwargs["reason"] = reason
        if recommendation is not unset:
            kwargs["recommendation"] = recommendation
        if relevant_signals is not unset:
            kwargs["relevant_signals"] = relevant_signals
        if root_cause is not unset:
            kwargs["root_cause"] = root_cause
        if status is not unset:
            kwargs["status"] = status
        super().__init__(kwargs)
