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
    from datadog_api_client_actions.v2.model.execution_policy_list_response_page import ExecutionPolicyListResponsePage


class ExecutionPolicyListResponseMeta(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_actions.v2.model.execution_policy_list_response_page import (
            ExecutionPolicyListResponsePage,
        )

        return {
            "page": (ExecutionPolicyListResponsePage,),
        }

    attribute_map = {
        "page": "page",
    }

    def __init__(self_, page: ExecutionPolicyListResponsePage, **kwargs):
        """
        Pagination metadata for the list of execution policies.

        :param page: Pagination details.
        :type page: ExecutionPolicyListResponsePage
        """
        super().__init__(kwargs)

        self_.page = page
