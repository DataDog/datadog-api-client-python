# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


class BetweenModeQueryExpandedPrefixesItem(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        return {
            "events": ([str],),
            "path_limit": (float,),
        }

    attribute_map = {
        "events": "events",
        "path_limit": "path_limit",
    }

    def __init__(self_, events: List[str], path_limit: Union[float, UnsetType] = unset, **kwargs):
        """
        Between Mode Query Expanded Prefixes Item.

        :param events: Events.
        :type events: [str]

        :param path_limit: Path limit.
        :type path_limit: float, optional
        """
        if path_limit is not unset:
            kwargs["path_limit"] = path_limit
        super().__init__(kwargs)

        self_.events = events
