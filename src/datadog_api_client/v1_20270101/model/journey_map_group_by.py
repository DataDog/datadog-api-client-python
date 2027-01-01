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


class JourneyMapGroupBy(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        return {
            "facet": (str,),
            "source": (str,),
            "value_filters": ([str],),
        }

    attribute_map = {
        "facet": "facet",
        "source": "source",
        "value_filters": "value_filters",
    }

    def __init__(self_, facet: str, value_filters: List[str], source: Union[str, UnsetType] = unset, **kwargs):
        """
        Journey Map Group By.

        :param facet: Facet to group by. Must be a valid tag name.
        :type facet: str

        :param source: The source of the facet (e.g. for profiles facets)
        :type source: str, optional

        :param value_filters: Value filters.
        :type value_filters: [str]
        """
        if source is not unset:
            kwargs["source"] = source
        super().__init__(kwargs)

        self_.facet = facet
        self_.value_filters = value_filters
