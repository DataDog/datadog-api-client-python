# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class DeploymentGateFeedbackVerdict(ModelSimple):
    """
    User verdict on whether the gate or rule evaluation outcome was correct.
        - `correct`: The evaluation outcome was accurate.
        - `incorrect`: The evaluation outcome was wrong (for example, a false positive or false negative).

    :param value: Must be one of ["correct", "incorrect"].
    :type value: str
    """

    allowed_values = {
        "correct",
        "incorrect",
    }
    CORRECT: ClassVar["DeploymentGateFeedbackVerdict"]
    INCORRECT: ClassVar["DeploymentGateFeedbackVerdict"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


DeploymentGateFeedbackVerdict.CORRECT = DeploymentGateFeedbackVerdict("correct")
DeploymentGateFeedbackVerdict.INCORRECT = DeploymentGateFeedbackVerdict("incorrect")
