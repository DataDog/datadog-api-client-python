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
    from datadog_api_client_incident_response.v2.model.escalation_policy_step_target_config import (
        EscalationPolicyStepTargetConfig,
    )
    from datadog_api_client_incident_response.v2.model.escalation_policy_step_target_type import (
        EscalationPolicyStepTargetType,
    )


class EscalationPolicyStepTarget(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_incident_response.v2.model.escalation_policy_step_target_config import (
            EscalationPolicyStepTargetConfig,
        )
        from datadog_api_client_incident_response.v2.model.escalation_policy_step_target_type import (
            EscalationPolicyStepTargetType,
        )

        return {
            "config": (EscalationPolicyStepTargetConfig,),
            "id": (str,),
            "type": (EscalationPolicyStepTargetType,),
        }

    attribute_map = {
        "config": "config",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        config: Union[EscalationPolicyStepTargetConfig, UnsetType] = unset,
        id: Union[str, UnsetType] = unset,
        type: Union[EscalationPolicyStepTargetType, UnsetType] = unset,
        **kwargs,
    ):
        """
        Defines a single escalation target within a step for an escalation policy creation or update request. Contains ``id`` , ``type`` , and optional ``config``. For preview agent targets, ``id`` can be omitted; the server generates an identifier. Agent targets are in preview and are subject to change. Contact `Datadog Support <https://docs.datadoghq.com/help/>`_ for access.

        :param config: Configuration for an escalation target, such as schedule position.
        :type config: EscalationPolicyStepTargetConfig, optional

        :param id: Specifies the unique identifier for this target.
        :type id: str, optional

        :param type: Specifies the type of escalation target: ``users`` , ``schedules`` , ``teams`` , or ``agent``. The ``agent`` target is in preview and is subject to change. Contact `Datadog Support <https://docs.datadoghq.com/help/>`_ for access. An agent must be the only target in the first step and must be followed by a human escalation step.
        :type type: EscalationPolicyStepTargetType, optional
        """
        if config is not unset:
            kwargs["config"] = config
        if id is not unset:
            kwargs["id"] = id
        if type is not unset:
            kwargs["type"] = type
        super().__init__(kwargs)
