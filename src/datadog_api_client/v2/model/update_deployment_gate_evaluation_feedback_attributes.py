# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    none_type,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.deployment_gate_feedback_legacy_value import DeploymentGateFeedbackLegacyValue
    from datadog_api_client.v2.model.deployment_gate_feedback_verdict import DeploymentGateFeedbackVerdict


class UpdateDeploymentGateEvaluationFeedbackAttributes(ModelNormal):
    validations = {
        "comment": {
            "max_length": 2000,
        },
    }

    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.deployment_gate_feedback_legacy_value import DeploymentGateFeedbackLegacyValue
        from datadog_api_client.v2.model.deployment_gate_feedback_verdict import DeploymentGateFeedbackVerdict

        return {
            "comment": (str, none_type),
            "feedback": (DeploymentGateFeedbackLegacyValue,),
            "verdict": (DeploymentGateFeedbackVerdict,),
        }

    attribute_map = {
        "comment": "comment",
        "feedback": "feedback",
        "verdict": "verdict",
    }

    def __init__(
        self_,
        comment: Union[str, none_type, UnsetType] = unset,
        feedback: Union[DeploymentGateFeedbackLegacyValue, UnsetType] = unset,
        verdict: Union[DeploymentGateFeedbackVerdict, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes for updating existing deployment gate evaluation feedback.
        At least one of ``verdict`` (or legacy ``feedback`` ) or ``comment`` must be provided.

        :param comment: Updated free-text comment. The comment must be 2000 characters or fewer and must not contain NUL characters.
            Pass an empty string to clear the existing comment. Omit the field or pass ``null`` to leave the comment unchanged.
        :type comment: str, none_type, optional

        :param feedback: Legacy feedback alias accepted when ``verdict`` is omitted.

            * ``accurate`` : Maps to ``correct``.
            * ``false_positive`` : Maps to ``incorrect``.
        :type feedback: DeploymentGateFeedbackLegacyValue, optional

        :param verdict: User verdict on whether the gate or rule evaluation outcome was correct.

            * ``correct`` : The evaluation outcome was accurate.
            * ``incorrect`` : The evaluation outcome was wrong (for example, a false positive or false negative).
        :type verdict: DeploymentGateFeedbackVerdict, optional
        """
        if comment is not unset:
            kwargs["comment"] = comment
        if feedback is not unset:
            kwargs["feedback"] = feedback
        if verdict is not unset:
            kwargs["verdict"] = verdict
        super().__init__(kwargs)
