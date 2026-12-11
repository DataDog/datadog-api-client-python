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
    from datadog_api_client_feature_flags.v2.model.saved_filter_summary_data import SavedFilterSummaryData
    from datadog_api_client_feature_flags.v2.model.saved_filters_list_meta import SavedFiltersListMeta


class SavedFiltersListResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_feature_flags.v2.model.saved_filter_summary_data import SavedFilterSummaryData
        from datadog_api_client_feature_flags.v2.model.saved_filters_list_meta import SavedFiltersListMeta

        return {
            "data": ([SavedFilterSummaryData],),
            "meta": (SavedFiltersListMeta,),
        }

    attribute_map = {
        "data": "data",
        "meta": "meta",
    }

    def __init__(
        self_, data: List[SavedFilterSummaryData], meta: Union[SavedFiltersListMeta, UnsetType] = unset, **kwargs
    ):
        """
        Response containing a page of saved filters.

        :param data: The saved filters in this page.
        :type data: [SavedFilterSummaryData]

        :param meta: Pagination metadata for a saved filters list response.
        :type meta: SavedFiltersListMeta, optional
        """
        if meta is not unset:
            kwargs["meta"] = meta
        super().__init__(kwargs)

        self_.data = data
