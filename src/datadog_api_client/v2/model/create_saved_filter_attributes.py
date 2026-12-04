# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Any, List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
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
    from datadog_api_client.v2.model.create_saved_filter_creation_type import CreateSavedFilterCreationType
    from datadog_api_client.v2.model.saved_filter_targeting_rule_request import SavedFilterTargetingRuleRequest


class CreateSavedFilterAttributes(ModelNormal):
    validations = {
        "name": {
            "min_length": 1,
        },
        "targeting_rules": {
            "min_items": 1,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.create_saved_filter_creation_type import CreateSavedFilterCreationType
        from datadog_api_client.v2.model.saved_filter_targeting_rule_request import SavedFilterTargetingRuleRequest

        return {
            "creation_type": (CreateSavedFilterCreationType,),
            "description": (str, none_type),
            "migration_metadata": (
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
        creation_type: Union[CreateSavedFilterCreationType, str, str, UnsetType] = unset,
        description: Union[str, none_type, UnsetType] = unset,
        migration_metadata: Union[Any, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes for creating a saved filter.

        :param creation_type: How the saved filter was authored. RULES indicates rule-based authoring and LIST indicates list import. Omitted, null, and empty values default to RULES. Both types use targeting rules and conditions.
        :type creation_type: CreateSavedFilterCreationType, optional

        :param description: A description to store with the saved filter. Omit or send null to leave the description unset. An empty string is stored as an empty description.
        :type description: str, none_type, optional

        :param migration_metadata: Optional JSON metadata for client-side migration tracking. The decoded JSON representation must not exceed 4096 bytes. This metadata does not make create requests idempotent.
        :type migration_metadata: bool, date, datetime, dict, float, int, list, str, UUID, none_type, optional

        :param name: The name of the saved filter. Must be nonempty and unique among non-deleted saved filters in the organization. Archived saved filters still reserve their names.
        :type name: str

        :param targeting_rules: Targeting rules combined with OR. Conditions within each rule are combined with AND. Both LIST and RULES use this structure. Saved filters cannot reference other saved filters.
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
