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
    from datadog_api_client_status_pages.v2.model.status_page_data_relationships_last_modified_by_user_data import (
        StatusPageDataRelationshipsLastModifiedByUserData,
    )


class StatusPageDataRelationshipsLastModifiedByUser(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_status_pages.v2.model.status_page_data_relationships_last_modified_by_user_data import (
            StatusPageDataRelationshipsLastModifiedByUserData,
        )

        return {
            "data": (StatusPageDataRelationshipsLastModifiedByUserData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: StatusPageDataRelationshipsLastModifiedByUserData, **kwargs):
        """
        The Datadog user who last modified the status page.

        :param data: The data object identifying the Datadog user who last modified the status page.
        :type data: StatusPageDataRelationshipsLastModifiedByUserData
        """
        super().__init__(kwargs)

        self_.data = data
