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
    from datadog_api_client.v2.model.routing_rule_transformation_field import RoutingRuleTransformationField
    from datadog_api_client.v2.model.routing_rule_uppercase_transformation_type import (
        RoutingRuleUppercaseTransformationType,
    )


class RoutingRuleUppercaseTransformation(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.routing_rule_transformation_field import RoutingRuleTransformationField
        from datadog_api_client.v2.model.routing_rule_uppercase_transformation_type import (
            RoutingRuleUppercaseTransformationType,
        )

        return {
            "field": (RoutingRuleTransformationField,),
            "type": (RoutingRuleUppercaseTransformationType,),
        }

    attribute_map = {
        "field": "field",
        "type": "type",
    }

    def __init__(self_, field: RoutingRuleTransformationField, type: RoutingRuleUppercaseTransformationType, **kwargs):
        """
        Converts a Page title or description to uppercase.

        :param field: The Page text field to transform.
        :type field: RoutingRuleTransformationField

        :param type: Indicates that the transformation uppercases a Page text field.
        :type type: RoutingRuleUppercaseTransformationType
        """
        super().__init__(kwargs)

        self_.field = field
        self_.type = type
