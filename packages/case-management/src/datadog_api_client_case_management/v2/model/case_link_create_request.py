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
    from datadog_api_client_case_management.v2.model.case_link_create import CaseLinkCreate


class CaseLinkCreateRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_case_management.v2.model.case_link_create import CaseLinkCreate

        return {
            "data": (CaseLinkCreate,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: CaseLinkCreate, **kwargs):
        """
        Request payload for creating a link between two entities.

        :param data: Data object for creating a work item link.
        :type data: CaseLinkCreate
        """
        super().__init__(kwargs)

        self_.data = data
