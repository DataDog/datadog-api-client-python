# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_software_catalog.v2.model.entity_response_data_relationships_incidents_data_items import (
        EntityResponseDataRelationshipsIncidentsDataItems,
    )


class EntityResponseDataRelationshipsIncidents(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_software_catalog.v2.model.entity_response_data_relationships_incidents_data_items import (
            EntityResponseDataRelationshipsIncidentsDataItems,
        )

        return {
            "data": ([EntityResponseDataRelationshipsIncidentsDataItems],),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(
        self_, data: Union[List[EntityResponseDataRelationshipsIncidentsDataItems], UnsetType] = unset, **kwargs
    ):
        """
        Incidents relationship containing a list of incident resources associated with this entity.

        :param data: List of incident relationship data items.
        :type data: [EntityResponseDataRelationshipsIncidentsDataItems], optional
        """
        if data is not unset:
            kwargs["data"] = data
        super().__init__(kwargs)
