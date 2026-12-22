# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class TeamRemappingStatus(ModelSimple):
    """
    Current lifecycle status of a team remapping. Internal pending remappings are never exposed.

    :param value: Must be one of ["active", "ended"].
    :type value: str
    """

    allowed_values = {
        "active",
        "ended",
    }
    ACTIVE: ClassVar["TeamRemappingStatus"]
    ENDED: ClassVar["TeamRemappingStatus"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


TeamRemappingStatus.ACTIVE = TeamRemappingStatus("active")
TeamRemappingStatus.ENDED = TeamRemappingStatus("ended")
