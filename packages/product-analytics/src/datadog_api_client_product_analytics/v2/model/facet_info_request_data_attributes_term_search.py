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


class FacetInfoRequestDataAttributesTermSearch(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }

    attribute_map = {
        "value": "value",
    }

    def __init__(self_, value: Union[str, UnsetType] = unset, **kwargs):
        """
        Term-level search configuration for filtering facet values by an exact or partial term match.

        :param value: The term string to match against facet values.
        :type value: str, optional
        """
        if value is not unset:
            kwargs["value"] = value
        super().__init__(kwargs)
