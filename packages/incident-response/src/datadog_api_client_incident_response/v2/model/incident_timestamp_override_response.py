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
    from datadog_api_client_incident_response.v2.model.incident_timestamp_override_data_response import (
        IncidentTimestampOverrideDataResponse,
    )
    from datadog_api_client_incident_response.v2.model.incident_user_data import IncidentUserData


class IncidentTimestampOverrideResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_incident_response.v2.model.incident_timestamp_override_data_response import (
            IncidentTimestampOverrideDataResponse,
        )
        from datadog_api_client_incident_response.v2.model.incident_user_data import IncidentUserData

        return {
            "data": (IncidentTimestampOverrideDataResponse,),
            "included": ([IncidentUserData],),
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
        data: IncidentTimestampOverrideDataResponse,
        included: Union[List[IncidentUserData], UnsetType] = unset,
        **kwargs,
    ):
        """
        Response with a single timestamp override.

        :param data: Timestamp override data in a response.
        :type data: IncidentTimestampOverrideDataResponse

        :param included: Included related resources.
        :type included: [IncidentUserData], optional
        """
        if included is not unset:
            kwargs["included"] = included
        super().__init__(kwargs)

        self_.data = data
