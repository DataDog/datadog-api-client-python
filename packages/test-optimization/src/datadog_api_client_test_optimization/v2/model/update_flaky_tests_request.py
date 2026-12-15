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
    from datadog_api_client_test_optimization.v2.model.update_flaky_tests_request_data import (
        UpdateFlakyTestsRequestData,
    )


class UpdateFlakyTestsRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_test_optimization.v2.model.update_flaky_tests_request_data import (
            UpdateFlakyTestsRequestData,
        )

        return {
            "data": (UpdateFlakyTestsRequestData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: UpdateFlakyTestsRequestData, **kwargs):
        """
        Request to update the state of multiple flaky tests.

        :param data: The JSON:API data for updating flaky test states.
        :type data: UpdateFlakyTestsRequestData
        """
        super().__init__(kwargs)

        self_.data = data
