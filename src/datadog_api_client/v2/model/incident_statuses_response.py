# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.incident_status_data_response import IncidentStatusDataResponse
    from datadog_api_client.v2.model.incident_status_included_item import IncidentStatusIncludedItem
    from datadog_api_client.v2.model.incident_user_data import IncidentUserData
    from datadog_api_client.v2.model.incident_type_object import IncidentTypeObject


class IncidentStatusesResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.incident_status_data_response import IncidentStatusDataResponse
        from datadog_api_client.v2.model.incident_status_included_item import IncidentStatusIncludedItem

        return {
            "data": ([IncidentStatusDataResponse],),
            "included": ([IncidentStatusIncludedItem],),
        }

    attribute_map = {
        "data": "data",
        "included": "included",
    }

    def __init__(
        self_,
        data: List[IncidentStatusDataResponse],
        included: Union[
            List[Union[IncidentStatusIncludedItem, IncidentUserData, IncidentTypeObject]], UnsetType
        ] = unset,
        **kwargs,
    ):
        """
        Response with a list of incident statuses.

        :param data: List of incident status data objects.
        :type data: [IncidentStatusDataResponse]

        :param included: Included resources for an incident status response.
        :type included: [IncidentStatusIncludedItem], optional
        """
        if included is not unset:
            kwargs["included"] = included
        super().__init__(kwargs)

        self_.data = data
