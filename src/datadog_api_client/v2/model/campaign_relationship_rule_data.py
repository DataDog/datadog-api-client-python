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
    from datadog_api_client.v2.model.rule_type import RuleType


class CampaignRelationshipRuleData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.rule_type import RuleType

        return {
            "id": (str,),
            "type": (RuleType,),
        }

    attribute_map = {
        "id": "id",
        "type": "type",
    }

    def __init__(self_, id: str, type: RuleType, **kwargs):
        """
        A reference to a rule.

        :param id: The unique ID for a scorecard rule.
        :type id: str

        :param type: The JSON:API type for scorecard rules.
        :type type: RuleType
        """
        super().__init__(kwargs)

        self_.id = id
        self_.type = type
