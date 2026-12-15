# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_incident_response.v2.model.incident_type_configuration import IncidentTypeConfiguration


class IncidentTypeUpdateAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_incident_response.v2.model.incident_type_configuration import IncidentTypeConfiguration

        return {
            "configuration": (IncidentTypeConfiguration,),
            "created_at": (datetime,),
            "created_by": (str,),
            "description": (str,),
            "is_default": (bool,),
            "last_modified_by": (str,),
            "modified_at": (datetime,),
            "name": (str,),
            "prefix": (str,),
        }

    attribute_map = {
        "configuration": "configuration",
        "created_at": "createdAt",
        "created_by": "createdBy",
        "description": "description",
        "is_default": "is_default",
        "last_modified_by": "lastModifiedBy",
        "modified_at": "modifiedAt",
        "name": "name",
        "prefix": "prefix",
    }
    read_only_vars = {
        "created_at",
        "created_by",
        "last_modified_by",
        "modified_at",
        "prefix",
    }

    def __init__(
        self_,
        configuration: Union[IncidentTypeConfiguration, UnsetType] = unset,
        created_at: Union[datetime, UnsetType] = unset,
        created_by: Union[str, UnsetType] = unset,
        description: Union[str, UnsetType] = unset,
        is_default: Union[bool, UnsetType] = unset,
        last_modified_by: Union[str, UnsetType] = unset,
        modified_at: Union[datetime, UnsetType] = unset,
        name: Union[str, UnsetType] = unset,
        prefix: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Incident type's attributes for updates.

        :param configuration: The incident-type-scoped behavior settings. All fields are optional on update. Any field omitted from a PATCH request keeps its current value. This object is read-only on the incident type resource itself and is only mutated through the update (PATCH) endpoint.
        :type configuration: IncidentTypeConfiguration, optional

        :param created_at: Timestamp when the incident type was created.
        :type created_at: datetime, optional

        :param created_by: A unique identifier that represents the user that created the incident type.
        :type created_by: str, optional

        :param description: Text that describes the incident type.
        :type description: str, optional

        :param is_default: When true, this incident type will be used as the default type when an incident type is not specified.
        :type is_default: bool, optional

        :param last_modified_by: A unique identifier that represents the user that last modified the incident type.
        :type last_modified_by: str, optional

        :param modified_at: Timestamp when the incident type was last modified.
        :type modified_at: datetime, optional

        :param name: The name of the incident type.
        :type name: str, optional

        :param prefix: The string that will be prepended to the incident title across the Datadog app.
        :type prefix: str, optional
        """
        if configuration is not unset:
            kwargs["configuration"] = configuration
        if created_at is not unset:
            kwargs["created_at"] = created_at
        if created_by is not unset:
            kwargs["created_by"] = created_by
        if description is not unset:
            kwargs["description"] = description
        if is_default is not unset:
            kwargs["is_default"] = is_default
        if last_modified_by is not unset:
            kwargs["last_modified_by"] = last_modified_by
        if modified_at is not unset:
            kwargs["modified_at"] = modified_at
        if name is not unset:
            kwargs["name"] = name
        if prefix is not unset:
            kwargs["prefix"] = prefix
        super().__init__(kwargs)
