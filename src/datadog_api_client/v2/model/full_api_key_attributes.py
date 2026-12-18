# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    none_type,
    unset,
    UnsetType,
)


class FullAPIKeyAttributes(ModelNormal):
    validations = {
        "last4": {
            "max_length": 4,
            "min_length": 4,
        },
    }

    @cached_property
    def openapi_types(_):
        return {
            "category": (str,),
            "created_at": (datetime,),
            "date_last_used": (datetime, none_type),
            "key": (str,),
            "last4": (str,),
            "modified_at": (datetime,),
            "name": (str, none_type),
            "private_action_runner_enroll_enabled": (bool,),
            "remote_config_read_enabled": (bool,),
        }

    attribute_map = {
        "category": "category",
        "created_at": "created_at",
        "date_last_used": "date_last_used",
        "key": "key",
        "last4": "last4",
        "modified_at": "modified_at",
        "name": "name",
        "private_action_runner_enroll_enabled": "private_action_runner_enroll_enabled",
        "remote_config_read_enabled": "remote_config_read_enabled",
    }
    read_only_vars = {
        "created_at",
        "date_last_used",
        "key",
        "last4",
        "modified_at",
    }

    def __init__(
        self_,
        category: Union[str, UnsetType] = unset,
        created_at: Union[datetime, UnsetType] = unset,
        date_last_used: Union[datetime, none_type, UnsetType] = unset,
        key: Union[str, UnsetType] = unset,
        last4: Union[str, UnsetType] = unset,
        modified_at: Union[datetime, UnsetType] = unset,
        name: Union[str, none_type, UnsetType] = unset,
        private_action_runner_enroll_enabled: Union[bool, UnsetType] = unset,
        remote_config_read_enabled: Union[bool, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes of a full API key.

        :param category: The category of the API key.
        :type category: str, optional

        :param created_at: Creation date of the API key.
        :type created_at: datetime, optional

        :param date_last_used: Date the API Key was last used
        :type date_last_used: datetime, none_type, optional

        :param key: The API key.
        :type key: str, optional

        :param last4: The last four characters of the API key.
        :type last4: str, optional

        :param modified_at: Date the API key was last modified.
        :type modified_at: datetime, optional

        :param name: Name of the API key.
        :type name: str, none_type, optional

        :param private_action_runner_enroll_enabled: Whether the API key can enroll a Private Action Runner.
        :type private_action_runner_enroll_enabled: bool, optional

        :param remote_config_read_enabled: The remote config read enabled status.
        :type remote_config_read_enabled: bool, optional
        """
        if category is not unset:
            kwargs["category"] = category
        if created_at is not unset:
            kwargs["created_at"] = created_at
        if date_last_used is not unset:
            kwargs["date_last_used"] = date_last_used
        if key is not unset:
            kwargs["key"] = key
        if last4 is not unset:
            kwargs["last4"] = last4
        if modified_at is not unset:
            kwargs["modified_at"] = modified_at
        if name is not unset:
            kwargs["name"] = name
        if private_action_runner_enroll_enabled is not unset:
            kwargs["private_action_runner_enroll_enabled"] = private_action_runner_enroll_enabled
        if remote_config_read_enabled is not unset:
            kwargs["remote_config_read_enabled"] = remote_config_read_enabled
        super().__init__(kwargs)
