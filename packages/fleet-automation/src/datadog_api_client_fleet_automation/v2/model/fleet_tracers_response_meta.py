# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


class FleetTracersResponseMeta(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "total_filtered_count": (int,),
        }

    attribute_map = {
        "total_filtered_count": "total_filtered_count",
    }

    def __init__(self_, total_filtered_count: Union[int, UnsetType] = unset, **kwargs):
        """
        Metadata for the list of tracers response.

        :param total_filtered_count: Total number of tracers matching the filter criteria across all pages.
        :type total_filtered_count: int, optional
        """
        if total_filtered_count is not unset:
            kwargs["total_filtered_count"] = total_filtered_count
        super().__init__(kwargs)
