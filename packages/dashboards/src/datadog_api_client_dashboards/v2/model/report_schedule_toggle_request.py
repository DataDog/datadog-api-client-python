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
    from datadog_api_client_dashboards.v2.model.report_schedule_toggle_request_data import (
        ReportScheduleToggleRequestData,
    )


class ReportScheduleToggleRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_dashboards.v2.model.report_schedule_toggle_request_data import (
            ReportScheduleToggleRequestData,
        )

        return {
            "data": (ReportScheduleToggleRequestData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: ReportScheduleToggleRequestData, **kwargs):
        """
        Request body for toggling a report schedule.

        :param data: The JSON:API data object for a report schedule toggle request.
        :type data: ReportScheduleToggleRequestData
        """
        super().__init__(kwargs)

        self_.data = data
