# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


class FleetConfigPoliciesV2Page(ModelNormal):
    validations = {
        "total_count": {
            "inclusive_minimum": 0,
        },
    }

    @cached_property
    def openapi_types(_):
        return {
            "total_count": (int,),
        }

    attribute_map = {
        "total_count": "total_count",
    }

    def __init__(self_, total_count: int, **kwargs):
        """
        Pagination metadata for the configuration policies list response.

        :param total_count: Total number of configuration policies returned for the organization.
        :type total_count: int
        """
        super().__init__(kwargs)

        self_.total_count = total_count
