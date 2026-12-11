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
    from datadog_api_client_bits_ai.v2.model.security_agent_investigation_lineage_process import (
        SecurityAgentInvestigationLineageProcess,
    )


class SecurityAgentInvestigationProcessLineage(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_bits_ai.v2.model.security_agent_investigation_step_entity import (
            SecurityAgentInvestigationStepEntity,
        )
        from datadog_api_client_bits_ai.v2.model.security_agent_investigation_lineage_process import (
            SecurityAgentInvestigationLineageProcess,
        )

        return {
            "entities": ([SecurityAgentInvestigationStepEntity],),
            "processes": ([SecurityAgentInvestigationLineageProcess],),
        }

    attribute_map = {
        "entities": "entities",
        "processes": "processes",
    }

    def __init__(
        self_,
        processes: List[SecurityAgentInvestigationLineageProcess],
        entities: Union[List[SecurityAgentInvestigationStepEntity], UnsetType] = unset,
        **kwargs,
    ):
        """
        A process tree around the processes that an alert was raised on.

        :param entities: The processes that the alert was raised on.
        :type entities: [SecurityAgentInvestigationStepEntity], optional

        :param processes: The processes in the tree.
        :type processes: [SecurityAgentInvestigationLineageProcess]
        """
        if entities is not unset:
            kwargs["entities"] = entities
        super().__init__(kwargs)

        self_.processes = processes
