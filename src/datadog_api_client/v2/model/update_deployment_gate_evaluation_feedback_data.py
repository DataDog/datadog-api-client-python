# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.update_deployment_gate_evaluation_feedback_attributes import (
        UpdateDeploymentGateEvaluationFeedbackAttributes,
    )
    from datadog_api_client.v2.model.deployment_gate_feedback_data_type import DeploymentGateFeedbackDataType


class UpdateDeploymentGateEvaluationFeedbackData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.update_deployment_gate_evaluation_feedback_attributes import (
            UpdateDeploymentGateEvaluationFeedbackAttributes,
        )
        from datadog_api_client.v2.model.deployment_gate_feedback_data_type import DeploymentGateFeedbackDataType

        return {
            "attributes": (UpdateDeploymentGateEvaluationFeedbackAttributes,),
            "id": (UUID,),
            "type": (DeploymentGateFeedbackDataType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: UpdateDeploymentGateEvaluationFeedbackAttributes,
        id: UUID,
        type: DeploymentGateFeedbackDataType,
        **kwargs,
    ):
        """
        JSON:API data payload for updating deployment gate evaluation feedback.

        :param attributes: Attributes for updating existing deployment gate evaluation feedback.
            At least one of ``verdict`` (or legacy ``feedback`` ) or ``comment`` must be provided.
        :type attributes: UpdateDeploymentGateEvaluationFeedbackAttributes

        :param id: Feedback UUID matching the ``feedback_id`` path parameter.
        :type id: UUID

        :param type: JSON:API type for deployment gate evaluation feedback.
        :type type: DeploymentGateFeedbackDataType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
