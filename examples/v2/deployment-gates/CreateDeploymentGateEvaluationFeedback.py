"""
Create deployment gate evaluation feedback returns "Created" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.deployment_gates_api import DeploymentGatesApi
from datadog_api_client.v2.model.create_deployment_gate_evaluation_feedback_data import (
    CreateDeploymentGateEvaluationFeedbackData,
)
from datadog_api_client.v2.model.create_deployment_gate_evaluation_feedback_request import (
    CreateDeploymentGateEvaluationFeedbackRequest,
)
from datadog_api_client.v2.model.create_deployment_gate_evaluation_feedback_with_verdict_attributes import (
    CreateDeploymentGateEvaluationFeedbackWithVerdictAttributes,
)
from datadog_api_client.v2.model.deployment_gate_evaluation_feedback_request_data_type import (
    DeploymentGateEvaluationFeedbackRequestDataType,
)
from datadog_api_client.v2.model.deployment_gate_feedback_notification_kind import (
    DeploymentGateFeedbackNotificationKind,
)
from datadog_api_client.v2.model.deployment_gate_feedback_verdict import DeploymentGateFeedbackVerdict
from uuid import UUID

body = CreateDeploymentGateEvaluationFeedbackRequest(
    data=CreateDeploymentGateEvaluationFeedbackData(
        id="9f3c7e12-4a8b-4d6e-91c2-3b5a7d9e0f12",
        type=DeploymentGateEvaluationFeedbackRequestDataType.GATE_EVALUATION_FEEDBACK,
        attributes=CreateDeploymentGateEvaluationFeedbackWithVerdictAttributes(
            verdict=DeploymentGateFeedbackVerdict.INCORRECT,
            rule_evaluation_id=UUID("2c9c8b63-6a3f-4c66-8e3b-7d8a0f9b2e02"),
            comment="Monitor fired due to a planned load test rather than a deployment regression.",
            notification_kind=DeploymentGateFeedbackNotificationKind.BLOCKING,
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["create_deployment_gate_evaluation_feedback"] = True
with ApiClient(configuration) as api_client:
    api_instance = DeploymentGatesApi(api_client)
    response = api_instance.create_deployment_gate_evaluation_feedback(
        id=UUID("7853af70-e6bf-49d8-a6cc-1b9b50ef0537"), body=body
    )

    print(response)
