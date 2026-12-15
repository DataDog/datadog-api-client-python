# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


class SavedFiltersListMeta(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "offset": (int,),
            "total": (int,),
        }

    attribute_map = {
        "offset": "offset",
        "total": "total",
    }

    def __init__(self_, offset: int, total: int, **kwargs):
        """
        Pagination metadata for a saved filters list response.

        :param offset: The page offset used for this response.
        :type offset: int

        :param total: The total number of saved filters matching the request, across all pages.
        :type total: int
        """
        super().__init__(kwargs)

        self_.offset = offset
        self_.total = total
