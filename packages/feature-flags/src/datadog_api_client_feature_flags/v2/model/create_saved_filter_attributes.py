# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Any, Dict, List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    date,
    datetime,
    none_type,
    unset,
    UnsetType,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client_feature_flags.v2.model.saved_filter_creation_type import SavedFilterCreationType
    from datadog_api_client_feature_flags.v2.model.saved_filter_targeting_rule_request import (
        SavedFilterTargetingRuleRequest,
    )


class CreateSavedFilterAttributes(ModelNormal):
    validations = {
        "description": {
            "max_length": 4096,
        },
        "name": {
            "max_length": 255,
            "min_length": 1,
        },
        "targeting_rules": {
            "min_items": 1,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client_feature_flags.v2.model.saved_filter_creation_type import SavedFilterCreationType
        from datadog_api_client_feature_flags.v2.model.saved_filter_targeting_rule_request import (
            SavedFilterTargetingRuleRequest,
        )

        return {
            "creation_type": (SavedFilterCreationType,),
            "description": (str,),
            "migration_metadata": (
                {
                    str: (
                        bool,
                        date,
                        datetime,
                        dict,
                        float,
                        int,
                        list,
                        str,
                        UUID,
                        none_type,
                    )
                },
            ),
            "name": (str,),
            "targeting_rules": ([SavedFilterTargetingRuleRequest],),
        }

    attribute_map = {
        "creation_type": "creation_type",
        "description": "description",
        "migration_metadata": "migration_metadata",
        "name": "name",
        "targeting_rules": "targeting_rules",
    }

    def __init__(
        self_,
        name: str,
        targeting_rules: List[SavedFilterTargetingRuleRequest],
        creation_type: Union[SavedFilterCreationType, UnsetType] = unset,
        description: Union[str, UnsetType] = unset,
        migration_metadata: Union[Dict[str, Any], UnsetType] = unset,
        **kwargs,
    ):
        """
        The fields of the saved filter to create.

        :param creation_type: How the saved filter was authored. RULES indicates rule-based authoring and LIST indicates list import. Both types return targeting rules and conditions.
        :type creation_type: SavedFilterCreationType, optional

        :param description: An optional description of the saved filter.
        :type description: str, optional

        :param migration_metadata: Optional JSON metadata recording where a saved filter came from. Returned by both the create and list operations, which lets a migration tool match stored filters against its source system and skip the ones it has already imported. The serialized value must not exceed 4096 bytes.
        :type migration_metadata: {str: (bool, date, datetime, dict, float, int, list, str, UUID, none_type,)}, optional

        :param name: The name of the saved filter. Must be unique within the organization. A name that is already in use returns a 409 response.
        :type name: str

        :param targeting_rules: Targeting rules combined with OR. Conditions within each rule are combined with AND. Must contain at least one rule. Saved filters cannot reference other saved filters, so a condition that carries a saved filter reference returns a 400 response. Feature flag allocations and experiment protocol targeting rules can both reference a saved filter.
        :type targeting_rules: [SavedFilterTargetingRuleRequest]
        """
        if creation_type is not unset:
            kwargs["creation_type"] = creation_type
        if description is not unset:
            kwargs["description"] = description
        if migration_metadata is not unset:
            kwargs["migration_metadata"] = migration_metadata
        super().__init__(kwargs)

        self_.name = name
        self_.targeting_rules = targeting_rules
