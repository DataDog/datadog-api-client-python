# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


class ServiceNowTicketCreateAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "assignment_group": (str,),
            "instance_name": (str,),
        }

    attribute_map = {
        "assignment_group": "assignment_group",
        "instance_name": "instance_name",
    }

    def __init__(self_, instance_name: str, assignment_group: Union[str, UnsetType] = unset, **kwargs):
        """
        ServiceNow ticket creation attributes

        :param assignment_group: ServiceNow assignment group
        :type assignment_group: str, optional

        :param instance_name: ServiceNow instance name
        :type instance_name: str
        """
        if assignment_group is not unset:
            kwargs["assignment_group"] = assignment_group
        super().__init__(kwargs)

        self_.instance_name = instance_name
