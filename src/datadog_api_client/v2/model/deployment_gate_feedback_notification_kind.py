# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class DeploymentGateFeedbackNotificationKind(ModelSimple):
    """
    Notification context associated with the feedback.
        - `blocking`: A blocking gate evaluation failure.
        - `dry_run`: A gate evaluated in dry-run mode.
        - `shadow`: A shadow rule evaluation.
        - `dry_run_rule_failure`: A dry-run rule failure on an evaluation where the gate itself did not fail.

    :param value: Must be one of ["blocking", "dry_run", "shadow", "dry_run_rule_failure"].
    :type value: str
    """

    allowed_values = {
        "blocking",
        "dry_run",
        "shadow",
        "dry_run_rule_failure",
    }
    BLOCKING: ClassVar["DeploymentGateFeedbackNotificationKind"]
    DRY_RUN: ClassVar["DeploymentGateFeedbackNotificationKind"]
    SHADOW: ClassVar["DeploymentGateFeedbackNotificationKind"]
    DRY_RUN_RULE_FAILURE: ClassVar["DeploymentGateFeedbackNotificationKind"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


DeploymentGateFeedbackNotificationKind.BLOCKING = DeploymentGateFeedbackNotificationKind("blocking")
DeploymentGateFeedbackNotificationKind.DRY_RUN = DeploymentGateFeedbackNotificationKind("dry_run")
DeploymentGateFeedbackNotificationKind.SHADOW = DeploymentGateFeedbackNotificationKind("shadow")
DeploymentGateFeedbackNotificationKind.DRY_RUN_RULE_FAILURE = DeploymentGateFeedbackNotificationKind(
    "dry_run_rule_failure"
)
