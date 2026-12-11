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
    from datadog_api_client_code_security.v2.model.custom_rule_revision_attributes import CustomRuleRevisionAttributes
    from datadog_api_client_code_security.v2.model.custom_rule_revision_data_type import CustomRuleRevisionDataType


class CustomRuleRevision(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_code_security.v2.model.custom_rule_revision_attributes import (
            CustomRuleRevisionAttributes,
        )
        from datadog_api_client_code_security.v2.model.custom_rule_revision_data_type import CustomRuleRevisionDataType

        return {
            "attributes": (CustomRuleRevisionAttributes,),
            "id": (str,),
            "type": (CustomRuleRevisionDataType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(self_, attributes: CustomRuleRevisionAttributes, id: str, type: CustomRuleRevisionDataType, **kwargs):
        """
        A specific revision of a custom static analysis rule.

        :param attributes: Attributes of a custom rule revision, including code, metadata, and test cases.
        :type attributes: CustomRuleRevisionAttributes

        :param id: Revision identifier
        :type id: str

        :param type: Resource type
        :type type: CustomRuleRevisionDataType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
