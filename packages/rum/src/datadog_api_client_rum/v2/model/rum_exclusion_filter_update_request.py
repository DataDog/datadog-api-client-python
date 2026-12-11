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
    from datadog_api_client_rum.v2.model.rum_exclusion_filter_update_data import RumExclusionFilterUpdateData


class RumExclusionFilterUpdateRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_rum.v2.model.rum_exclusion_filter_update_data import RumExclusionFilterUpdateData

        return {
            "data": (RumExclusionFilterUpdateData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: RumExclusionFilterUpdateData, **kwargs):
        """
        The exclusion filter body to update.

        :param data: The exclusion filter properties to update.
        :type data: RumExclusionFilterUpdateData
        """
        super().__init__(kwargs)

        self_.data = data
