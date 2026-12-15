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
    from datadog_api_client_logs.v2.model.archive_search_create_request_data import ArchiveSearchCreateRequestData


class ArchiveSearchCreateRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_logs.v2.model.archive_search_create_request_data import ArchiveSearchCreateRequestData

        return {
            "data": (ArchiveSearchCreateRequestData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: ArchiveSearchCreateRequestData, **kwargs):
        """
        Request to create an Archive Search.

        :param data: Archive Search object to create.
        :type data: ArchiveSearchCreateRequestData
        """
        super().__init__(kwargs)

        self_.data = data
