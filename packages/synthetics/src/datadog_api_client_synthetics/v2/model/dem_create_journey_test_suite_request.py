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
    from datadog_api_client_synthetics.v2.model.dem_create_journey_test_suite_data import DemCreateJourneyTestSuiteData


class DemCreateJourneyTestSuiteRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_synthetics.v2.model.dem_create_journey_test_suite_data import (
            DemCreateJourneyTestSuiteData,
        )

        return {
            "data": (DemCreateJourneyTestSuiteData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: DemCreateJourneyTestSuiteData, **kwargs):
        """
        Request body for creating a test suite for a DEM journey.

        :param data: Data object for a create test suite request.
        :type data: DemCreateJourneyTestSuiteData
        """
        super().__init__(kwargs)

        self_.data = data
