# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class AWSManagedPolicyValidationStatus(ModelSimple):
    """
    Result of the managed policy check. `VALIDATION_STATUS_OK` means the policy is attached and
        `VALIDATION_STATUS_MISSING_POLICY` means it is not. `VALIDATION_STATUS_CREDENTIAL_ERROR` and
        `VALIDATION_STATUS_PERMISSION_ERROR` mean Datadog could not complete the check because it could
        not assume the integration's credentials or was not allowed to list its attached policies.
        `VALIDATION_STATUS_UNSPECIFIED` is the default value and is not returned for a completed check;
        treat it as an unknown result.

    :param value: Must be one of ["VALIDATION_STATUS_UNSPECIFIED", "VALIDATION_STATUS_OK", "VALIDATION_STATUS_MISSING_POLICY", "VALIDATION_STATUS_CREDENTIAL_ERROR", "VALIDATION_STATUS_PERMISSION_ERROR"].
    :type value: str
    """

    allowed_values = {
        "VALIDATION_STATUS_UNSPECIFIED",
        "VALIDATION_STATUS_OK",
        "VALIDATION_STATUS_MISSING_POLICY",
        "VALIDATION_STATUS_CREDENTIAL_ERROR",
        "VALIDATION_STATUS_PERMISSION_ERROR",
    }
    VALIDATION_STATUS_UNSPECIFIED: ClassVar["AWSManagedPolicyValidationStatus"]
    VALIDATION_STATUS_OK: ClassVar["AWSManagedPolicyValidationStatus"]
    VALIDATION_STATUS_MISSING_POLICY: ClassVar["AWSManagedPolicyValidationStatus"]
    VALIDATION_STATUS_CREDENTIAL_ERROR: ClassVar["AWSManagedPolicyValidationStatus"]
    VALIDATION_STATUS_PERMISSION_ERROR: ClassVar["AWSManagedPolicyValidationStatus"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


AWSManagedPolicyValidationStatus.VALIDATION_STATUS_UNSPECIFIED = AWSManagedPolicyValidationStatus(
    "VALIDATION_STATUS_UNSPECIFIED"
)
AWSManagedPolicyValidationStatus.VALIDATION_STATUS_OK = AWSManagedPolicyValidationStatus("VALIDATION_STATUS_OK")
AWSManagedPolicyValidationStatus.VALIDATION_STATUS_MISSING_POLICY = AWSManagedPolicyValidationStatus(
    "VALIDATION_STATUS_MISSING_POLICY"
)
AWSManagedPolicyValidationStatus.VALIDATION_STATUS_CREDENTIAL_ERROR = AWSManagedPolicyValidationStatus(
    "VALIDATION_STATUS_CREDENTIAL_ERROR"
)
AWSManagedPolicyValidationStatus.VALIDATION_STATUS_PERMISSION_ERROR = AWSManagedPolicyValidationStatus(
    "VALIDATION_STATUS_PERMISSION_ERROR"
)
