# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


class ErrorTrackingIngestionTopValue(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "count": (int,),
            "query": (str,),
            "value": (str,),
        }

    attribute_map = {
        "count": "count",
        "query": "query",
        "value": "value",
    }

    def __init__(self_, count: int, query: str, value: str, **kwargs):
        """
        Top value contributing to tracked or skipped errors.

        :param count: Number of errors matching this value.
        :type count: int

        :param query: Event search query that finds the errors matching this value on the source.
        :type query: str

        :param value: Value of the breakdown field.
        :type value: str
        """
        super().__init__(kwargs)

        self_.count = count
        self_.query = query
        self_.value = value
