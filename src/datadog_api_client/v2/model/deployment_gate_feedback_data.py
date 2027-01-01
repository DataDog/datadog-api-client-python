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
    from datadog_api_client.v2.model.deployment_gate_feedback_attributes import DeploymentGateFeedbackAttributes
    from datadog_api_client.v2.model.deployment_gate_feedback_data_type import DeploymentGateFeedbackDataType


class DeploymentGateFeedbackData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.deployment_gate_feedback_attributes import DeploymentGateFeedbackAttributes
        from datadog_api_client.v2.model.deployment_gate_feedback_data_type import DeploymentGateFeedbackDataType

        return {
            "attributes": (DeploymentGateFeedbackAttributes,),
            "id": (UUID,),
            "type": (DeploymentGateFeedbackDataType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_, attributes: DeploymentGateFeedbackAttributes, id: UUID, type: DeploymentGateFeedbackDataType, **kwargs
    ):
        """
        JSON:API deployment gate evaluation feedback resource.

        :param attributes: Attributes of a deployment gate evaluation feedback record.
        :type attributes: DeploymentGateFeedbackAttributes

        :param id: Deployment gate feedback UUID.
        :type id: UUID

        :param type: JSON:API type for deployment gate evaluation feedback.
        :type type: DeploymentGateFeedbackDataType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
