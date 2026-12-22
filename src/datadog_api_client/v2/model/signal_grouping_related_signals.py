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


class SignalGroupingRelatedSignals(ModelNormal):
    validations = {
        "lookback": {
            "inclusive_maximum": 604800,
            "inclusive_minimum": 3600,
        },
        "query": {
            "max_length": 1000,
            "min_length": 1,
        },
    }

    @cached_property
    def openapi_types(_):
        return {
            "lookback": (int,),
            "query": (str,),
        }

    attribute_map = {
        "lookback": "lookback",
        "query": "query",
    }

    def __init__(self_, query: str, lookback: Union[int, UnsetType] = unset, **kwargs):
        """
        The security signals that can join a group.

        :param lookback: The period, in seconds, used to search for related security signals. Must be between 3600 (1 hour) and 604800 (7 days). If it is omitted, the API stores 14400 (4 hours) and returns it in later responses.
        :type lookback: int, optional

        :param query: The Event Platform query that a related security signal must match. Cannot contain ``${`` placeholders.
        :type query: str
        """
        if lookback is not unset:
            kwargs["lookback"] = lookback
        super().__init__(kwargs)

        self_.query = query
