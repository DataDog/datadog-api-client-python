# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.incident_status_patch_data_attributes_request import (
        IncidentStatusPatchDataAttributesRequest,
    )
    from datadog_api_client.v2.model.incident_status_type import IncidentStatusType


class IncidentStatusPatchDataRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.incident_status_patch_data_attributes_request import (
            IncidentStatusPatchDataAttributesRequest,
        )
        from datadog_api_client.v2.model.incident_status_type import IncidentStatusType

        return {
            "attributes": (IncidentStatusPatchDataAttributesRequest,),
            "id": (UUID,),
            "type": (IncidentStatusType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        id: UUID,
        type: IncidentStatusType,
        attributes: Union[IncidentStatusPatchDataAttributesRequest, UnsetType] = unset,
        **kwargs,
    ):
        """
        Data for updating an incident status.

        :param attributes: Attributes for updating an incident status. Omitted attributes are left unchanged. A status's name and category cannot be changed.
        :type attributes: IncidentStatusPatchDataAttributesRequest, optional

        :param id: The ID of the status to update. Must match the ``status_id`` path parameter.
        :type id: UUID

        :param type: Incident status resource type.
        :type type: IncidentStatusType
        """
        if attributes is not unset:
            kwargs["attributes"] = attributes
        super().__init__(kwargs)

        self_.id = id
        self_.type = type
