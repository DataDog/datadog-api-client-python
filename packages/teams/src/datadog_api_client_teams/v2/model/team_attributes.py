# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    none_type,
    unset,
    UnsetType,
)


class TeamAttributes(ModelNormal):
    validations = {
        "banner": {
            "inclusive_maximum": 15,
            "inclusive_minimum": 0,
        },
        "description": {
            "max_length": 16384,
        },
        "handle": {
            "max_length": 195,
        },
        "hidden_modules": {
            "max_items": 64,
        },
        "link_count": {
            "inclusive_maximum": 2147483647,
        },
        "name": {
            "max_length": 200,
        },
        "summary": {
            "max_length": 120,
        },
        "user_count": {
            "inclusive_maximum": 2147483647,
        },
        "visible_modules": {
            "max_items": 64,
        },
    }

    @cached_property
    def openapi_types(_):
        return {
            "avatar": (str, none_type),
            "banner": (int, none_type),
            "created_at": (datetime,),
            "description": (str, none_type),
            "handle": (str,),
            "handles": ([str], none_type),
            "hidden_modules": ([str], none_type),
            "is_managed": (bool,),
            "is_open_membership": (bool,),
            "link_count": (int,),
            "modified_at": (datetime,),
            "name": (str,),
            "provisioned_by": (str,),
            "summary": (str, none_type),
            "user_count": (int,),
            "visible_modules": ([str], none_type),
        }

    attribute_map = {
        "avatar": "avatar",
        "banner": "banner",
        "created_at": "created_at",
        "description": "description",
        "handle": "handle",
        "handles": "handles",
        "hidden_modules": "hidden_modules",
        "is_managed": "is_managed",
        "is_open_membership": "is_open_membership",
        "link_count": "link_count",
        "modified_at": "modified_at",
        "name": "name",
        "provisioned_by": "provisioned_by",
        "summary": "summary",
        "user_count": "user_count",
        "visible_modules": "visible_modules",
    }
    read_only_vars = {
        "handles",
        "is_open_membership",
        "link_count",
        "provisioned_by",
        "user_count",
    }

    def __init__(
        self_,
        handle: str,
        name: str,
        avatar: Union[str, none_type, UnsetType] = unset,
        banner: Union[int, none_type, UnsetType] = unset,
        created_at: Union[datetime, UnsetType] = unset,
        description: Union[str, none_type, UnsetType] = unset,
        handles: Union[List[str], none_type, UnsetType] = unset,
        hidden_modules: Union[List[str], none_type, UnsetType] = unset,
        is_managed: Union[bool, UnsetType] = unset,
        is_open_membership: Union[bool, UnsetType] = unset,
        link_count: Union[int, UnsetType] = unset,
        modified_at: Union[datetime, UnsetType] = unset,
        provisioned_by: Union[str, UnsetType] = unset,
        summary: Union[str, none_type, UnsetType] = unset,
        user_count: Union[int, UnsetType] = unset,
        visible_modules: Union[List[str], none_type, UnsetType] = unset,
        **kwargs,
    ):
        """
        Team attributes

        :param avatar: Unicode representation of the avatar for the team, limited to a single grapheme of at most 64 bytes.
        :type avatar: str, none_type, optional

        :param banner: Banner selection for the team
        :type banner: int, none_type, optional

        :param created_at: Creation date of the team
        :type created_at: datetime, optional

        :param description: Free-form markdown description/content for the team's homepage
        :type description: str, none_type, optional

        :param handle: The team's identifier. Limited to 195 bytes.
        :type handle: str

        :param handles: Collection of handles associated with the team.
        :type handles: [str], none_type, optional

        :param hidden_modules: Collection of hidden modules for the team. Duplicates are removed, then at most 64 modules are allowed.
        :type hidden_modules: [str], none_type, optional

        :param is_managed: Whether the team is managed from an external source
        :type is_managed: bool, optional

        :param is_open_membership: Whether any user can join the team without an invitation.
        :type is_open_membership: bool, optional

        :param link_count: The number of links belonging to the team
        :type link_count: int, optional

        :param modified_at: Modification date of the team
        :type modified_at: datetime, optional

        :param name: The name of the team. Can't be blank.
        :type name: str

        :param provisioned_by: The mechanism that created the team, such as ``teams_api`` , ``teams_terraform`` , or ``teams_ui``.
            Omitted when unknown.
        :type provisioned_by: str, optional

        :param summary: A brief summary of the team, derived from the ``description``
        :type summary: str, none_type, optional

        :param user_count: The number of users belonging to the team
        :type user_count: int, optional

        :param visible_modules: Collection of visible modules for the team. Duplicates are removed, then at most 64 modules are allowed.
        :type visible_modules: [str], none_type, optional
        """
        if avatar is not unset:
            kwargs["avatar"] = avatar
        if banner is not unset:
            kwargs["banner"] = banner
        if created_at is not unset:
            kwargs["created_at"] = created_at
        if description is not unset:
            kwargs["description"] = description
        if handles is not unset:
            kwargs["handles"] = handles
        if hidden_modules is not unset:
            kwargs["hidden_modules"] = hidden_modules
        if is_managed is not unset:
            kwargs["is_managed"] = is_managed
        if is_open_membership is not unset:
            kwargs["is_open_membership"] = is_open_membership
        if link_count is not unset:
            kwargs["link_count"] = link_count
        if modified_at is not unset:
            kwargs["modified_at"] = modified_at
        if provisioned_by is not unset:
            kwargs["provisioned_by"] = provisioned_by
        if summary is not unset:
            kwargs["summary"] = summary
        if user_count is not unset:
            kwargs["user_count"] = user_count
        if visible_modules is not unset:
            kwargs["visible_modules"] = visible_modules
        super().__init__(kwargs)

        self_.handle = handle
        self_.name = name
