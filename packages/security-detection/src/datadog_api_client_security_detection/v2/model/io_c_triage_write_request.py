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
    from datadog_api_client_security_detection.v2.model.io_c_triage_write_request_data import IoCTriageWriteRequestData


class IoCTriageWriteRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_security_detection.v2.model.io_c_triage_write_request_data import (
            IoCTriageWriteRequestData,
        )

        return {
            "data": (IoCTriageWriteRequestData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: IoCTriageWriteRequestData, **kwargs):
        """
        Request body for creating or updating an indicator triage state.

        :param data: Data object for the triage write request.
        :type data: IoCTriageWriteRequestData
        """
        super().__init__(kwargs)

        self_.data = data
