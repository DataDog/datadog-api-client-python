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
    from datadog_api_client_case_management.v2.model.case_update_attributes import CaseUpdateAttributes


class CaseUpdateAttributesRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_case_management.v2.model.case_update_attributes import CaseUpdateAttributes

        return {
            "data": (CaseUpdateAttributes,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: CaseUpdateAttributes, **kwargs):
        """
        Work item update attributes request

        :param data: Work item update attributes
        :type data: CaseUpdateAttributes
        """
        super().__init__(kwargs)

        self_.data = data
