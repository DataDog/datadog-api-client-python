# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_synthetics.v1.model.synthetics_test_details_without_steps import (
        SyntheticsTestDetailsWithoutSteps,
    )


class SyntheticsListTestsResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_synthetics.v1.model.synthetics_test_details_without_steps import (
            SyntheticsTestDetailsWithoutSteps,
        )

        return {
            "tests": ([SyntheticsTestDetailsWithoutSteps],),
        }

    attribute_map = {
        "tests": "tests",
    }

    def __init__(self_, tests: Union[List[SyntheticsTestDetailsWithoutSteps], UnsetType] = unset, **kwargs):
        """
        Synthetic test configurations.
        Search responses also include ``total`` (matches before per-test access filtering) and ``facets`` (value counts).
        ``total`` can report 10,000 even when more tests match. Do not treat that value as an exact total.
        In TypeScript, these are available as ``response.additionalProperties?.total`` and
        ``response.additionalProperties?.facets``.

        :param tests: Array of Synthetic tests configuration.
        :type tests: [SyntheticsTestDetailsWithoutSteps], optional
        """
        if tests is not unset:
            kwargs["tests"] = tests
        super().__init__(kwargs)
