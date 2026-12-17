# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.application_security_data_scanner_create_attributes import (
        ApplicationSecurityDataScannerCreateAttributes,
    )
    from datadog_api_client.v2.model.application_security_data_scanner_type import ApplicationSecurityDataScannerType


class ApplicationSecurityDataScannerCreateData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.application_security_data_scanner_create_attributes import (
            ApplicationSecurityDataScannerCreateAttributes,
        )
        from datadog_api_client.v2.model.application_security_data_scanner_type import (
            ApplicationSecurityDataScannerType,
        )

        return {
            "attributes": (ApplicationSecurityDataScannerCreateAttributes,),
            "type": (ApplicationSecurityDataScannerType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: ApplicationSecurityDataScannerCreateAttributes,
        type: ApplicationSecurityDataScannerType,
        **kwargs,
    ):
        """
        Object for creating a custom API data scanner.

        :param attributes: The attributes of a new custom API data scanner. At least one of ``key`` or ``value`` is required.
            New scanners start enabled.
        :type attributes: ApplicationSecurityDataScannerCreateAttributes

        :param type: The type of the resource. The value should always be ``application_security_data_scanner``.
        :type type: ApplicationSecurityDataScannerType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
