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
    from datadog_api_client.v2.model.incident_postmortem_response_data import IncidentPostmortemResponseData
    from datadog_api_client.v2.model.incident_postmortem_included_item import IncidentPostmortemIncludedItem
    from datadog_api_client.v2.model.incident_user_data import IncidentUserData
    from datadog_api_client.v2.model.incident_responder_data_response import IncidentResponderDataResponse
    from datadog_api_client.v2.model.incident_response_data import IncidentResponseData


class IncidentPostmortemResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.incident_postmortem_response_data import IncidentPostmortemResponseData
        from datadog_api_client.v2.model.incident_postmortem_included_item import IncidentPostmortemIncludedItem

        return {
            "data": (IncidentPostmortemResponseData,),
            "included": ([IncidentPostmortemIncludedItem],),
        }

    attribute_map = {
        "data": "data",
        "included": "included",
    }
    read_only_vars = {
        "included",
    }

    def __init__(
        self_,
        data: IncidentPostmortemResponseData,
        included: Union[
            List[
                Union[
                    IncidentPostmortemIncludedItem,
                    IncidentUserData,
                    IncidentResponderDataResponse,
                    IncidentResponseData,
                ]
            ],
            UnsetType,
        ] = unset,
        **kwargs,
    ):
        """
        Response with an incident postmortem.

        :param data: Incident postmortem data in a response.
        :type data: IncidentPostmortemResponseData

        :param included: Related resources requested with the ``include`` query parameter.
        :type included: [IncidentPostmortemIncludedItem], optional
        """
        if included is not unset:
            kwargs["included"] = included
        super().__init__(kwargs)

        self_.data = data
