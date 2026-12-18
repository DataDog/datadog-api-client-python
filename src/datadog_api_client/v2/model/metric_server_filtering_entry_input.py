# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.metric_server_filtering_entry_type import MetricServerFilteringEntryType


class MetricServerFilteringEntryInput(ModelNormal):
    validations = {
        "value": {
            "max_length": 200,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.metric_server_filtering_entry_type import MetricServerFilteringEntryType

        return {
            "type": (MetricServerFilteringEntryType,),
            "value": (str,),
        }

    attribute_map = {
        "type": "type",
        "value": "value",
    }

    def __init__(self_, type: MetricServerFilteringEntryType, value: str, **kwargs):
        """
        Entry of a Server filtering rule write. Prefix ( ``metric_server_filtering_prefixes`` ) and except-prefix ( ``metric_server_filtering_except_prefixes`` ) entries must be literal metric-name prefixes ending in ``.`` (for example, ``myapp.`` or ``a.b.`` ), starting with a letter and containing only letters, digits, periods, and underscores. Wildcard ``*`` (including match-all ``*`` and glob syntax such as ``myapp.*`` ) and partial prefixes without a trailing dot (such as ``s`` or ``myapp`` ) are not allowed on writes. Exact metric name entries ( ``metric_server_filtering_metric_names`` , ``metric_server_filtering_except_metric_names`` ) remain exact metric names with no trailing dot required.

        :param type: Server filtering entry type.
        :type type: MetricServerFilteringEntryType

        :param value: Entry value. For ``metric_server_filtering_prefixes`` and ``metric_server_filtering_except_prefixes`` , the value must be a literal metric-name prefix ending in ``.`` (for example, ``myapp.`` or ``a.b.`` ), starting with a letter and containing only letters, digits, periods, and underscores; wildcard ``*`` (including match-all ``*`` and ``myapp.*`` ) and partial prefixes without a trailing dot (such as ``s`` or ``myapp`` ) are not allowed on writes. For ``metric_server_filtering_metric_names`` and ``metric_server_filtering_except_metric_names`` , an exact metric name (no trailing dot required).
        :type value: str
        """
        super().__init__(kwargs)

        self_.type = type
        self_.value = value
