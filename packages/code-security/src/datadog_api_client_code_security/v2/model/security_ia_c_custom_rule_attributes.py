# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    none_type,
)


if TYPE_CHECKING:
    from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_category import (
        SecurityIaCCustomRuleCategory,
    )
    from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_stored_platform import (
        SecurityIaCCustomRuleStoredPlatform,
    )
    from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_severity import (
        SecurityIaCCustomRuleSeverity,
    )


class SecurityIaCCustomRuleAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_category import (
            SecurityIaCCustomRuleCategory,
        )
        from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_stored_platform import (
            SecurityIaCCustomRuleStoredPlatform,
        )
        from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_severity import (
            SecurityIaCCustomRuleSeverity,
        )

        return {
            "category": (SecurityIaCCustomRuleCategory,),
            "created_at": (int,),
            "created_by_id": (str,),
            "cwe_id": (str, none_type),
            "description": (str,),
            "is_published": (bool,),
            "modified_at": (int,),
            "modified_by_id": (str,),
            "name": (str,),
            "platform": (SecurityIaCCustomRuleStoredPlatform,),
            "provider": (str, none_type),
            "rego_query": (str,),
            "sample_file": (str, none_type),
            "severity": (SecurityIaCCustomRuleSeverity,),
            "version": (int,),
        }

    attribute_map = {
        "category": "category",
        "created_at": "created_at",
        "created_by_id": "created_by_id",
        "cwe_id": "cwe_id",
        "description": "description",
        "is_published": "is_published",
        "modified_at": "modified_at",
        "modified_by_id": "modified_by_id",
        "name": "name",
        "platform": "platform",
        "provider": "provider",
        "rego_query": "rego_query",
        "sample_file": "sample_file",
        "severity": "severity",
        "version": "version",
    }

    def __init__(
        self_,
        category: SecurityIaCCustomRuleCategory,
        created_at: int,
        created_by_id: str,
        cwe_id: Union[str, none_type],
        description: str,
        is_published: bool,
        modified_at: int,
        modified_by_id: str,
        name: str,
        platform: SecurityIaCCustomRuleStoredPlatform,
        provider: Union[str, none_type],
        rego_query: str,
        sample_file: Union[str, none_type],
        severity: SecurityIaCCustomRuleSeverity,
        version: int,
        **kwargs,
    ):
        """
        The attributes of an IaC custom rule, from its current revision.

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

        :param created_at: The creation time of the rule, in milliseconds since the Unix epoch, in UTC.
        :type created_at: int

        :param created_by_id: The UUID (universally unique identifier) of the user who created the rule.
        :type created_by_id: str

        :param cwe_id: The CWE (Common Weakness Enumeration) ID of the weakness that the rule detects, in the ``CWE-<number>`` format.
            ``null`` when the rule has no CWE ID.
        :type cwe_id: str, none_type

        :param description: What the rule detects and why it matters, at most 10,000 bytes in UTF-8.
            Search it with ``filter[query]``.
        :type description: str

        :param is_published: ``true`` when scans run the rule.
            ``false`` when the rule is a draft, which scans skip.
            Filter with ``filter[is_published]=true``.
        :type is_published: bool

        :param modified_at: The creation time of the current revision, in milliseconds since the Unix epoch, in UTC.
        :type modified_at: int

        :param modified_by_id: The UUID of the user who stored the current revision.
        :type modified_by_id: str

        :param name: The display name of the rule, between 1 and 60 bytes in UTF-8.
            Search it with ``filter[query]``.
        :type name: str

        :param platform: The IaC (Infrastructure as Code) platform of the files that the rule scans, as stored.
            Rules created outside this API can have a platform that custom rules don't support.
            Scans don't run these rules, and create, update, and validate requests don't accept that platform.

            * ``ansible`` : Ansible playbooks.
            * ``azure_resource_manager`` : Azure Resource Manager templates. Custom rules don't support it.
            * ``buildah`` : Buildah files. Custom rules don't support it.
            * ``cicd`` : GitHub Actions workflows.
            * ``cloudformation`` : AWS CloudFormation templates.
            * ``common`` : Rules that aren't specific to one platform. Custom rules don't support it.
            * ``crossplane`` : Crossplane manifests. Custom rules don't support it.
            * ``docker_compose`` : Docker Compose files.
            * ``dockerfile`` : Dockerfiles.
            * ``google_deployment_manager`` : Google Cloud Deployment Manager templates. Custom rules don't support it.
            * ``grpc`` : gRPC Protocol Buffers definitions. Custom rules don't support it.
            * ``knative`` : Knative manifests. Custom rules don't support it.
            * ``kubernetes`` : Kubernetes manifests.
            * ``openapi`` : OpenAPI definitions. Custom rules don't support it.
            * ``pulumi`` : Pulumi programs. Custom rules don't support it.
            * ``serverless_fw`` : Serverless Framework files. Custom rules don't support it.
            * ``terraform`` : Terraform configuration files.
        :type platform: SecurityIaCCustomRuleStoredPlatform

        :param provider: The cloud or service provider that the rule targets, in lowercase, for example ``aws``.
            ``null`` when the rule has no provider.
            Filter with ``filter[provider]=aws``.
        :type provider: str, none_type

        :param rego_query: The Rego source of the rule, in plain text.
        :type rego_query: str

        :param sample_file: An example IaC file, in plain text, that contains the misconfiguration that the rule detects.
            ``null`` when the rule has no sample file.
        :type sample_file: str, none_type

        :param severity: The severity of the findings that the rule reports.

            * ``critical`` : The highest severity.
            * ``high`` : The second highest severity.
            * ``medium`` : The middle severity.
            * ``low`` : The second lowest severity.
            * ``info`` : The lowest severity, for informational findings.
        :type severity: SecurityIaCCustomRuleSeverity

        :param version: The number of the current revision, starting at ``1``.
        :type version: int
        """
        super().__init__(kwargs)

        self_.category = category
        self_.created_at = created_at
        self_.created_by_id = created_by_id
        self_.cwe_id = cwe_id
        self_.description = description
        self_.is_published = is_published
        self_.modified_at = modified_at
        self_.modified_by_id = modified_by_id
        self_.name = name
        self_.platform = platform
        self_.provider = provider
        self_.rego_query = rego_query
        self_.sample_file = sample_file
        self_.severity = severity
        self_.version = version
