# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelComposed,
    cached_property,
)


class DeploymentGatesRuleRootCause(ModelComposed):
    def __init__(self, **kwargs):
        """
        One cause of a failed Bits Deployment Analysis rule.

        :param commit_sha: The commit in the deployed range that caused the failure.
        :type commit_sha: str

        :param type: The type identifier for a code change root cause.
        :type type: DeploymentGatesRuleCodeChangeRootCauseType

        :param resource: The failing infrastructure, as a Datadog tag.
        :type resource: str

        :param service: The other service at fault, which the deployed service calls or is called by.
        :type service: str
        """
        super().__init__(kwargs)

    @cached_property
    def _composed_schemas(_):
        # we need this here to make our import statements work
        # we must store _composed_schemas in here so the code is only run
        # when we invoke this method. If we kept this at the class
        # level we would get an error because the class level
        # code would be run when this module is imported, and these composed
        # classes don't exist yet because their module has not finished
        # loading
        from datadog_api_client.v2.model.deployment_gates_rule_code_change_root_cause import (
            DeploymentGatesRuleCodeChangeRootCause,
        )
        from datadog_api_client.v2.model.deployment_gates_rule_infra_root_cause import DeploymentGatesRuleInfraRootCause
        from datadog_api_client.v2.model.deployment_gates_rule_service_root_cause import (
            DeploymentGatesRuleServiceRootCause,
        )

        return {
            "oneOf": [
                DeploymentGatesRuleCodeChangeRootCause,
                DeploymentGatesRuleInfraRootCause,
                DeploymentGatesRuleServiceRootCause,
            ],
        }
