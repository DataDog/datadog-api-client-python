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
    from datadog_api_client_bits_ai.v2.model.security_agent_investigation_step_entity import (
        SecurityAgentInvestigationStepEntity,
    )


class SecurityAgentInvestigationStepDetail(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_bits_ai.v2.model.security_agent_investigation_step_entity import (
            SecurityAgentInvestigationStepEntity,
        )

        return {
            "analysis": (str,),
            "entities": ([SecurityAgentInvestigationStepEntity],),
            "name": (str,),
        }

    attribute_map = {
        "analysis": "analysis",
        "entities": "entities",
        "name": "name",
    }

    def __init__(
        self_,
        name: str,
        analysis: Union[str, UnsetType] = unset,
        entities: Union[List[SecurityAgentInvestigationStepEntity], UnsetType] = unset,
        **kwargs,
    ):
        """
        The full analysis of a step and the entities it looked at.

        :param analysis: The step's full analysis. URLs and email addresses in it are rewritten so they can't be clicked, such
            as ``hxxps://example[.]com``.
        :type analysis: str, optional

        :param entities: The entities the step looked at.
        :type entities: [SecurityAgentInvestigationStepEntity], optional

        :param name: Name of the step, as in ``steps``.
        :type name: str
        """
        if analysis is not unset:
            kwargs["analysis"] = analysis
        if entities is not unset:
            kwargs["entities"] = entities
        super().__init__(kwargs)

        self_.name = name
