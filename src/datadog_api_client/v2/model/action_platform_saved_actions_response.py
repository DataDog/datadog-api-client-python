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
    from datadog_api_client.v2.model.action_platform_saved_action import ActionPlatformSavedAction
    from datadog_api_client.v2.model.action_platform_saved_actions_meta import ActionPlatformSavedActionsMeta


class ActionPlatformSavedActionsResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.action_platform_saved_action import ActionPlatformSavedAction
        from datadog_api_client.v2.model.action_platform_saved_actions_meta import ActionPlatformSavedActionsMeta

        return {
            "data": ([ActionPlatformSavedAction],),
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
            "meta": (ActionPlatformSavedActionsMeta,),
        }

    attribute_map = {
        "data": "data",
        "included": "included",
        "meta": "meta",
    }

    def __init__(
        self_,
        data: List[ActionPlatformSavedAction],
        included: Union[List[Dict[str, Any]], UnsetType] = unset,
        meta: Union[ActionPlatformSavedActionsMeta, UnsetType] = unset,
        **kwargs,
    ):
        """
        Response document.

        :param data: Returned resources.
        :type data: [ActionPlatformSavedAction]

        :param included: Included related resources.
        :type included: [{str: (bool, date, datetime, dict, float, int, list, str, UUID, none_type,)}], optional

        :param meta: Saved action pagination metadata.
        :type meta: ActionPlatformSavedActionsMeta, optional
        """
        if included is not unset:
            kwargs["included"] = included
        if meta is not unset:
            kwargs["meta"] = meta
        super().__init__(kwargs)

        self_.data = data
