# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Any, Union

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


class ActionPlatformSavedActionInput(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "name": (str,),
            "value": (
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
            ),
        }

    attribute_map = {
        "name": "name",
        "value": "value",
    }

    def __init__(self_, name: Union[str, UnsetType] = unset, value: Union[Any, UnsetType] = unset, **kwargs):
        """
        Named action input.

        :param name: Input name.
        :type name: str, optional

        :param value: Input value, including expressions and structured values.
        :type value: bool, date, datetime, dict, float, int, list, str, UUID, none_type, optional
        """
        if name is not unset:
            kwargs["name"] = name
        if value is not unset:
            kwargs["value"] = value
        super().__init__(kwargs)
