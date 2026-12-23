# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.deployment_gate_feedback_notification_kind import (
        DeploymentGateFeedbackNotificationKind,
    )
    from datadog_api_client.v2.model.deployment_gate_feedback_verdict import DeploymentGateFeedbackVerdict


class CreateDeploymentGateEvaluationFeedbackWithVerdictAttributes(ModelNormal):
    validations = {
        "comment": {
            "max_length": 2000,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.deployment_gate_feedback_notification_kind import (
            DeploymentGateFeedbackNotificationKind,
        )
        from datadog_api_client.v2.model.deployment_gate_feedback_verdict import DeploymentGateFeedbackVerdict

        return {
            "comment": (str,),
            "notification_kind": (DeploymentGateFeedbackNotificationKind,),
            "rule_evaluation_id": (UUID,),
            "verdict": (DeploymentGateFeedbackVerdict,),
        }

    attribute_map = {
        "comment": "comment",
        "notification_kind": "notification_kind",
        "rule_evaluation_id": "rule_evaluation_id",
        "verdict": "verdict",
    }

    def __init__(
        self_,
        verdict: DeploymentGateFeedbackVerdict,
        comment: Union[str, UnsetType] = unset,
        notification_kind: Union[DeploymentGateFeedbackNotificationKind, UnsetType] = unset,
        rule_evaluation_id: Union[UUID, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes for using ``verdict`` to create feedback on a deployment gate evaluation or one of its rule evaluations.

        :param comment: Optional free-text explanation for the verdict. The comment must be 2000 characters or fewer and must not contain NUL characters.
        :type comment: str, optional

        :param notification_kind: Notification context associated with the feedback.

            * ``blocking`` : A blocking gate evaluation failure.
            * ``dry_run`` : A gate evaluated in dry-run mode.
            * ``shadow`` : A shadow rule evaluation.
            * ``dry_run_rule_failure`` : A dry-run rule failure on an evaluation where the gate itself did not fail.
        :type notification_kind: DeploymentGateFeedbackNotificationKind, optional

        :param rule_evaluation_id: Rule evaluation UUID belonging to the gate evaluation. Omit for gate-level feedback.
        :type rule_evaluation_id: UUID, optional

        :param verdict: User verdict on whether the gate or rule evaluation outcome was correct.

            * ``correct`` : The evaluation outcome was accurate.
            * ``incorrect`` : The evaluation outcome was wrong (for example, a false positive or false negative).
        :type verdict: DeploymentGateFeedbackVerdict
        """
        if comment is not unset:
            kwargs["comment"] = comment
        if notification_kind is not unset:
            kwargs["notification_kind"] = notification_kind
        if rule_evaluation_id is not unset:
            kwargs["rule_evaluation_id"] = rule_evaluation_id
        super().__init__(kwargs)

        self_.verdict = verdict
