# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Any, Union

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    date,
    datetime,
    none_type,
    unset,
    UnsetType,
    UUID,
)


class TimelineCellContentCustomAttributeUpdate(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "current": (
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
            "display_name": (str,),
            "is_multi": (bool,),
            "previous": (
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
            "type": (str,),
        }

    attribute_map = {
        "current": "current",
        "display_name": "display_name",
        "is_multi": "is_multi",
        "previous": "previous",
        "type": "type",
    }

    def __init__(
        self_,
        display_name: str,
        current: Union[Any, UnsetType] = unset,
        is_multi: Union[bool, UnsetType] = unset,
        previous: Union[Any, UnsetType] = unset,
        type: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        The content of a ``CUSTOM_ATTRIBUTE_UPDATED`` timeline cell.

        :param current: The value of the custom attribute after the change.
        :type current: bool, date, datetime, dict, float, int, list, str, UUID, none_type, optional

        :param display_name: The display name of the custom attribute that changed.
        :type display_name: str

        :param is_multi: Whether the custom attribute holds multiple values.
        :type is_multi: bool, optional

        :param previous: The value of the custom attribute before the change.
        :type previous: bool, date, datetime, dict, float, int, list, str, UUID, none_type, optional

        :param type: The type of the custom attribute, for example ``TEXT`` , ``NUMBER`` , ``SELECT`` , ``USER`` , ``URL`` or ``DATE``.
        :type type: str, optional
        """
        if current is not unset:
            kwargs["current"] = current
        if is_multi is not unset:
            kwargs["is_multi"] = is_multi
        if previous is not unset:
            kwargs["previous"] = previous
        if type is not unset:
            kwargs["type"] = type
        super().__init__(kwargs)

        self_.display_name = display_name
