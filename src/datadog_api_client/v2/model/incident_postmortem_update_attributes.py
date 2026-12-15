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
    from datadog_api_client.v2.model.incident_postmortem_status import IncidentPostmortemStatus


class IncidentPostmortemUpdateAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.incident_postmortem_status import IncidentPostmortemStatus

        return {
            "status": (IncidentPostmortemStatus,),
        }

    attribute_map = {
        "status": "status",
    }

    def __init__(self_, status: Union[IncidentPostmortemStatus, UnsetType] = unset, **kwargs):
        """
        Attributes for updating an incident postmortem.

        :param status: The review status of the postmortem.
        :type status: IncidentPostmortemStatus, optional
        """
        if status is not unset:
            kwargs["status"] = status
        super().__init__(kwargs)
