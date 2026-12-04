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
    from datadog_api_client_rum.v2.model.sourcemaps_list_meta_page import SourcemapsListMetaPage


class SourcemapsListMeta(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_rum.v2.model.sourcemaps_list_meta_page import SourcemapsListMetaPage

        return {
            "page": (SourcemapsListMetaPage,),
        }

    attribute_map = {
        "page": "page",
    }

    def __init__(self_, page: SourcemapsListMetaPage, **kwargs):
        """
        Pagination metadata for the source maps list response.

        :param page: Page information for the source maps list response.
        :type page: SourcemapsListMetaPage
        """
        super().__init__(kwargs)

        self_.page = page
