# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.update_deployment_gate_evaluation_feedback_data import (
        UpdateDeploymentGateEvaluationFeedbackData,
    )


class UpdateDeploymentGateEvaluationFeedbackRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.update_deployment_gate_evaluation_feedback_data import (
            UpdateDeploymentGateEvaluationFeedbackData,
        )

        return {
            "data": (UpdateDeploymentGateEvaluationFeedbackData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: UpdateDeploymentGateEvaluationFeedbackData, **kwargs):
        """
        Request payload for updating deployment gate evaluation feedback.

        :param data: JSON:API data payload for updating deployment gate evaluation feedback.
        :type data: UpdateDeploymentGateEvaluationFeedbackData
        """
        super().__init__(kwargs)

        self_.data = data
