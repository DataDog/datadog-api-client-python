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
    from datadog_api_client_case_management.v2.model.case_update_custom_attribute import CaseUpdateCustomAttribute


class CaseUpdateCustomAttributeRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_case_management.v2.model.case_update_custom_attribute import CaseUpdateCustomAttribute

        return {
            "data": (CaseUpdateCustomAttribute,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: CaseUpdateCustomAttribute, **kwargs):
        """
        Work item update custom attribute request

        :param data: Work item update custom attribute
        :type data: CaseUpdateCustomAttribute
        """
        super().__init__(kwargs)

        self_.data = data
