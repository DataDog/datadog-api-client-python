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
    from datadog_api_client_test_optimization.v2.model.test_optimization_get_service_settings_request_attributes import (
        TestOptimizationGetServiceSettingsRequestAttributes,
    )
    from datadog_api_client_test_optimization.v2.model.test_optimization_get_service_settings_request_data_type import (
        TestOptimizationGetServiceSettingsRequestDataType,
    )


class TestOptimizationGetServiceSettingsRequestData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_test_optimization.v2.model.test_optimization_get_service_settings_request_attributes import (
            TestOptimizationGetServiceSettingsRequestAttributes,
        )
        from datadog_api_client_test_optimization.v2.model.test_optimization_get_service_settings_request_data_type import (
            TestOptimizationGetServiceSettingsRequestDataType,
        )

        return {
            "attributes": (TestOptimizationGetServiceSettingsRequestAttributes,),
            "type": (TestOptimizationGetServiceSettingsRequestDataType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: TestOptimizationGetServiceSettingsRequestAttributes,
        type: TestOptimizationGetServiceSettingsRequestDataType,
        **kwargs,
    ):
        """
        Data object for get service settings request.

        :param attributes: Attributes for requesting Test Optimization service settings.
        :type attributes: TestOptimizationGetServiceSettingsRequestAttributes

        :param type: JSON:API type for get service settings request.
            The value must always be ``test_optimization_get_service_settings_request``.
        :type type: TestOptimizationGetServiceSettingsRequestDataType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
