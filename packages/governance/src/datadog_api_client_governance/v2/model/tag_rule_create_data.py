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
    from datadog_api_client_governance.v2.model.tag_rule_create_attributes import TagRuleCreateAttributes
    from datadog_api_client_governance.v2.model.tag_rule_resource_type import TagRuleResourceType


class TagRuleCreateData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_governance.v2.model.tag_rule_create_attributes import TagRuleCreateAttributes
        from datadog_api_client_governance.v2.model.tag_rule_resource_type import TagRuleResourceType

        return {
            "attributes": (TagRuleCreateAttributes,),
            "type": (TagRuleResourceType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(self_, attributes: TagRuleCreateAttributes, type: TagRuleResourceType, **kwargs):
        """
        Data object for creating a tag rule.

        :param attributes: Attributes that can be supplied when creating a tag rule. If ``tag_value_patterns``
            contains ``*`` , set ``required`` and ``negated`` to different values. If both are ``false`` ,
            the rule has no effect. If both are ``true`` , no value can satisfy the rule.
        :type attributes: TagRuleCreateAttributes

        :param type: JSON:API resource type for a tag rule. Requests accept ``tag_rule`` or ``tag_policy`` ; responses use ``tag_policy``.
        :type type: TagRuleResourceType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
