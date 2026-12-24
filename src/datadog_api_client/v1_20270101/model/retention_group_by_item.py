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
    from datadog_api_client.v1_20270101.model.retention_group_by_item_sort import RetentionGroupByItemSort
    from datadog_api_client.v1_20270101.model.retention_group_by_item_target import RetentionGroupByItemTarget


class RetentionGroupByItem(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.retention_group_by_item_sort import RetentionGroupByItemSort
        from datadog_api_client.v1_20270101.model.retention_group_by_item_target import RetentionGroupByItemTarget

        return {
            "facet": (str,),
            "limit": (float,),
            "should_exclude_missing": (bool,),
            "sort": (RetentionGroupByItemSort,),
            "source": (str,),
            "target": (RetentionGroupByItemTarget,),
        }

    attribute_map = {
        "facet": "facet",
        "limit": "limit",
        "should_exclude_missing": "should_exclude_missing",
        "sort": "sort",
        "source": "source",
        "target": "target",
    }

    def __init__(
        self_,
        facet: str,
        target: RetentionGroupByItemTarget,
        limit: Union[float, UnsetType] = unset,
        should_exclude_missing: Union[bool, UnsetType] = unset,
        sort: Union[RetentionGroupByItemSort, UnsetType] = unset,
        source: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Retention Group By Item.

        :param facet: Facet or attribute name.
        :type facet: str

        :param limit: Limit.
        :type limit: float, optional

        :param should_exclude_missing: Should exclude missing.
        :type should_exclude_missing: bool, optional

        :param sort: Sorting configuration for the results.
        :type sort: RetentionGroupByItemSort, optional

        :param source: Source.
        :type source: str, optional

        :param target: Retention Group By Item Target.
        :type target: RetentionGroupByItemTarget
        """
        if limit is not unset:
            kwargs["limit"] = limit
        if should_exclude_missing is not unset:
            kwargs["should_exclude_missing"] = should_exclude_missing
        if sort is not unset:
            kwargs["sort"] = sort
        if source is not unset:
            kwargs["source"] = source
        super().__init__(kwargs)

        self_.facet = facet
        self_.target = target
