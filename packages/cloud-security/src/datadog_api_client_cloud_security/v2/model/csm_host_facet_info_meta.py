# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


class CsmHostFacetInfoMeta(ModelNormal):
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
        Metadata for the facet info response.

        :param total_count: The total number of distinct values for this facet.
        :type total_count: int
        """
        super().__init__(kwargs)

        self_.total_count = total_count
