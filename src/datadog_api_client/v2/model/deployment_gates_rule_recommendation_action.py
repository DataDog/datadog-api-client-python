# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class DeploymentGatesRuleRecommendationAction(ModelSimple):
    """
    The suggested follow-up action.
        - `rollback`: Roll the deployment back.
        - `roll_forward`: Keep the deployment and ship a fix forward.
        - `none`: No appropriate follow-up could be identified.

    :param value: Must be one of ["rollback", "roll_forward", "none"].
    :type value: str
    """

    allowed_values = {
        "rollback",
        "roll_forward",
        "none",
    }
    ROLLBACK: ClassVar["DeploymentGatesRuleRecommendationAction"]
    ROLL_FORWARD: ClassVar["DeploymentGatesRuleRecommendationAction"]
    NONE: ClassVar["DeploymentGatesRuleRecommendationAction"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


DeploymentGatesRuleRecommendationAction.ROLLBACK = DeploymentGatesRuleRecommendationAction("rollback")
DeploymentGatesRuleRecommendationAction.ROLL_FORWARD = DeploymentGatesRuleRecommendationAction("roll_forward")
DeploymentGatesRuleRecommendationAction.NONE = DeploymentGatesRuleRecommendationAction("none")
