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
    from datadog_api_client.v2.model.spans_query_filter import SpansQueryFilter
    from datadog_api_client.v2.model.spans_query_options import SpansQueryOptions
    from datadog_api_client.v2.model.spans_list_request_page import SpansListRequestPage
    from datadog_api_client.v2.model.spans_sort import SpansSort


class SpansListRequestAttributes(ModelNormal):
    validations = {
        "include_fields": {
            "max_items": 100,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.spans_query_filter import SpansQueryFilter
        from datadog_api_client.v2.model.spans_query_options import SpansQueryOptions
        from datadog_api_client.v2.model.spans_list_request_page import SpansListRequestPage
        from datadog_api_client.v2.model.spans_sort import SpansSort

        return {
            "filter": (SpansQueryFilter,),
            "include_fields": ([str],),
            "options": (SpansQueryOptions,),
            "page": (SpansListRequestPage,),
            "sort": (SpansSort,),
        }

    attribute_map = {
        "filter": "filter",
        "include_fields": "include_fields",
        "options": "options",
        "page": "page",
        "sort": "sort",
    }

    def __init__(
        self_,
        filter: Union[SpansQueryFilter, UnsetType] = unset,
        include_fields: Union[List[str], UnsetType] = unset,
        options: Union[SpansQueryOptions, UnsetType] = unset,
        page: Union[SpansListRequestPage, UnsetType] = unset,
        sort: Union[SpansSort, UnsetType] = unset,
        **kwargs,
    ):
        """
        The object containing all the query parameters.

        :param filter: The search and filter query settings.
        :type filter: SpansQueryFilter, optional

        :param include_fields: Span fields to return, for example ``error.message`` , ``http.*`` , or ``kube_cluster_name``. Each entry matches custom attribute
            paths and tag keys, with or without a leading ``@`` , and ``*`` matches any run of characters.
            Selecting a parent such as ``error`` or ``http`` returns its whole object.
            The ``custom`` , ``tags`` , and ``error`` fields are filtered; top-level span fields such as IDs, ``service`` ,
            ``resource_name`` , ``status`` , and timestamps are always returned.
            When omitted, all fields are returned. At most 100 entries of up to 256 characters each.
        :type include_fields: [str], optional

        :param options: Global query options that are used during the query.
            Note: You should only supply timezone or time offset but not both otherwise the query will fail.
        :type options: SpansQueryOptions, optional

        :param page: Paging attributes for listing spans.
        :type page: SpansListRequestPage, optional

        :param sort: Sort parameters when querying spans.
            The default is ``-timestamp`` (newest first). With ``timestamp`` , results start at ``filter.from`` ,
            so one page may not reach the end of the time range.
            Spans are ordered by their end time ( ``end_timestamp`` ), the same time that ``filter.from``
            and ``filter.to`` apply to.
        :type sort: SpansSort, optional
        """
        if filter is not unset:
            kwargs["filter"] = filter
        if include_fields is not unset:
            kwargs["include_fields"] = include_fields
        if options is not unset:
            kwargs["options"] = options
        if page is not unset:
            kwargs["page"] = page
        if sort is not unset:
            kwargs["sort"] = sort
        super().__init__(kwargs)
