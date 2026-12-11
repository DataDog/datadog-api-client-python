# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_cloud_integrations.v2.model.aws_managed_policy_validation_response_data import (
        AWSManagedPolicyValidationResponseData,
    )


class AWSManagedPolicyValidationResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_cloud_integrations.v2.model.aws_managed_policy_validation_response_data import (
            AWSManagedPolicyValidationResponseData,
        )

        return {
            "data": (AWSManagedPolicyValidationResponseData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: AWSManagedPolicyValidationResponseData, **kwargs):
        """
        AWS managed policy validation response body.

        :param data: AWS managed policy validation response data.
        :type data: AWSManagedPolicyValidationResponseData
        """
        super().__init__(kwargs)

        self_.data = data
