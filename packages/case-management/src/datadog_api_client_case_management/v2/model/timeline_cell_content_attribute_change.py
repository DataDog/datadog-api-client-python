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


class TimelineCellContentAttributeChange(ModelNormal):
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
            "field": (str,),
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
        }

    attribute_map = {
        "current": "current",
        "field": "field",
        "previous": "previous",
    }

    def __init__(
        self_,
        current: Union[Any, UnsetType] = unset,
        field: Union[str, UnsetType] = unset,
        previous: Union[Any, UnsetType] = unset,
        **kwargs,
    ):
        """
        A change to one field of a work item.

        :param current: The value of the field after the change.
        :type current: bool, date, datetime, dict, float, int, list, str, UUID, none_type, optional

        :param field: The name of the field that changed.
        :type field: str, optional

        :param previous: The value of the field before the change.
        :type previous: bool, date, datetime, dict, float, int, list, str, UUID, none_type, optional
        """
        if current is not unset:
            kwargs["current"] = current
        if field is not unset:
            kwargs["field"] = field
        if previous is not unset:
            kwargs["previous"] = previous
        super().__init__(kwargs)
