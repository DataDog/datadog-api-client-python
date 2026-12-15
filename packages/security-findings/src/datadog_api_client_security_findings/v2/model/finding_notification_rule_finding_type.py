# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class FindingNotificationRuleFindingType(ModelSimple):
    """
    The type of security finding that the notification rule applies to.

    :param value: Must be one of ["api_security", "attack_path", "host_and_container_vulnerability", "iac_misconfiguration", "identity_risk", "library_vulnerability", "misconfiguration", "runtime_code_vulnerability", "secret", "sensitive_data", "static_code_vulnerability", "workload_activity"].
    :type value: str
    """

    allowed_values = {
        "api_security",
        "attack_path",
        "host_and_container_vulnerability",
        "iac_misconfiguration",
        "identity_risk",
        "library_vulnerability",
        "misconfiguration",
        "runtime_code_vulnerability",
        "secret",
        "sensitive_data",
        "static_code_vulnerability",
        "workload_activity",
    }
    API_SECURITY: ClassVar["FindingNotificationRuleFindingType"]
    ATTACK_PATH: ClassVar["FindingNotificationRuleFindingType"]
    HOST_AND_CONTAINER_VULNERABILITY: ClassVar["FindingNotificationRuleFindingType"]
    IAC_MISCONFIGURATION: ClassVar["FindingNotificationRuleFindingType"]
    IDENTITY_RISK: ClassVar["FindingNotificationRuleFindingType"]
    LIBRARY_VULNERABILITY: ClassVar["FindingNotificationRuleFindingType"]
    MISCONFIGURATION: ClassVar["FindingNotificationRuleFindingType"]
    RUNTIME_CODE_VULNERABILITY: ClassVar["FindingNotificationRuleFindingType"]
    SECRET: ClassVar["FindingNotificationRuleFindingType"]
    SENSITIVE_DATA: ClassVar["FindingNotificationRuleFindingType"]
    STATIC_CODE_VULNERABILITY: ClassVar["FindingNotificationRuleFindingType"]
    WORKLOAD_ACTIVITY: ClassVar["FindingNotificationRuleFindingType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


FindingNotificationRuleFindingType.API_SECURITY = FindingNotificationRuleFindingType("api_security")
FindingNotificationRuleFindingType.ATTACK_PATH = FindingNotificationRuleFindingType("attack_path")
FindingNotificationRuleFindingType.HOST_AND_CONTAINER_VULNERABILITY = FindingNotificationRuleFindingType(
    "host_and_container_vulnerability"
)
FindingNotificationRuleFindingType.IAC_MISCONFIGURATION = FindingNotificationRuleFindingType("iac_misconfiguration")
FindingNotificationRuleFindingType.IDENTITY_RISK = FindingNotificationRuleFindingType("identity_risk")
FindingNotificationRuleFindingType.LIBRARY_VULNERABILITY = FindingNotificationRuleFindingType("library_vulnerability")
FindingNotificationRuleFindingType.MISCONFIGURATION = FindingNotificationRuleFindingType("misconfiguration")
FindingNotificationRuleFindingType.RUNTIME_CODE_VULNERABILITY = FindingNotificationRuleFindingType(
    "runtime_code_vulnerability"
)
FindingNotificationRuleFindingType.SECRET = FindingNotificationRuleFindingType("secret")
FindingNotificationRuleFindingType.SENSITIVE_DATA = FindingNotificationRuleFindingType("sensitive_data")
FindingNotificationRuleFindingType.STATIC_CODE_VULNERABILITY = FindingNotificationRuleFindingType(
    "static_code_vulnerability"
)
FindingNotificationRuleFindingType.WORKLOAD_ACTIVITY = FindingNotificationRuleFindingType("workload_activity")
