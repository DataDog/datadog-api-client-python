# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


class GeomapViewCustomExtent(ModelNormal):
    validations = {
        "custom_extent": {
            "max_items": 4,
            "min_items": 4,
        },
    }

    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        return {
            "custom_extent": ([float],),
        }

    attribute_map = {
        "custom_extent": "custom_extent",
    }

    def __init__(self_, custom_extent: List[float], **kwargs):
        """
        Geomap View Custom Extent.

        :param custom_extent: Custom extent.
        :type custom_extent: [float]
        """
        super().__init__(kwargs)

        self_.custom_extent = custom_extent
