# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class RoutingRuleTransformationField(ModelSimple):
    """
    The Page text field to transform.

    :param value: Must be one of ["title", "description"].
    :type value: str
    """

    allowed_values = {
        "title",
        "description",
    }
    TITLE: ClassVar["RoutingRuleTransformationField"]
    DESCRIPTION: ClassVar["RoutingRuleTransformationField"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


RoutingRuleTransformationField.TITLE = RoutingRuleTransformationField("title")
RoutingRuleTransformationField.DESCRIPTION = RoutingRuleTransformationField("description")
