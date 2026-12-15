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
    from datadog_api_client_deployment_gates.v2.model.deployment_gate_rule_failure_evidence import (
        DeploymentGateRuleFailureEvidence,
    )
    from datadog_api_client_deployment_gates.v2.model.deployment_gate_rule_failure_monitor import (
        DeploymentGateRuleFailureMonitor,
    )
    from datadog_api_client_deployment_gates.v2.model.deployment_gate_rule_failure_narrative import (
        DeploymentGateRuleFailureNarrative,
    )


class DeploymentGateRuleFailures(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_deployment_gates.v2.model.deployment_gate_rule_failure_evidence import (
            DeploymentGateRuleFailureEvidence,
        )
        from datadog_api_client_deployment_gates.v2.model.deployment_gate_rule_failure_monitor import (
            DeploymentGateRuleFailureMonitor,
        )
        from datadog_api_client_deployment_gates.v2.model.deployment_gate_rule_failure_narrative import (
            DeploymentGateRuleFailureNarrative,
        )

        return {
            "evidence": ([DeploymentGateRuleFailureEvidence],),
            "evidence_truncated": (bool,),
            "faulty_apm_resources": ([str],),
            "monitors": ([DeploymentGateRuleFailureMonitor],),
            "narratives": ([DeploymentGateRuleFailureNarrative],),
            "relevant_signals": ([str],),
        }

    attribute_map = {
        "evidence": "evidence",
        "evidence_truncated": "evidence_truncated",
        "faulty_apm_resources": "faulty_apm_resources",
        "monitors": "monitors",
        "narratives": "narratives",
        "relevant_signals": "relevant_signals",
    }

    def __init__(
        self_,
        faulty_apm_resources: List[str],
        monitors: List[DeploymentGateRuleFailureMonitor],
        narratives: List[DeploymentGateRuleFailureNarrative],
        evidence: Union[List[DeploymentGateRuleFailureEvidence], UnsetType] = unset,
        evidence_truncated: Union[bool, UnsetType] = unset,
        relevant_signals: Union[List[str], UnsetType] = unset,
        **kwargs,
    ):
        """
        Rule failure details.

        :param evidence: Supporting evidence items for a Bits Deployment Analysis rule failure.
        :type evidence: [DeploymentGateRuleFailureEvidence], optional

        :param evidence_truncated: Whether ``evidence`` or ``relevant_signals`` were truncated to stay within response size limits.
        :type evidence_truncated: bool, optional

        :param faulty_apm_resources: Names of faulty APM resources.
        :type faulty_apm_resources: [str]

        :param monitors:
        :type monitors: [DeploymentGateRuleFailureMonitor]

        :param narratives:
        :type narratives: [DeploymentGateRuleFailureNarrative]

        :param relevant_signals: Summaries of the signals that Bits Deployment Analysis found relevant to the rule evaluation.
        :type relevant_signals: [str], optional
        """
        if evidence is not unset:
            kwargs["evidence"] = evidence
        if evidence_truncated is not unset:
            kwargs["evidence_truncated"] = evidence_truncated
        if relevant_signals is not unset:
            kwargs["relevant_signals"] = relevant_signals
        super().__init__(kwargs)

        self_.faulty_apm_resources = faulty_apm_resources
        self_.monitors = monitors
        self_.narratives = narratives
