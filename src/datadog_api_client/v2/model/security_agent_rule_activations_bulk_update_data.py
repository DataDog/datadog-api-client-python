# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.security_agent_rule_activations_bulk_update_attributes import (
        SecurityAgentRuleActivationsBulkUpdateAttributes,
    )
    from datadog_api_client.v2.model.security_agent_rule_activations_bulk_update_type import (
        SecurityAgentRuleActivationsBulkUpdateType,
    )


class SecurityAgentRuleActivationsBulkUpdateData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_rule_activations_bulk_update_attributes import (
            SecurityAgentRuleActivationsBulkUpdateAttributes,
        )
        from datadog_api_client.v2.model.security_agent_rule_activations_bulk_update_type import (
            SecurityAgentRuleActivationsBulkUpdateType,
        )

        return {
            "attributes": (SecurityAgentRuleActivationsBulkUpdateAttributes,),
            "type": (SecurityAgentRuleActivationsBulkUpdateType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: SecurityAgentRuleActivationsBulkUpdateAttributes,
        type: SecurityAgentRuleActivationsBulkUpdateType,
        **kwargs,
    ):
        """
        Request data object for bulk updating detection rule activations.

        :param attributes: Attributes for bulk updating detection rule activations.
        :type attributes: SecurityAgentRuleActivationsBulkUpdateAttributes

        :param type: Resource type for bulk updating Bits Security Analyst detection rule activations.
        :type type: SecurityAgentRuleActivationsBulkUpdateType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
