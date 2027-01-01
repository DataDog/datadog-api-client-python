# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Any, Dict

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    date,
    datetime,
    none_type,
    UUID,
)


class LogsPatternSample(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "attributes": (
                {
                    str: (
                        bool,
                        date,
                        datetime,
                        dict,
                        float,
                        int,
                        list,
                        str,
                        UUID,
                        none_type,
                    )
                },
            ),
            "id": (str,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
    }

    def __init__(self_, attributes: Dict[str, Any], id: str, **kwargs):
        """
        A sample log that matches the pattern.

        :param attributes: Content of the log.
        :type attributes: {str: (bool, date, datetime, dict, float, int, list, str, UUID, none_type,)}

        :param id: Unique ID of the log.
        :type id: str
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
