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
    from datadog_api_client_status_pages.v2.model.status_pages_component_data_relationships_status_page_data import (
        StatusPagesComponentDataRelationshipsStatusPageData,
    )


class StatusPagesComponentDataRelationshipsStatusPage(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_status_pages.v2.model.status_pages_component_data_relationships_status_page_data import (
            StatusPagesComponentDataRelationshipsStatusPageData,
        )

        return {
            "data": (StatusPagesComponentDataRelationshipsStatusPageData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: StatusPagesComponentDataRelationshipsStatusPageData, **kwargs):
        """
        The status page the component belongs to.

        :param data: The data object identifying the status page the component belongs to.
        :type data: StatusPagesComponentDataRelationshipsStatusPageData
        """
        super().__init__(kwargs)

        self_.data = data
