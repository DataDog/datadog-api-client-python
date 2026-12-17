# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.recommendations_filter_request_scope import RecommendationsFilterRequestScope
    from datadog_api_client.v2.model.recommendations_filter_request_sort_items import (
        RecommendationsFilterRequestSortItems,
    )


class RecommendationsFilterRequestDataAttributes(ModelNormal):
    validations = {
        "extra_fields": {
            "max_items": 256,
        },
        "projection": {
            "max_items": 256,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.recommendations_filter_request_scope import RecommendationsFilterRequestScope
        from datadog_api_client.v2.model.recommendations_filter_request_sort_items import (
            RecommendationsFilterRequestSortItems,
        )

        return {
            "extra_fields": ([str],),
            "filter": (str,),
            "_from": (str,),
            "projection": ([str],),
            "scope": (RecommendationsFilterRequestScope,),
            "sort": ([RecommendationsFilterRequestSortItems],),
            "to": (str,),
            "view": (str,),
        }

    attribute_map = {
        "extra_fields": "extra_fields",
        "filter": "filter",
        "_from": "from",
        "projection": "projection",
        "scope": "scope",
        "sort": "sort",
        "to": "to",
        "view": "view",
    }

    def __init__(
        self_,
        extra_fields: Union[List[str], UnsetType] = unset,
        filter: Union[str, UnsetType] = unset,
        _from: Union[str, UnsetType] = unset,
        projection: Union[List[str], UnsetType] = unset,
        scope: Union[RecommendationsFilterRequestScope, UnsetType] = unset,
        sort: Union[List[RecommendationsFilterRequestSortItems], UnsetType] = unset,
        to: Union[str, UnsetType] = unset,
        view: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes used to filter and sort cost recommendations.

        :param extra_fields: Additional fields to return from the recommendation event's custom attributes, selected
            by dotted paths such as ``tags.env`` or wildcard patterns such as ``*target*``.
            Arrays are traversed without indexes. Matched objects and arrays are returned whole.
            A maximum of 256 selectors can be requested. Selectors that match nothing return no field.
            Deprecated: use ``projection`` , which keeps the structure of the selected fields.
            A request can't have both ``extra_fields`` and ``projection``. **Deprecated**.
        :type extra_fields: [str], optional

        :param filter: Filter expression applied to the recommendations. When supplied, this attribute overrides
            ``data.id`` , including when empty. When omitted, ``data.id`` is used. If the resulting filter
            is empty, it defaults to ``*``. Scope, view, and pagination still apply.
        :type filter: str, optional

        :param _from: Start of the time range to read, inclusive. Accepts an ISO 8601 date and time (for example,
            ``2026-11-30T12:00:00Z`` ; a time without an offset is UTC), a date ( ``2026-11-30`` , read as 00:00 UTC),
            a Unix timestamp, or date math. A number is a Unix timestamp in seconds when that is at most
            10 years after the current time, and in milliseconds otherwise. Date math starts from ``now`` , or
            from a timestamp followed by ``||`` (for example, ``2026-11-30||+12h`` ), and applies any number of
            ``+`` or ``-`` steps (for example, ``now-7d`` ) and ``/`` rounding steps (for example, ``now/d`` ), with the
            units ``y`` , ``M`` , ``w`` , ``d`` , ``h`` or ``H`` (hours), ``m`` , ``s`` , and ``ms``. A step number is at most
            2147483647, and smaller limits apply to some units. Rounding moves ``from`` back to the start of
            the unit. Times are resolved to the millisecond: a fractional time rounds up to the next
            millisecond, and ``meta.window`` shows the rounded range read. Times before 1970 or after 9999
            are rejected. Defaults to 1 day before ``to``. A 1-day range holds exactly one generation, so
            leave out both ``from`` and ``to`` to read the current recommendations.
        :type _from: str, optional

        :param projection: Parts of each recommendation event to return in the ``custom`` and ``tag`` attributes. ``@a.b`` selects
            the attribute ``a.b`` , returned in ``custom.a.b`` ; a bare ``a`` selects the tag ``a`` , returned in ``tag.a``.
            A ``*`` matches any characters within one path segment or tag key, for example ``@actions.*_state``.
            Selected parts keep the event's structure and JSON types: arrays stay arrays, with only the
            selected fields in each element, and a path that ends on an object returns the whole object.
            The other attributes are still returned. A maximum of 256 paths can be requested. A request
            can't have both ``projection`` and ``extra_fields``.

            The default paths ``@code_location.file_path`` , ``@actions.recommender.id`` ,
            ``@actions.ccm_work_item.id`` , ``@actions.ccm_work_item.key`` , and ``@actions.ccm_work_item.status``
            are always added to the request's paths, so each result shows the file that defines the
            resource, when known, and its actions' Cloud Cost Management work items. Add paths for more
            fields, for example ``@code_location.*`` , ``@actions.ccm_work_item.updated_at`` , or
            ``@actions.ccm_work_item.*``. An action without a work item still returns its
            ``recommender.id`` , so the actions stay aligned with the event's ``actions``.
        :type projection: [str], optional

        :param scope: Recommendations scope. Defaults to ``ccm`` ; use ``experiment`` for experimental recommendations
            or ``*`` for both. An empty value is treated as ``ccm``.
        :type scope: RecommendationsFilterRequestScope, optional

        :param sort: Ordered list of sort clauses applied to the result set.
        :type sort: [RecommendationsFilterRequestSortItems], optional

        :param to: End of the time range to read, exclusive, in the same formats as ``from``. Rounding moves ``to``
            forward to the end of the unit. Defaults to now. ``from`` must be before ``to``. A range that holds
            no whole millisecond or no generation returns no recommendations.
        :type to: str, optional

        :param view: Status view to return: ``all`` , ``active`` (not dismissed), ``dismissed`` , ``open`` , ``in-progress`` ,
            or ``completed``. Defaults to ``all`` , which returns recommendations in every status.
            Unless the time range holds only the latest generation, rows match on their stored status.
        :type view: str, optional
        """
        if extra_fields is not unset:
            kwargs["extra_fields"] = extra_fields
        if filter is not unset:
            kwargs["filter"] = filter
        if _from is not unset:
            kwargs["_from"] = _from
        if projection is not unset:
            kwargs["projection"] = projection
        if scope is not unset:
            kwargs["scope"] = scope
        if sort is not unset:
            kwargs["sort"] = sort
        if to is not unset:
            kwargs["to"] = to
        if view is not unset:
            kwargs["view"] = view
        super().__init__(kwargs)
