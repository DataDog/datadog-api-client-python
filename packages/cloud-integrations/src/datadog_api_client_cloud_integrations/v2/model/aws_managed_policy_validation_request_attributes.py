# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


class AWSManagedPolicyValidationRequestAttributes(ModelNormal):
    validations = {
        "account_id": {},
    }

    @cached_property
    def openapi_types(_):
        return {
            "account_id": (str,),
            "managed_policy_name": (str,),
        }

    attribute_map = {
        "account_id": "account_id",
        "managed_policy_name": "managed_policy_name",
    }

    def __init__(self_, account_id: str, managed_policy_name: str, **kwargs):
        """
        Attributes for an AWS managed policy validation request.

        :param account_id: Your AWS Account ID without dashes.
        :type account_id: str

        :param managed_policy_name: Name of the AWS managed IAM policy to check, without the ARN prefix. Include the policy's
            path if it has one, for example ``job-function/ViewOnlyAccess``.
        :type managed_policy_name: str
        """
        super().__init__(kwargs)

        self_.account_id = account_id
        self_.managed_policy_name = managed_policy_name
