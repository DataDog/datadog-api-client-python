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
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.incident_postmortem_update_attributes import IncidentPostmortemUpdateAttributes
    from datadog_api_client.v2.model.incident_postmortem_type import IncidentPostmortemType


class IncidentPostmortemUpdateData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.incident_postmortem_update_attributes import IncidentPostmortemUpdateAttributes
        from datadog_api_client.v2.model.incident_postmortem_type import IncidentPostmortemType

        return {
            "attributes": (IncidentPostmortemUpdateAttributes,),
            "id": (str,),
            "type": (IncidentPostmortemType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: IncidentPostmortemUpdateAttributes,
        type: IncidentPostmortemType,
        id: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Incident postmortem data for an update request.

        :param attributes: Attributes for updating an incident postmortem.
        :type attributes: IncidentPostmortemUpdateAttributes

        :param id: The ID of the postmortem. Optional; the postmortem is identified by the incident in the path.
        :type id: str, optional

        :param type: Incident postmortem resource type.
        :type type: IncidentPostmortemType
        """
        if id is not unset:
            kwargs["id"] = id
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
