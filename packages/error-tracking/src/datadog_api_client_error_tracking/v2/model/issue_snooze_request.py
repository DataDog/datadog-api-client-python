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
    from datadog_api_client_error_tracking.v2.model.issue_snooze_request_data import IssueSnoozeRequestData


class IssueSnoozeRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_error_tracking.v2.model.issue_snooze_request_data import IssueSnoozeRequestData

        return {
            "data": (IssueSnoozeRequestData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: IssueSnoozeRequestData, **kwargs):
        """
        Snooze issue request payload.

        :param data: Snooze issue request.
        :type data: IssueSnoozeRequestData
        """
        super().__init__(kwargs)

        self_.data = data
