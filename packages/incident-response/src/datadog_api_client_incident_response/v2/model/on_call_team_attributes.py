# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


class OnCallTeamAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "avatar": (str,),
            "description": (str,),
            "handle": (str,),
            "name": (str,),
        }

    attribute_map = {
        "avatar": "avatar",
        "description": "description",
        "handle": "handle",
        "name": "name",
    }

    def __init__(self_, avatar: str, description: str, handle: str, name: str, **kwargs):
        """
        Attributes of a team that has On-Call configured.

        :param avatar: The team's avatar. Empty if the team has no avatar.
        :type avatar: str

        :param description: The team's description. Empty if the team has no description.
        :type description: str

        :param handle: The team's handle.
        :type handle: str

        :param name: The team's name.
        :type name: str
        """
        super().__init__(kwargs)

        self_.avatar = avatar
        self_.description = description
        self_.handle = handle
        self_.name = name
