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


class APIKeyCreateAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "category": (str,),
            "name": (str,),
            "private_action_runner_enroll_enabled": (bool,),
            "remote_config_read_enabled": (bool,),
        }

    attribute_map = {
        "category": "category",
        "name": "name",
        "private_action_runner_enroll_enabled": "private_action_runner_enroll_enabled",
        "remote_config_read_enabled": "remote_config_read_enabled",
    }

    def __init__(
        self_,
        name: str,
        category: Union[str, UnsetType] = unset,
        private_action_runner_enroll_enabled: Union[bool, UnsetType] = unset,
        remote_config_read_enabled: Union[bool, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes used to create an API Key.

        :param category: The APIKeyCreateAttributes category.
        :type category: str, optional

        :param name: Name of the API key.
        :type name: str

        :param private_action_runner_enroll_enabled: Whether the API key can enroll a Private Action Runner.
        :type private_action_runner_enroll_enabled: bool, optional

        :param remote_config_read_enabled: The APIKeyCreateAttributes remote_config_read_enabled.
        :type remote_config_read_enabled: bool, optional
        """
        if category is not unset:
            kwargs["category"] = category
        if private_action_runner_enroll_enabled is not unset:
            kwargs["private_action_runner_enroll_enabled"] = private_action_runner_enroll_enabled
        if remote_config_read_enabled is not unset:
            kwargs["remote_config_read_enabled"] = remote_config_read_enabled
        super().__init__(kwargs)

        self_.name = name
