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


class PaginatedResponseMeta(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "count": (int,),
            "filtered_total": (int,),
            "limit": (int,),
            "offset": (int,),
            "total": (int,),
        }

    attribute_map = {
        "count": "count",
        "filtered_total": "filtered_total",
        "limit": "limit",
        "offset": "offset",
        "total": "total",
    }

    def __init__(
        self_, count: int, limit: int, offset: int, total: int, filtered_total: Union[int, UnsetType] = unset, **kwargs
    ):
        """
        Metadata for scores response.

        :param count: Number of entities in this response.
        :type count: int

        :param filtered_total: On campaign lists, the number of campaigns that match the filters. ``total`` is then the number of campaigns in the organization.
        :type filtered_total: int, optional

        :param limit: Pagination limit.
        :type limit: int

        :param offset: Pagination offset.
        :type offset: int

        :param total: Total number of entities available.
        :type total: int
        """
        if filtered_total is not unset:
            kwargs["filtered_total"] = filtered_total
        super().__init__(kwargs)

        self_.count = count
        self_.limit = limit
        self_.offset = offset
        self_.total = total
