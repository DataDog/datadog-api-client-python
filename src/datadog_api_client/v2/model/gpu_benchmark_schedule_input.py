# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


class GpuBenchmarkScheduleInput(ModelNormal):
    validations = {
        "cron": {
            "max_length": 100,
        },
    }

    @cached_property
    def openapi_types(_):
        return {
            "cron": (str,),
            "paused": (bool,),
        }

    attribute_map = {
        "cron": "cron",
        "paused": "paused",
    }

    def __init__(self_, cron: Union[str, UnsetType] = unset, paused: Union[bool, UnsetType] = unset, **kwargs):
        """
        Sets the benchmark's schedule, as the caller. On update, it replaces the schedule as a
        whole, and ``{}`` removes it.

        :param cron: A 5-field cron expression, evaluated in UTC, that fires at most once an hour. Empty
            removes the schedule.
        :type cron: str, optional

        :param paused: Keeps the cron without starting runs.
        :type paused: bool, optional
        """
        if cron is not unset:
            kwargs["cron"] = cron
        if paused is not unset:
            kwargs["paused"] = paused
        super().__init__(kwargs)
