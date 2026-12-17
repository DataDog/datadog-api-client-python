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
    from datadog_api_client.v2.model.application_security_data_scanner_update_data import (
        ApplicationSecurityDataScannerUpdateData,
    )


class ApplicationSecurityDataScannerUpdateRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.application_security_data_scanner_update_data import (
            ApplicationSecurityDataScannerUpdateData,
        )

        return {
            "data": (ApplicationSecurityDataScannerUpdateData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: ApplicationSecurityDataScannerUpdateData, **kwargs):
        """
        Request object for updating an API data scanner.

        :param data: Object for updating an API data scanner.
        :type data: ApplicationSecurityDataScannerUpdateData
        """
        super().__init__(kwargs)

        self_.data = data
