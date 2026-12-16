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
    from datadog_api_client.v2.model.fleet_config_policies_v2_page import FleetConfigPoliciesV2Page


class FleetConfigPoliciesV2ResponseMeta(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.fleet_config_policies_v2_page import FleetConfigPoliciesV2Page

        return {
            "page": (FleetConfigPoliciesV2Page,),
        }

    attribute_map = {
        "page": "page",
    }

    def __init__(self_, page: FleetConfigPoliciesV2Page, **kwargs):
        """
        Metadata for the configuration policies list response.

        :param page: Pagination metadata for the configuration policies list response.
        :type page: FleetConfigPoliciesV2Page
        """
        super().__init__(kwargs)

        self_.page = page
