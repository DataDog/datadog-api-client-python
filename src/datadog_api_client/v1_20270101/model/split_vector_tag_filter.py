# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


class SplitVectorTagFilter(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        return {
            "tag_key": (str,),
            "tag_values": ([str],),
        }

    attribute_map = {
        "tag_key": "tag_key",
        "tag_values": "tag_values",
    }

    def __init__(self_, tag_key: str, tag_values: List[str], **kwargs):
        """
        Split Vector Tag Filter.

        :param tag_key: Tag key.
        :type tag_key: str

        :param tag_values: Tag values.
        :type tag_values: [str]
        """
        super().__init__(kwargs)

        self_.tag_key = tag_key
        self_.tag_values = tag_values
