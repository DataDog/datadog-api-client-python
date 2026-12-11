# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_security_detection.v2.model.security_monitoring_batch_migration_resource_data import (
        SecurityMonitoringBatchMigrationResourceData,
    )


class SecurityMonitoringBatchMigrationResourcesCreateResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_security_detection.v2.model.security_monitoring_batch_migration_resource_data import (
            SecurityMonitoringBatchMigrationResourceData,
        )

        return {
            "data": ([SecurityMonitoringBatchMigrationResourceData],),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: List[SecurityMonitoringBatchMigrationResourceData], **kwargs):
        """
        Response containing the batch migration resources that were added.

        :param data: The added batch migration resources.
        :type data: [SecurityMonitoringBatchMigrationResourceData]
        """
        super().__init__(kwargs)

        self_.data = data
