# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class DeploymentGateEvaluationFeedbackRequestDataType(ModelSimple):
    """
    JSON:API type for creating deployment gate evaluation feedback.

    :param value: If omitted defaults to "gate_evaluation_feedback". Must be one of ["gate_evaluation_feedback"].
    :type value: str
    """

    allowed_values = {
        "gate_evaluation_feedback",
    }
    GATE_EVALUATION_FEEDBACK: ClassVar["DeploymentGateEvaluationFeedbackRequestDataType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


DeploymentGateEvaluationFeedbackRequestDataType.GATE_EVALUATION_FEEDBACK = (
    DeploymentGateEvaluationFeedbackRequestDataType("gate_evaluation_feedback")
)
