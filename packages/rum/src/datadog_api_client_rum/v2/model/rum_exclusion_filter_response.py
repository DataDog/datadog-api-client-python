# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_rum.v2.model.rum_exclusion_filter_data import RumExclusionFilterData


class RumExclusionFilterResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_rum.v2.model.rum_exclusion_filter_data import RumExclusionFilterData

        return {
            "data": (RumExclusionFilterData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: Union[RumExclusionFilterData, UnsetType] = unset, **kwargs):
        """
        An exclusion filter response body.

        :param data: An exclusion filter.
        :type data: RumExclusionFilterData, optional
        """
        if data is not unset:
            kwargs["data"] = data
        super().__init__(kwargs)
