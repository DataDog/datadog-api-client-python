# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.deployment_gates_rule_recommendation_action import (
        DeploymentGatesRuleRecommendationAction,
    )


class DeploymentGatesRuleRecommendation(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.deployment_gates_rule_recommendation_action import (
            DeploymentGatesRuleRecommendationAction,
        )

        return {
            "action": (DeploymentGatesRuleRecommendationAction,),
            "rationale": (str,),
        }

    attribute_map = {
        "action": "action",
        "rationale": "rationale",
    }

    def __init__(self_, action: DeploymentGatesRuleRecommendationAction, rationale: str, **kwargs):
        """
        The follow-up action suggested for a failed Bits Deployment Analysis rule.
        Only set when a Bits Deployment Analysis rule fails, including in dry-run mode.
        Recommendations from dry-run rules or gates are informational; check both
        the rule-level and gate-level ``dry_run`` flags before acting on the action.

        :param action: The suggested follow-up action.

            * ``rollback`` : Roll the deployment back.
            * ``roll_forward`` : Keep the deployment and ship a fix forward.
            * ``none`` : No appropriate follow-up could be identified.
        :type action: DeploymentGatesRuleRecommendationAction

        :param rationale: Why the action is recommended.
        :type rationale: str
        """
        super().__init__(kwargs)

        self_.action = action
        self_.rationale = rationale
