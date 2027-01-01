# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    unset,
    UnsetType,
)


class RuleExecutionLifecycle(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "completed_at": (datetime,),
            "last_successful_started_at": (datetime,),
            "stale": (bool,),
            "started_at": (datetime,),
            "status": (str,),
        }

    attribute_map = {
        "completed_at": "completed_at",
        "last_successful_started_at": "last_successful_started_at",
        "stale": "stale",
        "started_at": "started_at",
        "status": "status",
    }

    def __init__(
        self_,
        stale: bool,
        status: str,
        completed_at: Union[datetime, UnsetType] = unset,
        last_successful_started_at: Union[datetime, UnsetType] = unset,
        started_at: Union[datetime, UnsetType] = unset,
        **kwargs,
    ):
        """
        The latest run of one step of a rule execution. ``evaluation`` computes the outcomes of the rule; ``indexing`` makes them visible in scores and campaigns.

        :param completed_at: End time of the latest run. Omitted while it runs.
        :type completed_at: datetime, optional

        :param last_successful_started_at: Start time of the latest successful run.
        :type last_successful_started_at: datetime, optional

        :param stale: True when the latest run has been ``running`` for too long and has probably stopped.
        :type stale: bool

        :param started_at: Start time of the latest run.
        :type started_at: datetime, optional

        :param status: Status of the latest run, such as ``running`` , ``success`` , or ``error``.
        :type status: str
        """
        if completed_at is not unset:
            kwargs["completed_at"] = completed_at
        if last_successful_started_at is not unset:
            kwargs["last_successful_started_at"] = last_successful_started_at
        if started_at is not unset:
            kwargs["started_at"] = started_at
        super().__init__(kwargs)

        self_.stale = stale
        self_.status = status
