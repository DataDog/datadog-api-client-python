# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_cloud_cost_management.v2.model.recommendations_filter_request_scope import (
        RecommendationsFilterRequestScope,
    )
    from datadog_api_client_cloud_cost_management.v2.model.recommendations_filter_request_sort_items import (
        RecommendationsFilterRequestSortItems,
    )


class RecommendationsFilterRequestDataAttributes(ModelNormal):
    validations = {
        "extra_fields": {
            "max_items": 256,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client_cloud_cost_management.v2.model.recommendations_filter_request_scope import (
            RecommendationsFilterRequestScope,
        )
        from datadog_api_client_cloud_cost_management.v2.model.recommendations_filter_request_sort_items import (
            RecommendationsFilterRequestSortItems,
        )

        return {
            "extra_fields": ([str],),
            "filter": (str,),
            "scope": (RecommendationsFilterRequestScope,),
            "sort": ([RecommendationsFilterRequestSortItems],),
            "view": (str,),
        }

    attribute_map = {
        "extra_fields": "extra_fields",
        "filter": "filter",
        "scope": "scope",
        "sort": "sort",
        "view": "view",
    }

    def __init__(
        self_,
        extra_fields: Union[List[str], UnsetType] = unset,
        filter: Union[str, UnsetType] = unset,
        scope: Union[RecommendationsFilterRequestScope, UnsetType] = unset,
        sort: Union[List[RecommendationsFilterRequestSortItems], UnsetType] = unset,
        view: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes used to filter and sort cost recommendations.

        :param extra_fields: Additional fields to return from the recommendation event's custom attributes, selected
            by dotted paths such as ``tags.env`` or wildcard patterns such as ``*target*``.
            Arrays are traversed without indexes. Matched objects and arrays are returned whole.
            A maximum of 256 selectors can be requested. Selectors that match nothing return no field.
        :type extra_fields: [str], optional

        :param filter: Filter expression applied to the recommendations. When supplied, this attribute overrides
            ``data.id`` , including when empty. When omitted, ``data.id`` is used. If the resulting filter
            is empty, it defaults to ``*``. Scope, view, and pagination still apply.
        :type filter: str, optional

        :param scope: Recommendations scope. Defaults to ``ccm`` ; use ``experiment`` for experimental recommendations
            or ``*`` for both. An empty value is treated as ``ccm``.
        :type scope: RecommendationsFilterRequestScope, optional

        :param sort: Ordered list of sort clauses applied to the result set.
        :type sort: [RecommendationsFilterRequestSortItems], optional

        :param view: Status view to return: ``all`` , ``active`` (not dismissed), ``dismissed`` , ``open`` , ``in-progress`` ,
            or ``completed``. Defaults to ``all`` , which returns recommendations in every status.
        :type view: str, optional
        """
        if extra_fields is not unset:
            kwargs["extra_fields"] = extra_fields
        if filter is not unset:
            kwargs["filter"] = filter
        if scope is not unset:
            kwargs["scope"] = scope
        if sort is not unset:
            kwargs["sort"] = sort
        if view is not unset:
            kwargs["view"] = view
        super().__init__(kwargs)
