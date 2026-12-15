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
    from datadog_api_client_test_optimization.v2.model.test_optimization_update_service_settings_request_data import (
        TestOptimizationUpdateServiceSettingsRequestData,
    )


class TestOptimizationUpdateServiceSettingsRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_test_optimization.v2.model.test_optimization_update_service_settings_request_data import (
            TestOptimizationUpdateServiceSettingsRequestData,
        )

        return {
            "data": (TestOptimizationUpdateServiceSettingsRequestData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: TestOptimizationUpdateServiceSettingsRequestData, **kwargs):
        """
        Request object for updating Test Optimization service settings.

        :param data: Data object for update service settings request.
        :type data: TestOptimizationUpdateServiceSettingsRequestData
        """
        super().__init__(kwargs)

        self_.data = data
