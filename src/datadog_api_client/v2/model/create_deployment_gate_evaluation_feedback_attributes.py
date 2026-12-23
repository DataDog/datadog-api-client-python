# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelComposed,
    cached_property,
)


class CreateDeploymentGateEvaluationFeedbackAttributes(ModelComposed):
    def __init__(self, **kwargs):
        """
        Attributes for creating feedback on a deployment gate evaluation or one of its rule evaluations.

        :param comment: Optional free-text explanation for the verdict. The comment must be 2000 characters or fewer and must not contain NUL characters.
        :type comment: str, optional

        :param notification_kind: Notification context associated with the feedback.
            - `blocking`: A blocking gate evaluation failure.
            - `dry_run`: A gate evaluated in dry-run mode.
            - `shadow`: A shadow rule evaluation.
            - `dry_run_rule_failure`: A dry-run rule failure on an evaluation where the gate itself did not fail.
        :type notification_kind: DeploymentGateFeedbackNotificationKind, optional

        :param rule_evaluation_id: Rule evaluation UUID belonging to the gate evaluation. Omit for gate-level feedback.
        :type rule_evaluation_id: UUID, optional

        :param verdict: User verdict on whether the gate or rule evaluation outcome was correct.
            - `correct`: The evaluation outcome was accurate.
            - `incorrect`: The evaluation outcome was wrong (for example, a false positive or false negative).
        :type verdict: DeploymentGateFeedbackVerdict

        :param feedback: Legacy feedback alias accepted when `verdict` is omitted.
            - `accurate`: Maps to `correct`.
            - `false_positive`: Maps to `incorrect`.
        :type feedback: DeploymentGateFeedbackLegacyValue
        """
        super().__init__(kwargs)

    @cached_property
    def _composed_schemas(_):
        # we need this here to make our import statements work
        # we must store _composed_schemas in here so the code is only run
        # when we invoke this method. If we kept this at the class
        # level we would get an error because the class level
        # code would be run when this module is imported, and these composed
        # classes don't exist yet because their module has not finished
        # loading
        from datadog_api_client.v2.model.create_deployment_gate_evaluation_feedback_with_verdict_attributes import (
            CreateDeploymentGateEvaluationFeedbackWithVerdictAttributes,
        )
        from datadog_api_client.v2.model.create_deployment_gate_evaluation_feedback_with_legacy_attributes import (
            CreateDeploymentGateEvaluationFeedbackWithLegacyAttributes,
        )

        return {
            "oneOf": [
                CreateDeploymentGateEvaluationFeedbackWithVerdictAttributes,
                CreateDeploymentGateEvaluationFeedbackWithLegacyAttributes,
            ],
        }
