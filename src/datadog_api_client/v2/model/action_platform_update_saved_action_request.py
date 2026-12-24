# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Any, Dict, Union, TYPE_CHECKING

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
    from datadog_api_client.v2.model.action_platform_update_saved_action_request_data import (
        ActionPlatformUpdateSavedActionRequestData,
    )


class ActionPlatformUpdateSavedActionRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.action_platform_update_saved_action_request_data import (
            ActionPlatformUpdateSavedActionRequestData,
        )

        return {
            "data": (ActionPlatformUpdateSavedActionRequestData,),
            "meta": (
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
                },
            ),
        }

    attribute_map = {
        "data": "data",
        "meta": "meta",
    }

    def __init__(
        self_,
        data: ActionPlatformUpdateSavedActionRequestData,
        meta: Union[Dict[str, Any], UnsetType] = unset,
        **kwargs,
    ):
        """
        Request document.

        :param data: Request resource. The path parameter selects the action to update.
        :type data: ActionPlatformUpdateSavedActionRequestData

        :param meta: Optional policy_attributes metadata.
        :type meta: {str: (bool, date, datetime, dict, float, int, list, str, UUID, none_type,)}, optional
        """
        if meta is not unset:
            kwargs["meta"] = meta
        super().__init__(kwargs)

        self_.data = data
