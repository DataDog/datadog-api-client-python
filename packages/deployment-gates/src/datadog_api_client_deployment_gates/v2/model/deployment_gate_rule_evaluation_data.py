# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client_deployment_gates.v2.model.deployment_gate_rule_evaluation_attributes import (
        DeploymentGateRuleEvaluationAttributes,
    )
    from datadog_api_client_deployment_gates.v2.model.deployment_gate_rule_evaluation_data_type import (
        DeploymentGateRuleEvaluationDataType,
    )


class DeploymentGateRuleEvaluationData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_deployment_gates.v2.model.deployment_gate_rule_evaluation_attributes import (
            DeploymentGateRuleEvaluationAttributes,
        )
        from datadog_api_client_deployment_gates.v2.model.deployment_gate_rule_evaluation_data_type import (
            DeploymentGateRuleEvaluationDataType,
        )

        return {
            "attributes": (DeploymentGateRuleEvaluationAttributes,),
            "id": (UUID,),
            "type": (DeploymentGateRuleEvaluationDataType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: DeploymentGateRuleEvaluationAttributes,
        id: UUID,
        type: DeploymentGateRuleEvaluationDataType,
        **kwargs,
    ):
        """
        JSON:API deployment gate rule evaluation resource.

        :param attributes: Attributes of a deployment gate rule evaluation.
        :type attributes: DeploymentGateRuleEvaluationAttributes

        :param id: Rule evaluation UUID.
        :type id: UUID

        :param type: JSON:API type for a deployment gate rule evaluation.
        :type type: DeploymentGateRuleEvaluationDataType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
