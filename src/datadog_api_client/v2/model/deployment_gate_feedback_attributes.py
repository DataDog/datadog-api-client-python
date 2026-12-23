# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    none_type,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.deployment_gate_feedback_notification_kind import (
        DeploymentGateFeedbackNotificationKind,
    )
    from datadog_api_client.v2.model.deployment_gate_feedback_verdict import DeploymentGateFeedbackVerdict


class DeploymentGateFeedbackAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.deployment_gate_feedback_notification_kind import (
            DeploymentGateFeedbackNotificationKind,
        )
        from datadog_api_client.v2.model.deployment_gate_feedback_verdict import DeploymentGateFeedbackVerdict

        return {
            "classification": (str,),
            "comment": (str,),
            "dry_run": (bool,),
            "env": (str,),
            "gate_evaluation_id": (UUID,),
            "gate_id": (UUID, none_type),
            "is_own": (bool,),
            "notification_kind": (DeploymentGateFeedbackNotificationKind,),
            "outcome_status": (str,),
            "responded_at": (datetime,),
            "responder_uuid": (UUID,),
            "rule_evaluation_id": (UUID, none_type),
            "rule_id": (UUID, none_type),
            "rule_type": (str,),
            "service": (str,),
            "updated_at": (datetime, none_type),
            "verdict": (DeploymentGateFeedbackVerdict,),
            "version": (str,),
        }

    attribute_map = {
        "classification": "classification",
        "comment": "comment",
        "dry_run": "dry_run",
        "env": "env",
        "gate_evaluation_id": "gate_evaluation_id",
        "gate_id": "gate_id",
        "is_own": "is_own",
        "notification_kind": "notification_kind",
        "outcome_status": "outcome_status",
        "responded_at": "responded_at",
        "responder_uuid": "responder_uuid",
        "rule_evaluation_id": "rule_evaluation_id",
        "rule_id": "rule_id",
        "rule_type": "rule_type",
        "service": "service",
        "updated_at": "updated_at",
        "verdict": "verdict",
        "version": "version",
    }

    def __init__(
        self_,
        classification: str,
        comment: str,
        dry_run: bool,
        env: str,
        gate_evaluation_id: UUID,
        gate_id: Union[UUID, none_type],
        is_own: bool,
        notification_kind: DeploymentGateFeedbackNotificationKind,
        outcome_status: str,
        responded_at: datetime,
        responder_uuid: UUID,
        rule_evaluation_id: Union[UUID, none_type],
        rule_id: Union[UUID, none_type],
        rule_type: str,
        service: str,
        updated_at: Union[datetime, none_type],
        verdict: DeploymentGateFeedbackVerdict,
        version: str,
        **kwargs,
    ):
        """
        Attributes of a deployment gate evaluation feedback record.

        :param classification: Derived classification from the outcome and verdict ( ``true_positive`` , ``false_positive`` , ``true_negative`` ,
            or ``false_negative`` ). Empty on legacy records without an outcome snapshot.
        :type classification: str

        :param comment: Free-text comment provided with the feedback. Empty when no comment was supplied.
        :type comment: str

        :param dry_run: Whether the evaluated gate or rule was running in dry-run mode.
        :type dry_run: bool

        :param env: Environment evaluated by the deployment gate.
        :type env: str

        :param gate_evaluation_id: Gate evaluation UUID that this feedback targets.
        :type gate_evaluation_id: UUID

        :param gate_id: Configured deployment gate UUID. Null for just-in-time evaluations.
        :type gate_id: UUID, none_type

        :param is_own: Whether the feedback was submitted by the authenticated user. Only the author can edit their feedback.
        :type is_own: bool

        :param notification_kind: Notification context associated with the feedback.

            * ``blocking`` : A blocking gate evaluation failure.
            * ``dry_run`` : A gate evaluated in dry-run mode.
            * ``shadow`` : A shadow rule evaluation.
            * ``dry_run_rule_failure`` : A dry-run rule failure on an evaluation where the gate itself did not fail.
        :type notification_kind: DeploymentGateFeedbackNotificationKind

        :param outcome_status: Recorded evaluation outcome at the time of feedback ( ``pass`` or ``fail`` , or empty on legacy records without
            an outcome snapshot).
        :type outcome_status: str

        :param responded_at: Timestamp when the feedback was created.
        :type responded_at: datetime

        :param responder_uuid: UUID of the Datadog user who submitted the feedback.
        :type responder_uuid: UUID

        :param rule_evaluation_id: Rule evaluation UUID for per-rule feedback. Null for gate-level feedback.
        :type rule_evaluation_id: UUID, none_type

        :param rule_id: Configured deployment rule UUID. Null for gate-level feedback or just-in-time rule evaluations.
        :type rule_id: UUID, none_type

        :param rule_type: Rule type for per-rule feedback (for example, ``monitor`` , ``faulty_deployment_detection`` , or
            ``bits_deployment_analysis`` ). Empty for gate-level feedback.
        :type rule_type: str

        :param service: Service evaluated by the deployment gate.
        :type service: str

        :param updated_at: Timestamp when the feedback was last updated. Null if never updated.
        :type updated_at: datetime, none_type

        :param verdict: User verdict on whether the gate or rule evaluation outcome was correct.

            * ``correct`` : The evaluation outcome was accurate.
            * ``incorrect`` : The evaluation outcome was wrong (for example, a false positive or false negative).
        :type verdict: DeploymentGateFeedbackVerdict

        :param version: Evaluated deployment version. Empty when no version was provided.
        :type version: str
        """
        super().__init__(kwargs)

        self_.classification = classification
        self_.comment = comment
        self_.dry_run = dry_run
        self_.env = env
        self_.gate_evaluation_id = gate_evaluation_id
        self_.gate_id = gate_id
        self_.is_own = is_own
        self_.notification_kind = notification_kind
        self_.outcome_status = outcome_status
        self_.responded_at = responded_at
        self_.responder_uuid = responder_uuid
        self_.rule_evaluation_id = rule_evaluation_id
        self_.rule_id = rule_id
        self_.rule_type = rule_type
        self_.service = service
        self_.updated_at = updated_at
        self_.verdict = verdict
        self_.version = version
