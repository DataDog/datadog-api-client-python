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
    from datadog_api_client.v2.model.rule_included_entity_scope_attributes import RuleIncludedEntityScopeAttributes
    from datadog_api_client.v2.model.rule_included_entity_scope_type import RuleIncludedEntityScopeType


class RuleIncludedEntityScope(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.rule_included_entity_scope_attributes import RuleIncludedEntityScopeAttributes
        from datadog_api_client.v2.model.rule_included_entity_scope_type import RuleIncludedEntityScopeType

        return {
            "attributes": (RuleIncludedEntityScopeAttributes,),
            "id": (str,),
            "type": (RuleIncludedEntityScopeType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        id: str,
        type: RuleIncludedEntityScopeType,
        attributes: Union[RuleIncludedEntityScopeAttributes, UnsetType] = unset,
        **kwargs,
    ):
        """
        The legacy scope of a rule, returned with ``include=scope``. Use ``include=policy_scope`` instead.

        :param attributes: Attributes of a legacy rule scope.
        :type attributes: RuleIncludedEntityScopeAttributes, optional

        :param id: The ID of the scope.
        :type id: str

        :param type: The JSON:API type for a legacy rule scope.
        :type type: RuleIncludedEntityScopeType
        """
        if attributes is not unset:
            kwargs["attributes"] = attributes
        super().__init__(kwargs)

        self_.id = id
        self_.type = type
