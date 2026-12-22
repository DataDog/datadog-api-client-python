# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.fleet_access_scope import FleetAccessScope
    from datadog_api_client.v2.model.fleet_access_scopes_response_meta import FleetAccessScopesResponseMeta


class FleetAccessScopesResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.fleet_access_scope import FleetAccessScope
        from datadog_api_client.v2.model.fleet_access_scopes_response_meta import FleetAccessScopesResponseMeta

        return {
            "data": ([FleetAccessScope],),
            "meta": (FleetAccessScopesResponseMeta,),
        }

    attribute_map = {
        "data": "data",
        "meta": "meta",
    }

    def __init__(self_, data: List[FleetAccessScope], meta: FleetAccessScopesResponseMeta, **kwargs):
        """
        Response containing a page of access scopes.

        :param data: The access scopes on this page.
        :type data: [FleetAccessScope]

        :param meta: Metadata of the list response.
        :type meta: FleetAccessScopesResponseMeta
        """
        super().__init__(kwargs)

        self_.data = data
        self_.meta = meta
