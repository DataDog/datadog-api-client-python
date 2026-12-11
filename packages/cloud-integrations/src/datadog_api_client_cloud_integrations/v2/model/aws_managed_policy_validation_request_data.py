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
    from datadog_api_client_cloud_integrations.v2.model.aws_managed_policy_validation_request_attributes import (
        AWSManagedPolicyValidationRequestAttributes,
    )
    from datadog_api_client_cloud_integrations.v2.model.aws_managed_policy_validation_type import (
        AWSManagedPolicyValidationType,
    )


class AWSManagedPolicyValidationRequestData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_cloud_integrations.v2.model.aws_managed_policy_validation_request_attributes import (
            AWSManagedPolicyValidationRequestAttributes,
        )
        from datadog_api_client_cloud_integrations.v2.model.aws_managed_policy_validation_type import (
            AWSManagedPolicyValidationType,
        )

        return {
            "attributes": (AWSManagedPolicyValidationRequestAttributes,),
            "type": (AWSManagedPolicyValidationType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(
        self_, attributes: AWSManagedPolicyValidationRequestAttributes, type: AWSManagedPolicyValidationType, **kwargs
    ):
        """
        AWS managed policy validation request data.

        :param attributes: Attributes for an AWS managed policy validation request.
        :type attributes: AWSManagedPolicyValidationRequestAttributes

        :param type: AWS managed policy validation resource type.
        :type type: AWSManagedPolicyValidationType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
