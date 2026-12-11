# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_platform import (
        SecurityIaCCustomRulePlatform,
    )


class SecurityIaCCustomRuleValidationRequestAttributes(ModelNormal):
    validations = {
        "rego_query": {
            "max_length": 75000,
        },
        "sample_file": {
            "max_length": 75000,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_platform import (
            SecurityIaCCustomRulePlatform,
        )

        return {
            "platform": (SecurityIaCCustomRulePlatform,),
            "rego_query": (str,),
            "sample_file": (str,),
        }

    attribute_map = {
        "platform": "platform",
        "rego_query": "rego_query",
        "sample_file": "sample_file",
    }

    def __init__(
        self_,
        platform: SecurityIaCCustomRulePlatform,
        rego_query: str,
        sample_file: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        The rule to validate.

        :param platform: The IaC (Infrastructure as Code) platform of the files that the rule scans.

            * ``ansible`` : Ansible playbooks.
            * ``cicd`` : GitHub Actions workflows.
            * ``cloudformation`` : AWS CloudFormation templates.
            * ``docker_compose`` : Docker Compose files.
            * ``dockerfile`` : Dockerfiles.
            * ``kubernetes`` : Kubernetes manifests.
            * ``terraform`` : Terraform configuration files.

            List operations filter on it with ``filter[platform]=terraform``.
        :type platform: SecurityIaCCustomRulePlatform

        :param rego_query: The Rego source of the rule, in plain text, at most 75,000 bytes in UTF-8.
        :type rego_query: str

        :param sample_file: An IaC file to run the rule on, in plain text, at most 75,000 bytes in UTF-8. Omit it to only compile the rule.
        :type sample_file: str, optional
        """
        if sample_file is not unset:
            kwargs["sample_file"] = sample_file
        super().__init__(kwargs)

        self_.platform = platform
        self_.rego_query = rego_query
