# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Any, Dict, List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    date,
    datetime,
    none_type,
    unset,
    UnsetType,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.action_platform_connection import ActionPlatformConnection
    from datadog_api_client.v2.model.action_platform_connections_meta import ActionPlatformConnectionsMeta


class ActionPlatformConnectionsResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.action_platform_connection import ActionPlatformConnection
        from datadog_api_client.v2.model.action_platform_connections_meta import ActionPlatformConnectionsMeta

        return {
            "data": ([ActionPlatformConnection],),
            "included": (
                [
                    {
                        str: (
                            bool,
                            date,
                            datetime,
                            dict,
                            float,
                            int,
                            list,
                            str,
                            UUID,
                            none_type,
                        )
                    }
                ],
            ),
            "meta": (ActionPlatformConnectionsMeta,),
        }

    attribute_map = {
        "data": "data",
        "included": "included",
        "meta": "meta",
    }

    def __init__(
        self_,
        data: List[ActionPlatformConnection],
        included: Union[List[Dict[str, Any]], UnsetType] = unset,
        meta: Union[ActionPlatformConnectionsMeta, UnsetType] = unset,
        **kwargs,
    ):
        """
        Response document.

        :param data: Returned resources.
        :type data: [ActionPlatformConnection]

        :param included: Included related resources.
        :type included: [{str: (bool, date, datetime, dict, float, int, list, str, UUID, none_type,)}], optional

        :param meta: Connection list metadata. Counts are returned directly in metadata, without a page wrapper.
        :type meta: ActionPlatformConnectionsMeta, optional
        """
        if included is not unset:
            kwargs["included"] = included
        if meta is not unset:
            kwargs["meta"] = meta
        super().__init__(kwargs)

        self_.data = data
