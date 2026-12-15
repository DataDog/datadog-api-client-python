# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


class SecurityAgentInvestigationSignalOccurrences(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "count": (int,),
        }

    attribute_map = {
        "count": "count",
    }

    def __init__(self_, count: int, **kwargs):
        """
        Signals the same detection rule generated in the 30 days up to the investigation, including this one.
        Absent when the count is unavailable.

        :param count: Number of signals.
        :type count: int
        """
        super().__init__(kwargs)

        self_.count = count
