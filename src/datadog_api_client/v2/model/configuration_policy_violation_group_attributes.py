# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    unset,
    UnsetType,
)


class ConfigurationPolicyViolationGroupAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "evaluated_at": (datetime,),
            "group_key": (str,),
            "group_values": ([str],),
            "resource_type": (str,),
        }

    attribute_map = {
        "evaluated_at": "evaluated_at",
        "group_key": "group_key",
        "group_values": "group_values",
        "resource_type": "resource_type",
    }

    def __init__(
        self_,
        group_key: str,
        group_values: List[str],
        resource_type: str,
        evaluated_at: Union[datetime, UnsetType] = unset,
        **kwargs,
    ):
        """
        A group of violations of a configuration policy.

        :param evaluated_at: When the violations in this group were last evaluated.
        :type evaluated_at: datetime, optional

        :param group_key: The user ID or team ID the group is keyed by, depending on ``group_by``.
        :type group_key: str

        :param group_values: The team IDs (when grouped by user) or user IDs (when grouped by team) in violation.
        :type group_values: [str]

        :param resource_type: The kind of resource in violation.
        :type resource_type: str
        """
        if evaluated_at is not unset:
            kwargs["evaluated_at"] = evaluated_at
        super().__init__(kwargs)

        self_.group_key = group_key
        self_.group_values = group_values
        self_.resource_type = resource_type
