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


class HostmapGroupBy(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        return {
            "column": (str,),
            "key": (str,),
        }

    attribute_map = {
        "column": "column",
        "key": "key",
    }

    def __init__(self_, column: str, key: Union[str, UnsetType] = unset, **kwargs):
        """
        Group by column definition for entity grouping.
        Specifies how to extract grouping values from entity tables.

        :param column: Column name (e.g., 'cloud_provider', 'tags', 'labels')
        :type column: str

        :param key: Key within the column. Relevant for nested columns like hstore (e.g., 'service' within 'tags')
        :type key: str, optional
        """
        if key is not unset:
            kwargs["key"] = key
        super().__init__(kwargs)

        self_.column = column
