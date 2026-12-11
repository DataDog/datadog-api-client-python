# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client_security_findings.v2.model.severity_modifier_rule_type import SeverityModifierRuleType


class SeverityModifierRuleReorderItem(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_security_findings.v2.model.severity_modifier_rule_type import SeverityModifierRuleType

        return {
            "id": (UUID,),
            "type": (SeverityModifierRuleType,),
        }

    attribute_map = {
        "id": "id",
        "type": "type",
    }

    def __init__(self_, id: UUID, type: SeverityModifierRuleType, **kwargs):
        """
        A reference to a severity modifier rule used for reordering.

        :param id: The ID of the severity modifier rule.
        :type id: UUID

        :param type: The JSON:API type for severity modifier rules.
        :type type: SeverityModifierRuleType
        """
        super().__init__(kwargs)

        self_.id = id
        self_.type = type
