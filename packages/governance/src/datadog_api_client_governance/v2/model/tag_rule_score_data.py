# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_governance.v2.model.tag_rule_score_attributes import TagRuleScoreAttributes
    from datadog_api_client_governance.v2.model.tag_rule_score_resource_type import TagRuleScoreResourceType


class TagRuleScoreData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_governance.v2.model.tag_rule_score_attributes import TagRuleScoreAttributes
        from datadog_api_client_governance.v2.model.tag_rule_score_resource_type import TagRuleScoreResourceType

        return {
            "attributes": (TagRuleScoreAttributes,),
            "id": (str,),
            "type": (TagRuleScoreResourceType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(self_, attributes: TagRuleScoreAttributes, id: str, type: TagRuleScoreResourceType, **kwargs):
        """
        A compliance score resource for a tag rule.

        :param attributes: Attributes of a tag rule compliance score.
        :type attributes: TagRuleScoreAttributes

        :param id: The unique identifier of the compliance score resource.
        :type id: str

        :param type: JSON:API resource type for a tag rule compliance score. Responses use ``tag_policy_score``.
        :type type: TagRuleScoreResourceType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
