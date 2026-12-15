# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SecurityIaCCustomRuleCategory(ModelSimple):
    """
    The category of the misconfiguration that the rule detects.
        - `access_control`: Access to resources.
        - `availability`: Resilience and uptime of resources.
        - `backup`: Backups, snapshots, and versioning.
        - `best_practices`: General configuration practices.
        - `bill_of_materials`: Inventory of the components that the configuration declares.
        - `build_process`: Build and image instructions.
        - `encryption`: Encryption of data at rest and in transit.
        - `insecure_configurations`: Settings that weaken security.
        - `insecure_defaults`: Default values that weaken security.
        - `least_privilege`: Permissions broader than the resource needs.
        - `networking_and_firewall`: Network exposure and firewall rules.
        - `observability`: Logging, monitoring, and auditing.
        - `resource_management`: Resource limits and quotas.
        - `secret_management`: Secrets and credentials in the configuration.
        - `structure_and_semantics`: Syntax and structure of the configuration.
        - `supply_chain`: Origin and integrity of dependencies and images.

    :param value: Must be one of ["access_control", "availability", "backup", "best_practices", "bill_of_materials", "build_process", "encryption", "insecure_configurations", "insecure_defaults", "least_privilege", "networking_and_firewall", "observability", "resource_management", "secret_management", "structure_and_semantics", "supply_chain"].
    :type value: str
    """

    allowed_values = {
        "access_control",
        "availability",
        "backup",
        "best_practices",
        "bill_of_materials",
        "build_process",
        "encryption",
        "insecure_configurations",
        "insecure_defaults",
        "least_privilege",
        "networking_and_firewall",
        "observability",
        "resource_management",
        "secret_management",
        "structure_and_semantics",
        "supply_chain",
    }
    ACCESS_CONTROL: ClassVar["SecurityIaCCustomRuleCategory"]
    AVAILABILITY: ClassVar["SecurityIaCCustomRuleCategory"]
    BACKUP: ClassVar["SecurityIaCCustomRuleCategory"]
    BEST_PRACTICES: ClassVar["SecurityIaCCustomRuleCategory"]
    BILL_OF_MATERIALS: ClassVar["SecurityIaCCustomRuleCategory"]
    BUILD_PROCESS: ClassVar["SecurityIaCCustomRuleCategory"]
    ENCRYPTION: ClassVar["SecurityIaCCustomRuleCategory"]
    INSECURE_CONFIGURATIONS: ClassVar["SecurityIaCCustomRuleCategory"]
    INSECURE_DEFAULTS: ClassVar["SecurityIaCCustomRuleCategory"]
    LEAST_PRIVILEGE: ClassVar["SecurityIaCCustomRuleCategory"]
    NETWORKING_AND_FIREWALL: ClassVar["SecurityIaCCustomRuleCategory"]
    OBSERVABILITY: ClassVar["SecurityIaCCustomRuleCategory"]
    RESOURCE_MANAGEMENT: ClassVar["SecurityIaCCustomRuleCategory"]
    SECRET_MANAGEMENT: ClassVar["SecurityIaCCustomRuleCategory"]
    STRUCTURE_AND_SEMANTICS: ClassVar["SecurityIaCCustomRuleCategory"]
    SUPPLY_CHAIN: ClassVar["SecurityIaCCustomRuleCategory"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SecurityIaCCustomRuleCategory.ACCESS_CONTROL = SecurityIaCCustomRuleCategory("access_control")
SecurityIaCCustomRuleCategory.AVAILABILITY = SecurityIaCCustomRuleCategory("availability")
SecurityIaCCustomRuleCategory.BACKUP = SecurityIaCCustomRuleCategory("backup")
SecurityIaCCustomRuleCategory.BEST_PRACTICES = SecurityIaCCustomRuleCategory("best_practices")
SecurityIaCCustomRuleCategory.BILL_OF_MATERIALS = SecurityIaCCustomRuleCategory("bill_of_materials")
SecurityIaCCustomRuleCategory.BUILD_PROCESS = SecurityIaCCustomRuleCategory("build_process")
SecurityIaCCustomRuleCategory.ENCRYPTION = SecurityIaCCustomRuleCategory("encryption")
SecurityIaCCustomRuleCategory.INSECURE_CONFIGURATIONS = SecurityIaCCustomRuleCategory("insecure_configurations")
SecurityIaCCustomRuleCategory.INSECURE_DEFAULTS = SecurityIaCCustomRuleCategory("insecure_defaults")
SecurityIaCCustomRuleCategory.LEAST_PRIVILEGE = SecurityIaCCustomRuleCategory("least_privilege")
SecurityIaCCustomRuleCategory.NETWORKING_AND_FIREWALL = SecurityIaCCustomRuleCategory("networking_and_firewall")
SecurityIaCCustomRuleCategory.OBSERVABILITY = SecurityIaCCustomRuleCategory("observability")
SecurityIaCCustomRuleCategory.RESOURCE_MANAGEMENT = SecurityIaCCustomRuleCategory("resource_management")
SecurityIaCCustomRuleCategory.SECRET_MANAGEMENT = SecurityIaCCustomRuleCategory("secret_management")
SecurityIaCCustomRuleCategory.STRUCTURE_AND_SEMANTICS = SecurityIaCCustomRuleCategory("structure_and_semantics")
SecurityIaCCustomRuleCategory.SUPPLY_CHAIN = SecurityIaCCustomRuleCategory("supply_chain")
