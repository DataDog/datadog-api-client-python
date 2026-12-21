# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    none_type,
    UUID,
)


class FolderAuthor(ModelNormal):
    _nullable = True

    @cached_property
    def openapi_types(_):
        return {
            "disabled": (bool, none_type),
            "email": (str, none_type),
            "handle": (str, none_type),
            "icon": (str, none_type),
            "id": (int, none_type),
            "name": (str, none_type),
            "title": (str, none_type),
            "uuid": (UUID, none_type),
            "verified": (bool, none_type),
        }

    attribute_map = {
        "disabled": "disabled",
        "email": "email",
        "handle": "handle",
        "icon": "icon",
        "id": "id",
        "name": "name",
        "title": "title",
        "uuid": "uuid",
        "verified": "verified",
    }

    def __init__(
        self_,
        disabled: Union[bool, none_type],
        email: Union[str, none_type],
        handle: Union[str, none_type],
        icon: Union[str, none_type],
        id: Union[int, none_type],
        name: Union[str, none_type],
        title: Union[str, none_type],
        uuid: Union[UUID, none_type],
        verified: Union[bool, none_type],
        **kwargs,
    ):
        """
        The user who created the notebook folder.

        :param disabled: Whether the user is disabled.
        :type disabled: bool, none_type

        :param email: The user's email address.
        :type email: str, none_type

        :param handle: The user's handle.
        :type handle: str, none_type

        :param icon: The URL of the user's icon.
        :type icon: str, none_type

        :param id: The numeric user ID.
        :type id: int, none_type

        :param name: The user's display name.
        :type name: str, none_type

        :param title: The user's title.
        :type title: str, none_type

        :param uuid: The user UUID.
        :type uuid: UUID, none_type

        :param verified: Whether the user is verified.
        :type verified: bool, none_type
        """
        super().__init__(kwargs)

        self_.disabled = disabled
        self_.email = email
        self_.handle = handle
        self_.icon = icon
        self_.id = id
        self_.name = name
        self_.title = title
        self_.uuid = uuid
        self_.verified = verified
