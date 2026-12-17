# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.application_security_data_scanner_data import ApplicationSecurityDataScannerData


class ApplicationSecurityDataScannersResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.application_security_data_scanner_data import (
            ApplicationSecurityDataScannerData,
        )

        return {
            "data": ([ApplicationSecurityDataScannerData],),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: List[ApplicationSecurityDataScannerData], **kwargs):
        """
        Response object containing every API data scanner of the organization.

        :param data: Every API data scanner of the organization, Datadog default scanners first, then custom scanners.
        :type data: [ApplicationSecurityDataScannerData]
        """
        super().__init__(kwargs)

        self_.data = data
