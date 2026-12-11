# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_rum.v2.model.rum_archive_sessions_search_data import RumArchiveSessionsSearchData


class RumArchiveSessionsSearchRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_rum.v2.model.rum_archive_sessions_search_data import RumArchiveSessionsSearchData

        return {
            "data": (RumArchiveSessionsSearchData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: RumArchiveSessionsSearchData, **kwargs):
        """
        JSON:API document.

        :param data: JSON:API resource.
        :type data: RumArchiveSessionsSearchData
        """
        super().__init__(kwargs)

        self_.data = data
