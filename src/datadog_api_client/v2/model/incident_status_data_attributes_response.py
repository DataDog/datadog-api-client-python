# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    none_type,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.incident_status_category import IncidentStatusCategory
    from datadog_api_client.v2.model.incident_status_color import IncidentStatusColor


class IncidentStatusDataAttributesResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.incident_status_category import IncidentStatusCategory
        from datadog_api_client.v2.model.incident_status_color import IncidentStatusColor

        return {
            "archived_at": (datetime, none_type),
            "category": (IncidentStatusCategory,),
            "color": (IncidentStatusColor,),
            "created_at": (datetime,),
            "description": (str, none_type),
            "display_name": (str,),
            "enabled": (bool,),
            "is_default": (bool,),
            "modified_at": (datetime,),
            "name": (str,),
            "ordinal": (str,),
        }

    attribute_map = {
        "archived_at": "archived_at",
        "category": "category",
        "color": "color",
        "created_at": "created_at",
        "description": "description",
        "display_name": "display_name",
        "enabled": "enabled",
        "is_default": "is_default",
        "modified_at": "modified_at",
        "name": "name",
        "ordinal": "ordinal",
    }
    read_only_vars = {
        "display_name",
    }

    def __init__(
        self_,
        category: IncidentStatusCategory,
        color: IncidentStatusColor,
        created_at: datetime,
        display_name: str,
        enabled: bool,
        is_default: bool,
        modified_at: datetime,
        name: str,
        archived_at: Union[datetime, none_type, UnsetType] = unset,
        description: Union[str, none_type, UnsetType] = unset,
        ordinal: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes of an incident status.

        :param archived_at: Timestamp when the status was deleted. Only set on deleted statuses.
        :type archived_at: datetime, none_type, optional

        :param category: The lifecycle category of the status. Incidents in a ``live`` status are ongoing; incidents in a ``resolved`` or ``completed`` status are no longer ongoing.
        :type category: IncidentStatusCategory

        :param color: The color used to display the status.
        :type color: IncidentStatusColor

        :param created_at: Timestamp when the status was created.
        :type created_at: datetime

        :param description: A description of the status.
        :type description: str, none_type, optional

        :param display_name: The display name of the status, derived from the name.
        :type display_name: str

        :param enabled: Whether the status can be selected for incidents.
        :type enabled: bool

        :param is_default: Whether new incidents of this incident type start in this status.
        :type is_default: bool

        :param modified_at: Timestamp when the status was last modified.
        :type modified_at: datetime

        :param name: The name of the status. Unique within an incident type.
        :type name: str

        :param ordinal: A decimal number, as a string, that sets the position of the status within its category. Statuses are sorted by ascending ordinal.
        :type ordinal: str, optional
        """
        if archived_at is not unset:
            kwargs["archived_at"] = archived_at
        if description is not unset:
            kwargs["description"] = description
        if ordinal is not unset:
            kwargs["ordinal"] = ordinal
        super().__init__(kwargs)

        self_.category = category
        self_.color = color
        self_.created_at = created_at
        self_.display_name = display_name
        self_.enabled = enabled
        self_.is_default = is_default
        self_.modified_at = modified_at
        self_.name = name
