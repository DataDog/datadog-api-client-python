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
    from datadog_api_client_case_management.v2.model.case_update_due_date import CaseUpdateDueDate


class CaseUpdateDueDateRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_case_management.v2.model.case_update_due_date import CaseUpdateDueDate

        return {
            "data": (CaseUpdateDueDate,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: CaseUpdateDueDate, **kwargs):
        """
        Request payload for updating a work item's due date.

        :param data: Data object for updating a work item's due date.
        :type data: CaseUpdateDueDate
        """
        super().__init__(kwargs)

        self_.data = data
