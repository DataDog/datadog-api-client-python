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
    from datadog_api_client.v2.model.routing_rule_prepend_transformation_type import (
        RoutingRulePrependTransformationType,
    )


class RoutingRulePrependTransformation(ModelNormal):
    validations = {
        "string": {
            "max_length": 250,
            "min_length": 1,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.routing_rule_transformation_field import RoutingRuleTransformationField
        from datadog_api_client.v2.model.routing_rule_prepend_transformation_type import (
            RoutingRulePrependTransformationType,
        )

        return {
            "field": (RoutingRuleTransformationField,),
            "string": (str,),
            "type": (RoutingRulePrependTransformationType,),
        }

    attribute_map = {
        "field": "field",
        "string": "string",
        "type": "type",
    }

    def __init__(
        self_, field: RoutingRuleTransformationField, string: str, type: RoutingRulePrependTransformationType, **kwargs
    ):
        """
        Prepends text to a Page title or description.

        :param field: The Page text field to transform.
        :type field: RoutingRuleTransformationField

        :param string: The non-empty text to prepend, up to 250 characters.
        :type string: str

        :param type: Indicates that the transformation prepends text to a Page field.
        :type type: RoutingRulePrependTransformationType
        """
        super().__init__(kwargs)

        self_.field = field
        self_.string = string
        self_.type = type
