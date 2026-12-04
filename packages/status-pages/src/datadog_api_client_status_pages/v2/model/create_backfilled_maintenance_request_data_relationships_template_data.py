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
    from datadog_api_client_status_pages.v2.model.patch_maintenance_template_request_data_type import (
        PatchMaintenanceTemplateRequestDataType,
    )


class CreateBackfilledMaintenanceRequestDataRelationshipsTemplateData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_status_pages.v2.model.patch_maintenance_template_request_data_type import (
            PatchMaintenanceTemplateRequestDataType,
        )

        return {
            "id": (str,),
            "type": (PatchMaintenanceTemplateRequestDataType,),
        }

    attribute_map = {
        "id": "id",
        "type": "type",
    }

    def __init__(self_, id: str, type: PatchMaintenanceTemplateRequestDataType, **kwargs):
        """
        The data object identifying the template used to create the backfilled maintenance.

        :param id: The ID of the maintenance template.
        :type id: str

        :param type: Maintenance templates resource type.
        :type type: PatchMaintenanceTemplateRequestDataType
        """
        super().__init__(kwargs)

        self_.id = id
        self_.type = type
