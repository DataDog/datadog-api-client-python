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


class CaseIncludedUserAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "active": (bool,),
            "email": (str,),
            "handle": (str,),
            "name": (str,),
        }

    attribute_map = {
        "active": "active",
        "email": "email",
        "handle": "handle",
        "name": "name",
    }

    def __init__(
        self_,
        active: Union[bool, UnsetType] = unset,
        email: Union[str, UnsetType] = unset,
        handle: Union[str, UnsetType] = unset,
        name: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes of a user referenced by a work item.

        :param active: Whether the user is active.
        :type active: bool, optional

        :param email: The email address of the user.
        :type email: str, optional

        :param handle: The Datadog handle of the user.
        :type handle: str, optional

        :param name: The display name of the user.
        :type name: str, optional
        """
        if active is not unset:
            kwargs["active"] = active
        if email is not unset:
            kwargs["email"] = email
        if handle is not unset:
            kwargs["handle"] = handle
        if name is not unset:
            kwargs["name"] = name
        super().__init__(kwargs)
