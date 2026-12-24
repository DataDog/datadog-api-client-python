# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    none_type,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.incident_status_category import IncidentStatusCategory
    from datadog_api_client.v2.model.incident_status_color import IncidentStatusColor


class IncidentStatusDataAttributesRequest(ModelNormal):
    validations = {
        "name": {
            "max_length": 100,
        },
        "ordinal": {},
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.incident_status_category import IncidentStatusCategory
        from datadog_api_client.v2.model.incident_status_color import IncidentStatusColor

        return {
            "category": (IncidentStatusCategory,),
            "color": (IncidentStatusColor,),
            "description": (str, none_type),
            "enabled": (bool,),
            "is_default": (bool,),
            "name": (str,),
            "ordinal": (str,),
        }

    attribute_map = {
        "category": "category",
        "color": "color",
        "description": "description",
        "enabled": "enabled",
        "is_default": "is_default",
        "name": "name",
        "ordinal": "ordinal",
    }

    def __init__(
        self_,
        category: IncidentStatusCategory,
        color: IncidentStatusColor,
        name: str,
        description: Union[str, none_type, UnsetType] = unset,
        enabled: Union[bool, UnsetType] = unset,
        is_default: Union[bool, UnsetType] = unset,
        ordinal: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes for creating an incident status.

        :param category: The lifecycle category of the status. Incidents in a ``live`` status are ongoing; incidents in a ``resolved`` or ``completed`` status are no longer ongoing.
        :type category: IncidentStatusCategory

        :param color: The color used to display the status.
        :type color: IncidentStatusColor

        :param description: A description of the status.
        :type description: str, none_type, optional

        :param enabled: Whether the status can be selected for incidents. Defaults to ``true``.
        :type enabled: bool, optional

        :param is_default: Whether new incidents of this incident type start in this status. Setting this to ``true`` makes the previous default status non-default.
        :type is_default: bool, optional

        :param name: The name of the status. Must be unique within the incident type.
        :type name: str

        :param ordinal: A decimal number, as a string, that sets the position of the status within its category. If omitted, the status is placed after the existing statuses in its category.
        :type ordinal: str, optional
        """
        if description is not unset:
            kwargs["description"] = description
        if enabled is not unset:
            kwargs["enabled"] = enabled
        if is_default is not unset:
            kwargs["is_default"] = is_default
        if ordinal is not unset:
            kwargs["ordinal"] = ordinal
        super().__init__(kwargs)

        self_.category = category
        self_.color = color
        self_.name = name
