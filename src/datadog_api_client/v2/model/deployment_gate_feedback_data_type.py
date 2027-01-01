# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class DeploymentGateFeedbackDataType(ModelSimple):
    """
    JSON:API type for deployment gate evaluation feedback.

    :param value: If omitted defaults to "deployment_gate_feedback". Must be one of ["deployment_gate_feedback"].
    :type value: str
    """

    allowed_values = {
        "deployment_gate_feedback",
    }
    DEPLOYMENT_GATE_FEEDBACK: ClassVar["DeploymentGateFeedbackDataType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


DeploymentGateFeedbackDataType.DEPLOYMENT_GATE_FEEDBACK = DeploymentGateFeedbackDataType("deployment_gate_feedback")
