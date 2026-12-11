# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    none_type,
    unset,
    UnsetType,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client_feature_flags.v2.model.feature_flag_bucketing_mode import FeatureFlagBucketingMode
    from datadog_api_client_feature_flags.v2.model.feature_flag_environment_list_item import (
        FeatureFlagEnvironmentListItem,
    )
    from datadog_api_client_feature_flags.v2.model.feature_flag_staleness_details import FeatureFlagStalenessDetails
    from datadog_api_client_feature_flags.v2.model.feature_flag_staleness_status_override import (
        FeatureFlagStalenessStatusOverride,
    )
    from datadog_api_client_feature_flags.v2.model.value_type import ValueType
    from datadog_api_client_feature_flags.v2.model.variant import Variant


class FeatureFlagListItemAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_feature_flags.v2.model.feature_flag_bucketing_mode import FeatureFlagBucketingMode
        from datadog_api_client_feature_flags.v2.model.feature_flag_environment_list_item import (
            FeatureFlagEnvironmentListItem,
        )
        from datadog_api_client_feature_flags.v2.model.feature_flag_staleness_details import FeatureFlagStalenessDetails
        from datadog_api_client_feature_flags.v2.model.feature_flag_staleness_status_override import (
            FeatureFlagStalenessStatusOverride,
        )
        from datadog_api_client_feature_flags.v2.model.value_type import ValueType
        from datadog_api_client_feature_flags.v2.model.variant import Variant

        return {
            "archived_at": (datetime, none_type),
            "bucketing_mode": (FeatureFlagBucketingMode,),
            "created_at": (datetime,),
            "created_by": (UUID,),
            "description": (str,),
            "distribution_channel": (str,),
            "feature_flag_environments": ([FeatureFlagEnvironmentListItem],),
            "is_favorite": (bool,),
            "json_schema": (str, none_type),
            "key": (str,),
            "last_updated_by": (UUID,),
            "name": (str,),
            "require_approval": (bool,),
            "staleness_details": (FeatureFlagStalenessDetails,),
            "staleness_status": (str,),
            "staleness_status_override": (FeatureFlagStalenessStatusOverride,),
            "tags": ([str],),
            "terraform_managed": (bool,),
            "updated_at": (datetime,),
            "value_type": (ValueType,),
            "variants": ([Variant],),
        }

    attribute_map = {
        "archived_at": "archived_at",
        "bucketing_mode": "bucketing_mode",
        "created_at": "created_at",
        "created_by": "created_by",
        "description": "description",
        "distribution_channel": "distribution_channel",
        "feature_flag_environments": "feature_flag_environments",
        "is_favorite": "is_favorite",
        "json_schema": "json_schema",
        "key": "key",
        "last_updated_by": "last_updated_by",
        "name": "name",
        "require_approval": "require_approval",
        "staleness_details": "staleness_details",
        "staleness_status": "staleness_status",
        "staleness_status_override": "staleness_status_override",
        "tags": "tags",
        "terraform_managed": "terraform_managed",
        "updated_at": "updated_at",
        "value_type": "value_type",
        "variants": "variants",
    }
    read_only_vars = {
        "terraform_managed",
    }

    def __init__(
        self_,
        description: str,
        key: str,
        name: str,
        value_type: ValueType,
        variants: List[Variant],
        archived_at: Union[datetime, none_type, UnsetType] = unset,
        bucketing_mode: Union[FeatureFlagBucketingMode, UnsetType] = unset,
        created_at: Union[datetime, UnsetType] = unset,
        created_by: Union[UUID, UnsetType] = unset,
        distribution_channel: Union[str, UnsetType] = unset,
        feature_flag_environments: Union[List[FeatureFlagEnvironmentListItem], UnsetType] = unset,
        is_favorite: Union[bool, UnsetType] = unset,
        json_schema: Union[str, none_type, UnsetType] = unset,
        last_updated_by: Union[UUID, UnsetType] = unset,
        require_approval: Union[bool, UnsetType] = unset,
        staleness_details: Union[FeatureFlagStalenessDetails, UnsetType] = unset,
        staleness_status: Union[str, UnsetType] = unset,
        staleness_status_override: Union[FeatureFlagStalenessStatusOverride, UnsetType] = unset,
        tags: Union[List[str], UnsetType] = unset,
        terraform_managed: Union[bool, UnsetType] = unset,
        updated_at: Union[datetime, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes of a feature flag in list responses.

        :param archived_at: The timestamp when the feature flag was archived.
        :type archived_at: datetime, none_type, optional

        :param bucketing_mode: How subjects are assigned to variants. ``DATADOG`` is the native scheme. ``EPPO`` reproduces the assignments that Eppo made for a flag migrated from Eppo, so its subjects keep their variants. Set when the flag is created and never changed.
        :type bucketing_mode: FeatureFlagBucketingMode, optional

        :param created_at: The timestamp when the feature flag was created.
        :type created_at: datetime, optional

        :param created_by: The ID of the user who created the feature flag.
        :type created_by: UUID, optional

        :param description: The description of the feature flag.
        :type description: str

        :param distribution_channel: Distribution channel for the feature flag.
        :type distribution_channel: str, optional

        :param feature_flag_environments: Environment-specific settings for the feature flag.
        :type feature_flag_environments: [FeatureFlagEnvironmentListItem], optional

        :param is_favorite: Indicates whether the current user has marked the feature flag as a favorite.
        :type is_favorite: bool, optional

        :param json_schema: JSON schema for validation when value_type is JSON.
        :type json_schema: str, none_type, optional

        :param key: The unique key of the feature flag.
        :type key: str

        :param last_updated_by: The ID of the user who last updated the feature flag.
        :type last_updated_by: UUID, optional

        :param name: The name of the feature flag.
        :type name: str

        :param require_approval: Indicates whether this feature flag requires approval for changes.
        :type require_approval: bool, optional

        :param staleness_details: The feature flag's current staleness state and suggested actions.
        :type staleness_details: FeatureFlagStalenessDetails, optional

        :param staleness_status: Legacy status retained for compatibility. This field is always ``ACTIVE`` ; use
            ``staleness_details.staleness_status`` for the computed status. Do not copy it into an update
            request: sending ``ACTIVE`` makes a ``PERMANENT`` flag temporary and clears any snooze. **Deprecated**.
        :type staleness_status: str, optional

        :param staleness_status_override: An explicit staleness status override. Omitted when no override is set.
        :type staleness_status_override: FeatureFlagStalenessStatusOverride, optional

        :param tags: Tags associated with the feature flag.
        :type tags: [str], optional

        :param terraform_managed: Whether the flag is marked as managed by Terraform. The marker does not change permissions or approval requirements.
        :type terraform_managed: bool, optional

        :param updated_at: The timestamp when the feature flag was last updated.
        :type updated_at: datetime, optional

        :param value_type: The type of values for the feature flag variants.
        :type value_type: ValueType

        :param variants: The variants of the feature flag.
        :type variants: [Variant]
        """
        if archived_at is not unset:
            kwargs["archived_at"] = archived_at
        if bucketing_mode is not unset:
            kwargs["bucketing_mode"] = bucketing_mode
        if created_at is not unset:
            kwargs["created_at"] = created_at
        if created_by is not unset:
            kwargs["created_by"] = created_by
        if distribution_channel is not unset:
            kwargs["distribution_channel"] = distribution_channel
        if feature_flag_environments is not unset:
            kwargs["feature_flag_environments"] = feature_flag_environments
        if is_favorite is not unset:
            kwargs["is_favorite"] = is_favorite
        if json_schema is not unset:
            kwargs["json_schema"] = json_schema
        if last_updated_by is not unset:
            kwargs["last_updated_by"] = last_updated_by
        if require_approval is not unset:
            kwargs["require_approval"] = require_approval
        if staleness_details is not unset:
            kwargs["staleness_details"] = staleness_details
        if staleness_status is not unset:
            kwargs["staleness_status"] = staleness_status
        if staleness_status_override is not unset:
            kwargs["staleness_status_override"] = staleness_status_override
        if tags is not unset:
            kwargs["tags"] = tags
        if terraform_managed is not unset:
            kwargs["terraform_managed"] = terraform_managed
        if updated_at is not unset:
            kwargs["updated_at"] = updated_at
        super().__init__(kwargs)

        self_.description = description
        self_.key = key
        self_.name = name
        self_.value_type = value_type
        self_.variants = variants
