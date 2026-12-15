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


class TimelineCellContentLifecycle(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "field": (str,),
            "maintenance_window_name": (str,),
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
        "field": "field",
        "maintenance_window_name": "maintenance_window_name",
        "value": "value",
    }

    def __init__(self_, field: str, value: Any, maintenance_window_name: Union[str, UnsetType] = unset, **kwargs):
        """
        The content of a ``CASE_LIFECYCLE`` timeline cell. A ``field`` of ``status_name`` is a status change.

        :param field: The lifecycle field that changed, for example ``status_name``.
        :type field: str

        :param maintenance_window_name: The name of the maintenance window that caused the change, if any.
        :type maintenance_window_name: str, optional

        :param value: The new value of the field.
        :type value: bool, date, datetime, dict, float, int, list, str, UUID, none_type
        """
        if maintenance_window_name is not unset:
            kwargs["maintenance_window_name"] = maintenance_window_name
        super().__init__(kwargs)

        self_.field = field
        self_.value = value
