# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


class LogsPatternTopIndex(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "name": (str,),
            "sampled_count": (int,),
        }

    attribute_map = {
        "name": "name",
        "sampled_count": "sampled_count",
    }

    def __init__(self_, name: str, sampled_count: int, **kwargs):
        """
        Index that holds the most sampled logs of the pattern.

        :param name: Name of the index.
        :type name: str

        :param sampled_count: Number of sampled logs of the pattern in this index.
        :type sampled_count: int
        """
        super().__init__(kwargs)

        self_.name = name
        self_.sampled_count = sampled_count
