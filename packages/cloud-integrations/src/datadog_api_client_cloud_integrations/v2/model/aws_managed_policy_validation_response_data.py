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
    from datadog_api_client_cloud_integrations.v2.model.aws_managed_policy_validation_response_attributes import (
        AWSManagedPolicyValidationResponseAttributes,
    )
    from datadog_api_client_cloud_integrations.v2.model.aws_managed_policy_validation_type import (
        AWSManagedPolicyValidationType,
    )


class AWSManagedPolicyValidationResponseData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_cloud_integrations.v2.model.aws_managed_policy_validation_response_attributes import (
            AWSManagedPolicyValidationResponseAttributes,
        )
        from datadog_api_client_cloud_integrations.v2.model.aws_managed_policy_validation_type import (
            AWSManagedPolicyValidationType,
        )

        return {
            "attributes": (AWSManagedPolicyValidationResponseAttributes,),
            "id": (str,),
            "type": (AWSManagedPolicyValidationType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: AWSManagedPolicyValidationResponseAttributes,
        id: str,
        type: AWSManagedPolicyValidationType,
        **kwargs,
    ):
        """
        AWS managed policy validation response data.

        :param attributes: Attributes for an AWS managed policy validation response.
        :type attributes: AWSManagedPolicyValidationResponseAttributes

        :param id: AWS managed policy validation resource identifier.
        :type id: str

        :param type: AWS managed policy validation resource type.
        :type type: AWSManagedPolicyValidationType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
