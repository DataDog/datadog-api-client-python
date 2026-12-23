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
    from datadog_api_client.v2.model.deployment_gate_feedback_data import DeploymentGateFeedbackData


class DeploymentGateFeedbackResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.deployment_gate_feedback_data import DeploymentGateFeedbackData

        return {
            "data": (DeploymentGateFeedbackData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: DeploymentGateFeedbackData, **kwargs):
        """
        Response containing a single deployment gate evaluation feedback record.

        :param data: JSON:API deployment gate evaluation feedback resource.
        :type data: DeploymentGateFeedbackData
        """
        super().__init__(kwargs)

        self_.data = data
