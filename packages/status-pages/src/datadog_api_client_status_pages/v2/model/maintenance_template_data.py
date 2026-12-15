# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_status_pages.v2.model.maintenance_template_data_attributes import (
        MaintenanceTemplateDataAttributes,
    )
    from datadog_api_client_status_pages.v2.model.maintenance_template_data_relationships import (
        MaintenanceTemplateDataRelationships,
    )
    from datadog_api_client_status_pages.v2.model.patch_maintenance_template_request_data_type import (
        PatchMaintenanceTemplateRequestDataType,
    )


class MaintenanceTemplateData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_status_pages.v2.model.maintenance_template_data_attributes import (
            MaintenanceTemplateDataAttributes,
        )
        from datadog_api_client_status_pages.v2.model.maintenance_template_data_relationships import (
            MaintenanceTemplateDataRelationships,
        )
        from datadog_api_client_status_pages.v2.model.patch_maintenance_template_request_data_type import (
            PatchMaintenanceTemplateRequestDataType,
        )

        return {
            "attributes": (MaintenanceTemplateDataAttributes,),
            "id": (str,),
            "relationships": (MaintenanceTemplateDataRelationships,),
            "type": (PatchMaintenanceTemplateRequestDataType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "relationships": "relationships",
        "type": "type",
    }

    def __init__(
        self_,
        type: PatchMaintenanceTemplateRequestDataType,
        attributes: Union[MaintenanceTemplateDataAttributes, UnsetType] = unset,
        id: Union[str, UnsetType] = unset,
        relationships: Union[MaintenanceTemplateDataRelationships, UnsetType] = unset,
        **kwargs,
    ):
        """
        The data object for a maintenance template.

        :param attributes: The attributes of a maintenance template.
        :type attributes: MaintenanceTemplateDataAttributes, optional

        :param id: The ID of the maintenance template.
        :type id: str, optional

        :param relationships: The relationships of a maintenance template.
        :type relationships: MaintenanceTemplateDataRelationships, optional

        :param type: Maintenance templates resource type.
        :type type: PatchMaintenanceTemplateRequestDataType
        """
        if attributes is not unset:
            kwargs["attributes"] = attributes
        if id is not unset:
            kwargs["id"] = id
        if relationships is not unset:
            kwargs["relationships"] = relationships
        super().__init__(kwargs)

        self_.type = type
