# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


class SignalGroupingSignalSelection(ModelNormal):
    validations = {
        "query": {
            "max_length": 1000,
            "min_length": 1,
        },
    }

    @cached_property
    def openapi_types(_):
        return {
            "query": (str,),
        }

    attribute_map = {
        "query": "query",
    }

    def __init__(self_, query: str, **kwargs):
        """
        The security signals that can start a group.

        :param query: The Event Platform query that a triggering security signal must match. Cannot contain ``${`` placeholders.
        :type query: str
        """
        super().__init__(kwargs)

        self_.query = query
