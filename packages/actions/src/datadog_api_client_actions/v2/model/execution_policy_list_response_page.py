# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


class ExecutionPolicyListResponsePage(ModelNormal):
    validations = {
        "total": {
            "inclusive_maximum": 2147483647,
        },
    }

    @cached_property
    def openapi_types(_):
        return {
            "total": (int,),
        }

    attribute_map = {
        "total": "total",
    }

    def __init__(self_, total: int, **kwargs):
        """
        Pagination details.

        :param total: The total number of execution policies matching the query.
        :type total: int
        """
        super().__init__(kwargs)

        self_.total = total
