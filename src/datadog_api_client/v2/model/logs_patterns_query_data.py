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
    from datadog_api_client.v2.model.logs_patterns_query_attributes import LogsPatternsQueryAttributes
    from datadog_api_client.v2.model.logs_patterns_query_type import LogsPatternsQueryType


class LogsPatternsQueryData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.logs_patterns_query_attributes import LogsPatternsQueryAttributes
        from datadog_api_client.v2.model.logs_patterns_query_type import LogsPatternsQueryType

        return {
            "attributes": (LogsPatternsQueryAttributes,),
            "id": (str,),
            "type": (LogsPatternsQueryType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(self_, attributes: LogsPatternsQueryAttributes, id: str, type: LogsPatternsQueryType, **kwargs):
        """
        A logs patterns query.

        :param attributes: Status and results of a logs patterns query.
        :type attributes: LogsPatternsQueryAttributes

        :param id: Identifier of the query, used to poll it or cancel it while it is running.
        :type id: str

        :param type: Type of the logs patterns query resource.
        :type type: LogsPatternsQueryType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
