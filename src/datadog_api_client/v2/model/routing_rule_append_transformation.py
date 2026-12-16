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
    from datadog_api_client.v2.model.routing_rule_append_transformation_type import RoutingRuleAppendTransformationType


class RoutingRuleAppendTransformation(ModelNormal):
    validations = {
        "string": {
            "max_length": 250,
            "min_length": 1,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.routing_rule_transformation_field import RoutingRuleTransformationField
        from datadog_api_client.v2.model.routing_rule_append_transformation_type import (
            RoutingRuleAppendTransformationType,
        )

        return {
            "field": (RoutingRuleTransformationField,),
            "string": (str,),
            "type": (RoutingRuleAppendTransformationType,),
        }

    attribute_map = {
        "field": "field",
        "string": "string",
        "type": "type",
    }

    def __init__(
        self_, field: RoutingRuleTransformationField, string: str, type: RoutingRuleAppendTransformationType, **kwargs
    ):
        """
        Appends text to a Page title or description.

        :param field: The Page text field to transform.
        :type field: RoutingRuleTransformationField

        :param string: The non-empty text to append, up to 250 characters.
        :type string: str

        :param type: Indicates that the transformation appends text to a Page field.
        :type type: RoutingRuleAppendTransformationType
        """
        super().__init__(kwargs)

        self_.field = field
        self_.string = string
        self_.type = type
