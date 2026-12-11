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
    from datadog_api_client_synthetics.v2.model.synthetics_api_multistep_subtest_data import (
        SyntheticsApiMultistepSubtestData,
    )


class SyntheticsApiMultistepSubtestsResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_synthetics.v2.model.synthetics_api_multistep_subtest_data import (
            SyntheticsApiMultistepSubtestData,
        )

        return {
            "data": ([SyntheticsApiMultistepSubtestData],),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: Union[List[SyntheticsApiMultistepSubtestData], UnsetType] = unset, **kwargs):
        """
        Response containing the list of available subtests for an API multistep test.

        :param data: List of API tests that can be added as subtests.
        :type data: [SyntheticsApiMultistepSubtestData], optional
        """
        if data is not unset:
            kwargs["data"] = data
        super().__init__(kwargs)
