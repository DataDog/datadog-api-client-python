# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    none_type,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.metric_filtering_pagination import MetricFilteringPagination


class MetricServerFilteringRuleMeta(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.metric_filtering_pagination import MetricFilteringPagination

        return {
            "enforcement": (str,),
            "modified_at": (datetime,),
            "modified_by_handle": (str, none_type),
            "name": (str,),
            "page": (MetricFilteringPagination,),
            "version": (int,),
        }

    attribute_map = {
        "enforcement": "enforcement",
        "modified_at": "modified_at",
        "modified_by_handle": "modified_by_handle",
        "name": "name",
        "page": "page",
        "version": "version",
    }

    def __init__(
        self_,
        enforcement: str,
        modified_at: datetime,
        modified_by_handle: Union[str, none_type],
        name: str,
        page: MetricFilteringPagination,
        version: int,
        **kwargs,
    ):
        """
        Server filtering rule metadata.

        :param enforcement: Where the rule is enforced: ``agent`` or ``server``.
        :type enforcement: str

        :param modified_at: Time the rule was last modified.
        :type modified_at: datetime

        :param modified_by_handle: Handle of the user who last modified the rule.
        :type modified_by_handle: str, none_type

        :param name: Name of the filtering rule.
        :type name: str

        :param page: Pagination information.
        :type page: MetricFilteringPagination

        :param version: Version of the filtering rule.
        :type version: int
        """
        super().__init__(kwargs)

        self_.enforcement = enforcement
        self_.modified_at = modified_at
        self_.modified_by_handle = modified_by_handle
        self_.name = name
        self_.page = page
        self_.version = version
