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
    from datadog_api_client_security_detection.v2.model.security_monitoring_content_pack_app_sec_details_type import (
        SecurityMonitoringContentPackAppSecDetailsType,
    )


class SecurityMonitoringContentPackAppSecDetails(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_security_detection.v2.model.security_monitoring_content_pack_app_sec_details_type import (
            SecurityMonitoringContentPackAppSecDetailsType,
        )

        return {
            "type": (SecurityMonitoringContentPackAppSecDetailsType,),
        }

    attribute_map = {
        "type": "type",
    }

    def __init__(self_, type: SecurityMonitoringContentPackAppSecDetailsType, **kwargs):
        """
        Details for an Application Security content pack.

        :param type: Type for Application Security content pack details.
        :type type: SecurityMonitoringContentPackAppSecDetailsType
        """
        super().__init__(kwargs)

        self_.type = type
