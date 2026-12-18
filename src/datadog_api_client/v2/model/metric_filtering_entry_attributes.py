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


class MetricFilteringEntryAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "attached_policies": ([str],),
            "updated_timestamp": (int,),
            "value": (str,),
        }

    attribute_map = {
        "attached_policies": "attached_policies",
        "updated_timestamp": "updated_timestamp",
        "value": "value",
    }

    def __init__(
        self_,
        value: str,
        attached_policies: Union[List[str], UnsetType] = unset,
        updated_timestamp: Union[int, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes of a cross-rule filtering entry.

        :param attached_policies: IDs of the rules of the same kind that contain the entry. For except-prefix and except-metric-name entries, these are the rules that declare the entry, not where it applies: exemptions are global.
        :type attached_policies: [str], optional

        :param updated_timestamp: When the entry was added to the rule in Unix seconds.
        :type updated_timestamp: int, optional

        :param value: Entry value. Prefix ( ``metric_<agent|server>_filtering_prefixes`` ) and except-prefix ( ``metric_<agent|server>_filtering_except_prefixes`` ) entries must be literal metric-name prefixes ending in ``.`` (for example, ``myapp.`` or ``a.b.`` ), starting with a letter and containing only letters, digits, periods, and underscores. Wildcard ``*`` (including match-all ``*`` and glob syntax such as ``myapp.*`` ) and partial prefixes without a trailing dot (such as ``s`` or ``myapp`` ) are not allowed on writes. Exact metric name entries ( ``metric_<agent|server>_filtering_metric_names`` , ``metric_<agent|server>_filtering_except_metric_names`` ) remain exact metric names with no trailing dot required.
        :type value: str
        """
        if attached_policies is not unset:
            kwargs["attached_policies"] = attached_policies
        if updated_timestamp is not unset:
            kwargs["updated_timestamp"] = updated_timestamp
        super().__init__(kwargs)

        self_.value = value
