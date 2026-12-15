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
    from datadog_api_client_cloud_integrations.v2.model.aws_managed_policy_validation_status import (
        AWSManagedPolicyValidationStatus,
    )


class AWSManagedPolicyValidationResponseAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_cloud_integrations.v2.model.aws_managed_policy_validation_status import (
            AWSManagedPolicyValidationStatus,
        )

        return {
            "iam_identity_name": (str,),
            "status": (AWSManagedPolicyValidationStatus,),
        }

    attribute_map = {
        "iam_identity_name": "iam_identity_name",
        "status": "status",
    }

    def __init__(
        self_, status: AWSManagedPolicyValidationStatus, iam_identity_name: Union[str, UnsetType] = unset, **kwargs
    ):
        """
        Attributes for an AWS managed policy validation response.

        :param iam_identity_name: Name of the IAM role or IAM user that was checked. Omitted when Datadog could not determine it.
        :type iam_identity_name: str, optional

        :param status: Result of the managed policy check. ``VALIDATION_STATUS_OK`` means the policy is attached and
            ``VALIDATION_STATUS_MISSING_POLICY`` means it is not. ``VALIDATION_STATUS_CREDENTIAL_ERROR`` and
            ``VALIDATION_STATUS_PERMISSION_ERROR`` mean Datadog could not complete the check because it could
            not assume the integration's credentials or was not allowed to list its attached policies.
            ``VALIDATION_STATUS_UNSPECIFIED`` is the default value and is not returned for a completed check;
            treat it as an unknown result.
        :type status: AWSManagedPolicyValidationStatus
        """
        if iam_identity_name is not unset:
            kwargs["iam_identity_name"] = iam_identity_name
        super().__init__(kwargs)

        self_.status = status
