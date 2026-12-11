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
    from datadog_api_client_code_security.v2.model.analysis_response_data import AnalysisResponseData


class AnalysisResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_code_security.v2.model.analysis_response_data import AnalysisResponseData

        return {
            "data": (AnalysisResponseData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: AnalysisResponseData, **kwargs):
        """
        The response payload from running static analysis on source code.

        :param data: The primary data object in the analysis response.
        :type data: AnalysisResponseData
        """
        super().__init__(kwargs)

        self_.data = data
