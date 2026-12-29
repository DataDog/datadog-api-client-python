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
    from datadog_api_client.v2.model.incident_status_color import IncidentStatusColor


class IncidentStatusPatchDataAttributesRequest(ModelNormal):
    validations = {
        "ordinal": {},
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.incident_status_color import IncidentStatusColor

        return {
            "color": (IncidentStatusColor,),
            "description": (str, none_type),
            "enabled": (bool,),
            "is_default": (bool,),
            "ordinal": (str,),
        }

    attribute_map = {
        "color": "color",
        "description": "description",
        "enabled": "enabled",
        "is_default": "is_default",
        "ordinal": "ordinal",
    }

    def __init__(
        self_,
        color: Union[IncidentStatusColor, UnsetType] = unset,
        description: Union[str, none_type, UnsetType] = unset,
        enabled: Union[bool, UnsetType] = unset,
        is_default: Union[bool, UnsetType] = unset,
        ordinal: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes for updating an incident status. Omitted attributes are left unchanged. A status's name and category cannot be changed.

        :param color: The color used to display the status.
        :type color: IncidentStatusColor, optional

        :param description: A description of the status.
        :type description: str, none_type, optional

        :param enabled: Whether the status can be selected for incidents. The default status must stay enabled.
        :type enabled: bool, optional

        :param is_default: Set to ``true`` to make this the default status for its incident type. The previous default status becomes non-default. The default status cannot be unset directly.
        :type is_default: bool, optional

        :param ordinal: A decimal number, as a string, that sets the position of the status within its category. To move a status between two others, use a value between their ordinals.
        :type ordinal: str, optional
        """
        if color is not unset:
            kwargs["color"] = color
        if description is not unset:
            kwargs["description"] = description
        if enabled is not unset:
            kwargs["enabled"] = enabled
        if is_default is not unset:
            kwargs["is_default"] = is_default
        if ordinal is not unset:
            kwargs["ordinal"] = ordinal
        super().__init__(kwargs)
