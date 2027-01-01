# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v1_20270101.model.backend_retention_grid_query import BackendRetentionGridQuery
    from datadog_api_client.v1_20270101.model.backend_retention_grid_request_request_type import (
        BackendRetentionGridRequestRequestType,
    )


class BackendRetentionGridRequest(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.backend_retention_grid_query import BackendRetentionGridQuery
        from datadog_api_client.v1_20270101.model.backend_retention_grid_request_request_type import (
            BackendRetentionGridRequestRequestType,
        )

        return {
            "query": (BackendRetentionGridQuery,),
            "request_type": (BackendRetentionGridRequestRequestType,),
        }

    attribute_map = {
        "query": "query",
        "request_type": "request_type",
    }

    def __init__(
        self_, query: BackendRetentionGridQuery, request_type: BackendRetentionGridRequestRequestType, **kwargs
    ):
        """
        Backend Retention Grid Request.

        :param query: Backend Retention Grid Query.
        :type query: BackendRetentionGridQuery

        :param request_type: Request type discriminator.
        :type request_type: BackendRetentionGridRequestRequestType
        """
        super().__init__(kwargs)

        self_.query = query
        self_.request_type = request_type
