# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_usage_metering.v2.model.seat_user_data import SeatUserData
    from datadog_api_client_usage_metering.v2.model.seat_user_meta import SeatUserMeta


class SeatUserDataArray(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_usage_metering.v2.model.seat_user_data import SeatUserData
        from datadog_api_client_usage_metering.v2.model.seat_user_meta import SeatUserMeta

        return {
            "data": ([SeatUserData],),
            "meta": (SeatUserMeta,),
        }

    attribute_map = {
        "data": "data",
        "meta": "meta",
    }

    def __init__(
        self_,
        data: Union[List[SeatUserData], UnsetType] = unset,
        meta: Union[SeatUserMeta, UnsetType] = unset,
        **kwargs,
    ):
        """
        A paginated list of seat user resources with associated pagination metadata.

        :param data: The list of seat users.
        :type data: [SeatUserData], optional

        :param meta: Pagination metadata for the seat users list response.
        :type meta: SeatUserMeta, optional
        """
        if data is not unset:
            kwargs["data"] = data
        if meta is not unset:
            kwargs["meta"] = meta
        super().__init__(kwargs)
