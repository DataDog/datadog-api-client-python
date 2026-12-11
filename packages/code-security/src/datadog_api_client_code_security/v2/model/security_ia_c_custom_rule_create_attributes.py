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
    from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_category import (
        SecurityIaCCustomRuleCategory,
    )
    from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_platform import (
        SecurityIaCCustomRulePlatform,
    )
    from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_severity import (
        SecurityIaCCustomRuleSeverity,
    )


class SecurityIaCCustomRuleCreateAttributes(ModelNormal):
    validations = {
        "cwe_id": {},
        "description": {
            "max_length": 10000,
        },
        "name": {
            "max_length": 60,
            "min_length": 1,
        },
        "provider": {
            "max_length": 64,
        },
        "rego_query": {
            "max_length": 75000,
        },
        "sample_file": {
            "max_length": 75000,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_category import (
            SecurityIaCCustomRuleCategory,
        )
        from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_platform import (
            SecurityIaCCustomRulePlatform,
        )
        from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_severity import (
            SecurityIaCCustomRuleSeverity,
        )

        return {
            "category": (SecurityIaCCustomRuleCategory,),
            "cwe_id": (str,),
            "description": (str,),
            "name": (str,),
            "platform": (SecurityIaCCustomRulePlatform,),
            "provider": (str,),
            "rego_query": (str,),
            "sample_file": (str,),
            "severity": (SecurityIaCCustomRuleSeverity,),
        }

    attribute_map = {
        "category": "category",
        "cwe_id": "cwe_id",
        "description": "description",
        "name": "name",
        "platform": "platform",
        "provider": "provider",
        "rego_query": "rego_query",
        "sample_file": "sample_file",
        "severity": "severity",
    }

    def __init__(
        self_,
        category: SecurityIaCCustomRuleCategory,
        name: str,
        platform: SecurityIaCCustomRulePlatform,
        rego_query: str,
        severity: SecurityIaCCustomRuleSeverity,
        cwe_id: Union[str, UnsetType] = unset,
        description: Union[str, UnsetType] = unset,
        provider: Union[str, UnsetType] = unset,
        sample_file: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        The attributes of the IaC custom rule to create.

        :param category: The category of the misconfiguration that the rule detects.

            * ``access_control`` : Access to resources.
            * ``availability`` : Resilience and uptime of resources.
            * ``backup`` : Backups, snapshots, and versioning.
            * ``best_practices`` : General configuration practices.
            * ``bill_of_materials`` : Inventory of the components that the configuration declares.
            * ``build_process`` : Build and image instructions.
            * ``encryption`` : Encryption of data at rest and in transit.
            * ``insecure_configurations`` : Settings that weaken security.
            * ``insecure_defaults`` : Default values that weaken security.
            * ``least_privilege`` : Permissions broader than the resource needs.
            * ``networking_and_firewall`` : Network exposure and firewall rules.
            * ``observability`` : Logging, monitoring, and auditing.
            * ``resource_management`` : Resource limits and quotas.
            * ``secret_management`` : Secrets and credentials in the configuration.
            * ``structure_and_semantics`` : Syntax and structure of the configuration.
            * ``supply_chain`` : Origin and integrity of dependencies and images.
        :type category: SecurityIaCCustomRuleCategory

        :param cwe_id: The CWE (Common Weakness Enumeration) ID of the weakness that the rule detects, in the ``CWE-<number>`` format.
        :type cwe_id: str, optional

        :param description: What the rule detects and why it matters, at most 10,000 bytes in UTF-8. Defaults to an empty string.
        :type description: str, optional

        :param name: The display name of the rule, between 1 and 60 bytes in UTF-8.
        :type name: str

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

        :param provider: The cloud or service provider that the rule targets, at most 64 bytes in UTF-8, for example ``aws``. The API stores it in lowercase.
        :type provider: str, optional

        :param rego_query: The Rego source of the rule, in plain text, at most 75,000 bytes in UTF-8.
            The rule runs only if it declares ``package datadog``.
            Check it with ``POST /api/v2/security/code_security/iac_custom_rules/validate`` first.
        :type rego_query: str

        :param sample_file: An example IaC file, in plain text, that contains the misconfiguration that the rule detects, at most 75,000 bytes in UTF-8.
        :type sample_file: str, optional

        :param severity: The severity of the findings that the rule reports.

            * ``critical`` : The highest severity.
            * ``high`` : The second highest severity.
            * ``medium`` : The middle severity.
            * ``low`` : The second lowest severity.
            * ``info`` : The lowest severity, for informational findings.
        :type severity: SecurityIaCCustomRuleSeverity
        """
        if cwe_id is not unset:
            kwargs["cwe_id"] = cwe_id
        if description is not unset:
            kwargs["description"] = description
        if provider is not unset:
            kwargs["provider"] = provider
        if sample_file is not unset:
            kwargs["sample_file"] = sample_file
        super().__init__(kwargs)

        self_.category = category
        self_.name = name
        self_.platform = platform
        self_.rego_query = rego_query
        self_.severity = severity
