# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    none_type,
    unset,
    UnsetType,
)


class MetricFilteringRuleSummaryAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "count": (int,),
            "deployment_status": (str,),
            "enforcement": (str,),
            "modified_at": (datetime,),
            "modified_by_handle": (str, none_type),
            "name": (str,),
            "version": (int,),
        }

    attribute_map = {
        "count": "count",
        "deployment_status": "deployment_status",
        "enforcement": "enforcement",
        "modified_at": "modified_at",
        "modified_by_handle": "modified_by_handle",
        "name": "name",
        "version": "version",
    }

    def __init__(
        self_,
        count: int,
        enforcement: str,
        modified_at: datetime,
        modified_by_handle: Union[str, none_type],
        name: str,
        version: int,
        deployment_status: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes of a combined filtering rule summary.

        :param count: Number of configured entries of all four entry types (metric names; prefixes; except prefixes; except metric names). Configured entries and not expanded matches; equals the single-rule meta.page.total_filtered_count without filters or search.
        :type count: int

        :param deployment_status: Deployment status of the Agent rule. Agent rows only.
        :type deployment_status: str, optional

        :param enforcement: Where the rule is enforced: ``agent`` or ``server``.
        :type enforcement: str

        :param modified_at: Time the rule was last modified.
        :type modified_at: datetime

        :param modified_by_handle: Handle of the user who last modified the rule.
        :type modified_by_handle: str, none_type

        :param name: Name of the filtering rule.
        :type name: str

        :param version: Version of the filtering rule.
        :type version: int
        """
        if deployment_status is not unset:
            kwargs["deployment_status"] = deployment_status
        super().__init__(kwargs)

        self_.count = count
        self_.enforcement = enforcement
        self_.modified_at = modified_at
        self_.modified_by_handle = modified_by_handle
        self_.name = name
        self_.version = version
