# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Any, Dict, List, Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    date,
    datetime,
    none_type,
    unset,
    UnsetType,
    UUID,
)


class ActionPlatformConnectionAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "acting_user_can_resolve": (bool,),
            "created_at": (str,),
            "description": (str,),
            "environment": (str,),
            "external_secrets_manager": (
                {
                    str: (
                        bool,
                        date,
                        datetime,
                        dict,
                        float,
                        int,
                        list,
                        str,
                        UUID,
                        none_type,
                    )
                },
                none_type,
            ),
            "integration": (
                {
                    str: (
                        bool,
                        date,
                        datetime,
                        dict,
                        float,
                        int,
                        list,
                        str,
                        UUID,
                        none_type,
                    )
                },
            ),
            "is_favorite": (bool,),
            "last_updated": (str,),
            "name": (str,),
            "runner_id": (str, none_type),
            "tags": ([str],),
        }

    attribute_map = {
        "acting_user_can_resolve": "acting_user_can_resolve",
        "created_at": "created_at",
        "description": "description",
        "environment": "environment",
        "external_secrets_manager": "external_secrets_manager",
        "integration": "integration",
        "is_favorite": "is_favorite",
        "last_updated": "last_updated",
        "name": "name",
        "runner_id": "runner_id",
        "tags": "tags",
    }

    def __init__(
        self_,
        acting_user_can_resolve: Union[bool, UnsetType] = unset,
        created_at: Union[str, UnsetType] = unset,
        description: Union[str, UnsetType] = unset,
        environment: Union[str, UnsetType] = unset,
        external_secrets_manager: Union[Dict[str, Any], none_type, UnsetType] = unset,
        integration: Union[Dict[str, Any], UnsetType] = unset,
        is_favorite: Union[bool, UnsetType] = unset,
        last_updated: Union[str, UnsetType] = unset,
        name: Union[str, UnsetType] = unset,
        runner_id: Union[str, none_type, UnsetType] = unset,
        tags: Union[List[str], UnsetType] = unset,
        **kwargs,
    ):
        """
        Action connection attributes.

        :param acting_user_can_resolve: Whether the caller may resolve credentials.
        :type acting_user_can_resolve: bool, optional

        :param created_at: Creation timestamp.
        :type created_at: str, optional

        :param description: Connection description.
        :type description: str, optional

        :param environment: Connection environment.
        :type environment: str, optional

        :param external_secrets_manager: External secrets manager configuration.
        :type external_secrets_manager: {str: (bool, date, datetime, dict, float, int, list, str, UUID, none_type,)}, none_type, optional

        :param integration: Integration-specific connection configuration.
        :type integration: {str: (bool, date, datetime, dict, float, int, list, str, UUID, none_type,)}, optional

        :param is_favorite: Whether the connection is a favorite.
        :type is_favorite: bool, optional

        :param last_updated: Last update timestamp.
        :type last_updated: str, optional

        :param name: Connection name.
        :type name: str, optional

        :param runner_id: Runner identifier.
        :type runner_id: str, none_type, optional

        :param tags: Connection tags.
        :type tags: [str], optional
        """
        if acting_user_can_resolve is not unset:
            kwargs["acting_user_can_resolve"] = acting_user_can_resolve
        if created_at is not unset:
            kwargs["created_at"] = created_at
        if description is not unset:
            kwargs["description"] = description
        if environment is not unset:
            kwargs["environment"] = environment
        if external_secrets_manager is not unset:
            kwargs["external_secrets_manager"] = external_secrets_manager
        if integration is not unset:
            kwargs["integration"] = integration
        if is_favorite is not unset:
            kwargs["is_favorite"] = is_favorite
        if last_updated is not unset:
            kwargs["last_updated"] = last_updated
        if name is not unset:
            kwargs["name"] = name
        if runner_id is not unset:
            kwargs["runner_id"] = runner_id
        if tags is not unset:
            kwargs["tags"] = tags
        super().__init__(kwargs)
