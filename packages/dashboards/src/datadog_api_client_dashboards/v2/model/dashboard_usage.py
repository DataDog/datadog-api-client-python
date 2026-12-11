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
    from datadog_api_client_dashboards.v2.model.dashboard_usage_attributes import DashboardUsageAttributes
    from datadog_api_client_dashboards.v2.model.dashboard_usage_type import DashboardUsageType


class DashboardUsage(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_dashboards.v2.model.dashboard_usage_attributes import DashboardUsageAttributes
        from datadog_api_client_dashboards.v2.model.dashboard_usage_type import DashboardUsageType

        return {
            "attributes": (DashboardUsageAttributes,),
            "id": (str,),
            "type": (DashboardUsageType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(self_, attributes: DashboardUsageAttributes, id: str, type: DashboardUsageType, **kwargs):
        """
        A single dashboard usage record.

        :param attributes: Usage statistics for a dashboard. The ``viewer`` field and all view-count fields ( ``total_views`` , ``viewed_at`` , ``total_views_by_type`` ) are populated only when Real User Monitoring (RUM) is active for the org.
        :type attributes: DashboardUsageAttributes

        :param id: The dashboard ID.
        :type id: str

        :param type: The type of the resource. Always ``dashboards-usages``.
        :type type: DashboardUsageType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
