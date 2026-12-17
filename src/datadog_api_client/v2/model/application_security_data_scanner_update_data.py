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
    from datadog_api_client.v2.model.application_security_data_scanner_update_attributes import (
        ApplicationSecurityDataScannerUpdateAttributes,
    )
    from datadog_api_client.v2.model.application_security_data_scanner_type import ApplicationSecurityDataScannerType


class ApplicationSecurityDataScannerUpdateData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.application_security_data_scanner_update_attributes import (
            ApplicationSecurityDataScannerUpdateAttributes,
        )
        from datadog_api_client.v2.model.application_security_data_scanner_type import (
            ApplicationSecurityDataScannerType,
        )

        return {
            "attributes": (ApplicationSecurityDataScannerUpdateAttributes,),
            "id": (str,),
            "type": (ApplicationSecurityDataScannerType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: ApplicationSecurityDataScannerUpdateAttributes,
        id: str,
        type: ApplicationSecurityDataScannerType,
        **kwargs,
    ):
        """
        Object for updating an API data scanner.

        :param attributes: The attributes of the API data scanner, replacing the current ones. For a custom scanner, every attribute is
            replaced: ``name`` , ``tags`` and at least one of ``key`` or ``value`` are required. For a Datadog default scanner, only
            ``is_enabled`` is applied and the other attributes are ignored.
        :type attributes: ApplicationSecurityDataScannerUpdateAttributes

        :param id: The identifier of the API data scanner. Must match the ``scanner_id`` path parameter.
        :type id: str

        :param type: The type of the resource. The value should always be ``application_security_data_scanner``.
        :type type: ApplicationSecurityDataScannerType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
