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


class GpuBenchmarkSchedule(ModelNormal):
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
            "set_by": (str,),
        }

    attribute_map = {
        "cron": "cron",
        "paused": "paused",
        "set_by": "set_by",
    }
    read_only_vars = {
        "set_by",
    }

    def __init__(self_, cron: str, paused: bool, set_by: Union[str, UnsetType] = unset, **kwargs):
        """
        Starts a run of the benchmark on a cron, evaluated in UTC, at most once an hour. Runs
        start within a few minutes of each firing, as the user who last set the schedule, and a
        firing is skipped while the benchmark already has an active run or sweep. Not part of
        the run definition.

        :param cron: A 5-field cron expression (minute, hour, day of month, month, day of week).
        :type cron: str

        :param paused: Keeps the cron without starting runs.
        :type paused: bool

        :param set_by: UUID of the user who last set the schedule. Scheduled runs are created as theirs.
        :type set_by: str, optional
        """
        if set_by is not unset:
            kwargs["set_by"] = set_by
        super().__init__(kwargs)

        self_.cron = cron
        self_.paused = paused
