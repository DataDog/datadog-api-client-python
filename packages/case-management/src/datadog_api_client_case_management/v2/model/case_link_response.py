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
    from datadog_api_client_case_management.v2.model.case_link import CaseLink


class CaseLinkResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_case_management.v2.model.case_link import CaseLink

        return {
            "data": (CaseLink,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: CaseLink, **kwargs):
        """
        Response containing a single work item link.

        :param data: A directional link representing a relationship between two entities. At least one entity must be a work item.
        :type data: CaseLink
        """
        super().__init__(kwargs)

        self_.data = data
