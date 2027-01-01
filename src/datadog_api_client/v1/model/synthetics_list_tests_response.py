# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v1.model.synthetics_list_tests_response_meta import SyntheticsListTestsResponseMeta
    from datadog_api_client.v1.model.synthetics_test_details_without_steps import SyntheticsTestDetailsWithoutSteps


class SyntheticsListTestsResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1.model.synthetics_list_tests_response_meta import SyntheticsListTestsResponseMeta
        from datadog_api_client.v1.model.synthetics_test_details_without_steps import SyntheticsTestDetailsWithoutSteps

        return {
            "meta": (SyntheticsListTestsResponseMeta,),
            "tests": ([SyntheticsTestDetailsWithoutSteps],),
        }

    attribute_map = {
        "meta": "meta",
        "tests": "tests",
    }

    def __init__(
        self_,
        meta: Union[SyntheticsListTestsResponseMeta, UnsetType] = unset,
        tests: Union[List[SyntheticsTestDetailsWithoutSteps], UnsetType] = unset,
        **kwargs,
    ):
        """
        Synthetic test configurations.
        Search responses also include ``total`` (matches before per-test access filtering) and ``facets`` (value counts).
        ``total`` can report 10,000 even when more tests match. Do not treat that value as an exact total.
        In TypeScript, these are available as ``response.additionalProperties?.total`` and
        ``response.additionalProperties?.facets``.

        :param meta: Metadata for paginated responses from the Get the list of all Synthetic tests endpoint.
            The Search Synthetic tests with filters endpoint does not return this metadata.
        :type meta: SyntheticsListTestsResponseMeta, optional

        :param tests: Array of Synthetic tests configuration.
        :type tests: [SyntheticsTestDetailsWithoutSteps], optional
        """
        if meta is not unset:
            kwargs["meta"] = meta
        if tests is not unset:
            kwargs["tests"] = tests
        super().__init__(kwargs)
