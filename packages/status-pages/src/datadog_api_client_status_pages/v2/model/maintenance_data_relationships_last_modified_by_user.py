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
    from datadog_api_client_status_pages.v2.model.maintenance_data_relationships_last_modified_by_user_data import (
        MaintenanceDataRelationshipsLastModifiedByUserData,
    )


class MaintenanceDataRelationshipsLastModifiedByUser(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_status_pages.v2.model.maintenance_data_relationships_last_modified_by_user_data import (
            MaintenanceDataRelationshipsLastModifiedByUserData,
        )

        return {
            "data": (MaintenanceDataRelationshipsLastModifiedByUserData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: MaintenanceDataRelationshipsLastModifiedByUserData, **kwargs):
        """
        The Datadog user who last modified the maintenance.

        :param data: The data object identifying the Datadog user who last modified the maintenance.
        :type data: MaintenanceDataRelationshipsLastModifiedByUserData
        """
        super().__init__(kwargs)

        self_.data = data
