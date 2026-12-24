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
    from datadog_api_client.v2.model.action_platform_saved_action_input import ActionPlatformSavedActionInput


class ActionPlatformSavedActionSnippet(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.action_platform_saved_action_input import ActionPlatformSavedActionInput

        return {
            "action_inputs": ([ActionPlatformSavedActionInput],),
            "completion_gate": (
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
            "connection_id": (str,),
            "connection_integration": (int,),
        }

    attribute_map = {
        "action_inputs": "actionInputs",
        "completion_gate": "completionGate",
        "connection_id": "connectionId",
        "connection_integration": "connectionIntegration",
    }

    def __init__(
        self_,
        action_inputs: Union[List[ActionPlatformSavedActionInput], UnsetType] = unset,
        completion_gate: Union[Dict[str, Any], UnsetType] = unset,
        connection_id: Union[str, UnsetType] = unset,
        connection_integration: Union[int, UnsetType] = unset,
        **kwargs,
    ):
        """
        Reusable action configuration.

        :param action_inputs: Action inputs.
        :type action_inputs: [ActionPlatformSavedActionInput], optional

        :param completion_gate: Completion condition and retry strategy.
        :type completion_gate: {str: (bool, date, datetime, dict, float, int, list, str, UUID, none_type,)}, optional

        :param connection_id: Connection identifier.
        :type connection_id: str, optional

        :param connection_integration: Integration enum value.
        :type connection_integration: int, optional
        """
        if action_inputs is not unset:
            kwargs["action_inputs"] = action_inputs
        if completion_gate is not unset:
            kwargs["completion_gate"] = completion_gate
        if connection_id is not unset:
            kwargs["connection_id"] = connection_id
        if connection_integration is not unset:
            kwargs["connection_integration"] = connection_integration
        super().__init__(kwargs)
