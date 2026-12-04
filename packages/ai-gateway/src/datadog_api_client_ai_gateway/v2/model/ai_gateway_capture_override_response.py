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
    from datadog_api_client_ai_gateway.v2.model.ai_gateway_capture_override_response_data import (
        AiGatewayCaptureOverrideResponseData,
    )


class AiGatewayCaptureOverrideResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_ai_gateway.v2.model.ai_gateway_capture_override_response_data import (
            AiGatewayCaptureOverrideResponseData,
        )

        return {
            "data": (AiGatewayCaptureOverrideResponseData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: AiGatewayCaptureOverrideResponseData, **kwargs):
        """
        Response containing a data capture override after creation or replacement.

        :param data: Saved data capture override with its identifier, mode, scope, and revision.
        :type data: AiGatewayCaptureOverrideResponseData
        """
        super().__init__(kwargs)

        self_.data = data
