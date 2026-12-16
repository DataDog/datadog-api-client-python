# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelComposed,
    cached_property,
)


class RoutingRuleTransformation(ModelComposed):
    def __init__(self, **kwargs):
        """
        Defines a transformation applied to a Page by a routing rule.

        :param tags: Tags to add to the Page.
        :type tags: [str]

        :param type: Indicates that the transformation adds tags to a Page.
        :type type: RoutingRuleAddTagsTransformationType

        :param field: The Page text field to transform.
        :type field: RoutingRuleTransformationField

        :param string: The non-empty text to prepend, up to 250 characters.
        :type string: str
        """
        super().__init__(kwargs)

    @cached_property
    def _composed_schemas(_):
        # we need this here to make our import statements work
        # we must store _composed_schemas in here so the code is only run
        # when we invoke this method. If we kept this at the class
        # level we would get an error because the class level
        # code would be run when this module is imported, and these composed
        # classes don't exist yet because their module has not finished
        # loading
        from datadog_api_client.v2.model.routing_rule_add_tags_transformation import RoutingRuleAddTagsTransformation
        from datadog_api_client.v2.model.routing_rule_lowercase_transformation import RoutingRuleLowercaseTransformation
        from datadog_api_client.v2.model.routing_rule_uppercase_transformation import RoutingRuleUppercaseTransformation
        from datadog_api_client.v2.model.routing_rule_prepend_transformation import RoutingRulePrependTransformation
        from datadog_api_client.v2.model.routing_rule_replace_transformation import RoutingRuleReplaceTransformation
        from datadog_api_client.v2.model.routing_rule_append_transformation import RoutingRuleAppendTransformation

        return {
            "oneOf": [
                RoutingRuleAddTagsTransformation,
                RoutingRuleLowercaseTransformation,
                RoutingRuleUppercaseTransformation,
                RoutingRulePrependTransformation,
                RoutingRuleReplaceTransformation,
                RoutingRuleAppendTransformation,
            ],
        }
