# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.logs_patterns_query_data import LogsPatternsQueryData
    from datadog_api_client.v2.model.logs_patterns_query_meta import LogsPatternsQueryMeta


class LogsPatternsQueryResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.logs_patterns_query_data import LogsPatternsQueryData
        from datadog_api_client.v2.model.logs_patterns_query_meta import LogsPatternsQueryMeta

        return {
            "data": (LogsPatternsQueryData,),
            "meta": (LogsPatternsQueryMeta,),
        }

    attribute_map = {
        "data": "data",
        "meta": "meta",
    }

    def __init__(self_, data: LogsPatternsQueryData, meta: Union[LogsPatternsQueryMeta, UnsetType] = unset, **kwargs):
        """
        State of a logs patterns query and, once available, its patterns.

        :param data: A logs patterns query.
        :type data: LogsPatternsQueryData

        :param meta: Metadata about the query execution.
        :type meta: LogsPatternsQueryMeta, optional
        """
        if meta is not unset:
            kwargs["meta"] = meta
        super().__init__(kwargs)

        self_.data = data
