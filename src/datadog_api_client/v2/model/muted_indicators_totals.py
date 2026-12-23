# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


class MutedIndicatorsTotals(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "all": (int,),
            "_global": (int,),
            "org": (int,),
        }

    attribute_map = {
        "all": "all",
        "_global": "global",
        "org": "org",
    }

    def __init__(self_, all: int, _global: int, org: int, **kwargs):
        """
        Number of muted indicators matching the query, broken down by scope. An indicator muted both
        globally and by the organization counts toward ``all`` , ``global`` , and ``org``.

        :param all: Number of matching indicators, regardless of scope.
        :type all: int

        :param _global: Number of matching indicators on the global known-good list.
        :type _global: int

        :param org: Number of matching indicators muted by the organization.
        :type org: int
        """
        super().__init__(kwargs)

        self_.all = all
        self_._global = _global
        self_.org = org
