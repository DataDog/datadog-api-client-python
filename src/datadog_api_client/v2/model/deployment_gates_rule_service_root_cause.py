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
    from datadog_api_client.v2.model.deployment_gates_rule_service_root_cause_type import (
        DeploymentGatesRuleServiceRootCauseType,
    )


class DeploymentGatesRuleServiceRootCause(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.deployment_gates_rule_service_root_cause_type import (
            DeploymentGatesRuleServiceRootCauseType,
        )

        return {
            "service": (str,),
            "type": (DeploymentGatesRuleServiceRootCauseType,),
        }

    attribute_map = {
        "service": "service",
        "type": "type",
    }

    def __init__(self_, service: str, type: DeploymentGatesRuleServiceRootCauseType, **kwargs):
        """
        Another service at fault for a Bits Deployment Analysis rule failure.

        :param service: The other service at fault, which the deployed service calls or is called by.
        :type service: str

        :param type: The type identifier for a service root cause.
        :type type: DeploymentGatesRuleServiceRootCauseType
        """
        super().__init__(kwargs)

        self_.service = service
        self_.type = type
