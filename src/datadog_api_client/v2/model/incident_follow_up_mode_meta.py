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
    from datadog_api_client.v2.model.incident_follow_up_mode import IncidentFollowUpMode


class IncidentFollowUpModeMeta(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.incident_follow_up_mode import IncidentFollowUpMode

        return {
            "follow_up_mode": (IncidentFollowUpMode,),
        }

    attribute_map = {
        "follow_up_mode": "follow_up_mode",
    }

    def __init__(self_, follow_up_mode: Union[IncidentFollowUpMode, UnsetType] = unset, **kwargs):
        """
        Follow-up routing information for the incident's organization.

        :param follow_up_mode: The follow-up mode for the incident's organization. ``legacy`` means the organization uses incident todos. ``external`` means it uses follow-up drafts and linked work items.
        :type follow_up_mode: IncidentFollowUpMode, optional
        """
        if follow_up_mode is not unset:
            kwargs["follow_up_mode"] = follow_up_mode
        super().__init__(kwargs)
