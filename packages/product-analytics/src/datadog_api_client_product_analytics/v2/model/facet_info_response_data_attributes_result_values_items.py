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


class FacetInfoResponseDataAttributesResultValuesItems(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "count": (int,),
            "value": (str,),
        }

    attribute_map = {
        "count": "count",
        "value": "value",
    }

    def __init__(self_, count: Union[int, UnsetType] = unset, value: Union[str, UnsetType] = unset, **kwargs):
        """
        A single facet value with its occurrence count in the dataset.

        :param count: The number of records that have this facet value.
        :type count: int, optional

        :param value: The facet value (for example, a browser name or country code).
        :type value: str, optional
        """
        if count is not unset:
            kwargs["count"] = count
        if value is not unset:
            kwargs["value"] = value
        super().__init__(kwargs)
