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
    from datadog_api_client.v2.model.deployment_gates_rule_code_change_root_cause_type import (
        DeploymentGatesRuleCodeChangeRootCauseType,
    )


class DeploymentGatesRuleCodeChangeRootCause(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.deployment_gates_rule_code_change_root_cause_type import (
            DeploymentGatesRuleCodeChangeRootCauseType,
        )

        return {
            "commit_sha": (str,),
            "type": (DeploymentGatesRuleCodeChangeRootCauseType,),
        }

    attribute_map = {
        "commit_sha": "commit_sha",
        "type": "type",
    }

    def __init__(self_, commit_sha: str, type: DeploymentGatesRuleCodeChangeRootCauseType, **kwargs):
        """
        A commit in the deployed range that caused a Bits Deployment Analysis rule failure.

        :param commit_sha: The commit in the deployed range that caused the failure.
        :type commit_sha: str

        :param type: The type identifier for a code change root cause.
        :type type: DeploymentGatesRuleCodeChangeRootCauseType
        """
        super().__init__(kwargs)

        self_.commit_sha = commit_sha
        self_.type = type
