# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.create_deployment_gate_evaluation_feedback_attributes import (
        CreateDeploymentGateEvaluationFeedbackAttributes,
    )
    from datadog_api_client.v2.model.deployment_gate_evaluation_feedback_request_data_type import (
        DeploymentGateEvaluationFeedbackRequestDataType,
    )
    from datadog_api_client.v2.model.create_deployment_gate_evaluation_feedback_with_verdict_attributes import (
        CreateDeploymentGateEvaluationFeedbackWithVerdictAttributes,
    )
    from datadog_api_client.v2.model.create_deployment_gate_evaluation_feedback_with_legacy_attributes import (
        CreateDeploymentGateEvaluationFeedbackWithLegacyAttributes,
    )


class CreateDeploymentGateEvaluationFeedbackData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.create_deployment_gate_evaluation_feedback_attributes import (
            CreateDeploymentGateEvaluationFeedbackAttributes,
        )
        from datadog_api_client.v2.model.deployment_gate_evaluation_feedback_request_data_type import (
            DeploymentGateEvaluationFeedbackRequestDataType,
        )

        return {
            "attributes": (CreateDeploymentGateEvaluationFeedbackAttributes,),
            "id": (str,),
            "type": (DeploymentGateEvaluationFeedbackRequestDataType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: Union[
            CreateDeploymentGateEvaluationFeedbackAttributes,
            CreateDeploymentGateEvaluationFeedbackWithVerdictAttributes,
            CreateDeploymentGateEvaluationFeedbackWithLegacyAttributes,
        ],
        type: DeploymentGateEvaluationFeedbackRequestDataType,
        id: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        JSON:API data payload for creating deployment gate evaluation feedback.

        :param attributes: Attributes for creating feedback on a deployment gate evaluation or one of its rule evaluations.
        :type attributes: CreateDeploymentGateEvaluationFeedbackAttributes

        :param id: Optional client-supplied JSON:API resource identifier. Ignored by the server; a new UUID is generated for the created feedback record.
        :type id: str, optional

        :param type: JSON:API type for creating deployment gate evaluation feedback.
        :type type: DeploymentGateEvaluationFeedbackRequestDataType
        """
        if id is not unset:
            kwargs["id"] = id
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
