# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.rule_included_template_attributes import RuleIncludedTemplateAttributes
    from datadog_api_client.v2.model.rule_included_template_type import RuleIncludedTemplateType


class RuleIncludedTemplate(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.rule_included_template_attributes import RuleIncludedTemplateAttributes
        from datadog_api_client.v2.model.rule_included_template_type import RuleIncludedTemplateType

        return {
            "attributes": (RuleIncludedTemplateAttributes,),
            "id": (str,),
            "type": (RuleIncludedTemplateType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        id: str,
        type: RuleIncludedTemplateType,
        attributes: Union[RuleIncludedTemplateAttributes, UnsetType] = unset,
        **kwargs,
    ):
        """
        The default policy of a built-in rule, returned with ``include=template``.
        Returned only for built-in rules that have a default DDSQL query. Its ID is the ID of the built-in rule template.

        :param attributes: Attributes of a built-in rule template.
        :type attributes: RuleIncludedTemplateAttributes, optional

        :param id: The ID of the built-in rule template.
        :type id: str

        :param type: The JSON:API type for a built-in rule template.
        :type type: RuleIncludedTemplateType
        """
        if attributes is not unset:
            kwargs["attributes"] = attributes
        super().__init__(kwargs)

        self_.id = id
        self_.type = type
