# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_monitors.v2.model.downtime_meta_page import DowntimeMetaPage


class DowntimeMeta(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_monitors.v2.model.downtime_meta_page import DowntimeMetaPage

        return {
            "page": (DowntimeMetaPage,),
        }

    attribute_map = {
        "page": "page",
    }

    def __init__(self_, page: Union[DowntimeMetaPage, UnsetType] = unset, **kwargs):
        """
        Pagination metadata returned by the API.

        :param page: Object containing the total filtered count.
        :type page: DowntimeMetaPage, optional
        """
        if page is not unset:
            kwargs["page"] = page
        super().__init__(kwargs)
