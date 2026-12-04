# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_case_management.v2.model.case_view import CaseView


class CaseViewsResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_case_management.v2.model.case_view import CaseView

        return {
            "data": ([CaseView],),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: List[CaseView], **kwargs):
        """
        Response containing a list of work item views.

        :param data: A list of work item views.
        :type data: [CaseView]
        """
        super().__init__(kwargs)

        self_.data = data
