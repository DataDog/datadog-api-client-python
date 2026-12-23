"""
Update deployment gate evaluation feedback returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.deployment_gates_api import DeploymentGatesApi
from datadog_api_client.v2.model.deployment_gate_feedback_data_type import DeploymentGateFeedbackDataType
from datadog_api_client.v2.model.deployment_gate_feedback_legacy_value import DeploymentGateFeedbackLegacyValue
from datadog_api_client.v2.model.deployment_gate_feedback_verdict import DeploymentGateFeedbackVerdict
from datadog_api_client.v2.model.update_deployment_gate_evaluation_feedback_attributes import (
    UpdateDeploymentGateEvaluationFeedbackAttributes,
)
from datadog_api_client.v2.model.update_deployment_gate_evaluation_feedback_data import (
    UpdateDeploymentGateEvaluationFeedbackData,
)
from datadog_api_client.v2.model.update_deployment_gate_evaluation_feedback_request import (
    UpdateDeploymentGateEvaluationFeedbackRequest,
)
from uuid import UUID

body = UpdateDeploymentGateEvaluationFeedbackRequest(
    data=UpdateDeploymentGateEvaluationFeedbackData(
        id=UUID("4e1eac85-8c51-4e88-a05d-9fac2b1d4a04"),
        type=DeploymentGateFeedbackDataType.DEPLOYMENT_GATE_FEEDBACK,
        attributes=UpdateDeploymentGateEvaluationFeedbackAttributes(
            verdict=DeploymentGateFeedbackVerdict.INCORRECT,
            feedback=DeploymentGateFeedbackLegacyValue.FALSE_POSITIVE,
            comment="Confirmed as a real regression after checking error logs.",
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["update_deployment_gate_evaluation_feedback"] = True
with ApiClient(configuration) as api_client:
    api_instance = DeploymentGatesApi(api_client)
    response = api_instance.update_deployment_gate_evaluation_feedback(
        id=UUID("7853af70-e6bf-49d8-a6cc-1b9b50ef0537"),
        feedback_id=UUID("4e1eac85-8c51-4e88-a05d-9fac2b1d4a04"),
        body=body,
    )

    print(response)
