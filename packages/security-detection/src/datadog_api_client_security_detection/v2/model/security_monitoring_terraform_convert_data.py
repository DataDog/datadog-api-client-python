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
    from datadog_api_client_security_detection.v2.model.security_monitoring_terraform_convert_attributes import (
        SecurityMonitoringTerraformConvertAttributes,
    )


class SecurityMonitoringTerraformConvertData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_security_detection.v2.model.security_monitoring_terraform_convert_attributes import (
            SecurityMonitoringTerraformConvertAttributes,
        )

        return {
            "attributes": (SecurityMonitoringTerraformConvertAttributes,),
            "id": (str,),
            "type": (str,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(self_, attributes: SecurityMonitoringTerraformConvertAttributes, id: str, type: str, **kwargs):
        """
        The convert request data object.

        :param attributes: Attributes for the convert request.
        :type attributes: SecurityMonitoringTerraformConvertAttributes

        :param id: The ID of the resource being converted.
        :type id: str

        :param type: The JSON:API type. Always ``convert_resource``.
        :type type: str
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
