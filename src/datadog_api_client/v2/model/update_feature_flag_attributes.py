# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    none_type,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.feature_flag_distribution_channel import FeatureFlagDistributionChannel
    from datadog_api_client.v2.model.create_variant import CreateVariant


class UpdateFeatureFlagAttributes(ModelNormal):
    validations = {
        "tags": {
            "max_items": 100,
        },
        "variants": {
            "min_items": 1,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.feature_flag_distribution_channel import FeatureFlagDistributionChannel
        from datadog_api_client.v2.model.create_variant import CreateVariant

        return {
            "description": (str,),
            "distribution_channel": (FeatureFlagDistributionChannel,),
            "json_schema": (str, none_type),
            "name": (str,),
            "require_approval": (bool,),
            "tags": ([str],),
            "variants": ([CreateVariant],),
        }

    attribute_map = {
        "description": "description",
        "distribution_channel": "distribution_channel",
        "json_schema": "json_schema",
        "name": "name",
        "require_approval": "require_approval",
        "tags": "tags",
        "variants": "variants",
    }

    def __init__(
        self_,
        description: Union[str, UnsetType] = unset,
        distribution_channel: Union[FeatureFlagDistributionChannel, UnsetType] = unset,
        json_schema: Union[str, none_type, UnsetType] = unset,
        name: Union[str, UnsetType] = unset,
        require_approval: Union[bool, UnsetType] = unset,
        tags: Union[List[str], UnsetType] = unset,
        variants: Union[List[CreateVariant], UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes for updating a feature flag.

        :param description: The description of the feature flag.
        :type description: str, optional

        :param distribution_channel: The distribution channel for the feature flag.
        :type distribution_channel: FeatureFlagDistributionChannel, optional

        :param json_schema: JSON schema for validation when value_type is JSON.
        :type json_schema: str, none_type, optional

        :param name: The name of the feature flag.
        :type name: str, optional

        :param require_approval: Whether changes to this feature flag require approval. Setting it to ``false`` requires the
            Feature Flag Approvals Override permission.
        :type require_approval: bool, optional

        :param tags: Tags associated with the feature flag. This field replaces the full set of
            existing tags; omit it to leave tags unchanged, or pass an empty array to
            clear all tags. The owning team is set by including a tag of the form
            ``team:<team-handle>`` in this array.
        :type tags: [str], optional

        :param variants: The complete set of variants of the feature flag. Omit it to leave variants unchanged.
            Variants are matched by ``key`` : stored variants missing from the array are deleted, new keys
            are created, and existing variants keep their IDs. Moving a name from one surviving variant
            to another surviving variant in one request (such as swapping or chaining renames) is not
            supported and returns 409; names freed by variants omitted from the array can be reused in
            the same request. Must contain at least one variant.
        :type variants: [CreateVariant], optional
        """
        if description is not unset:
            kwargs["description"] = description
        if distribution_channel is not unset:
            kwargs["distribution_channel"] = distribution_channel
        if json_schema is not unset:
            kwargs["json_schema"] = json_schema
        if name is not unset:
            kwargs["name"] = name
        if require_approval is not unset:
            kwargs["require_approval"] = require_approval
        if tags is not unset:
            kwargs["tags"] = tags
        if variants is not unset:
            kwargs["variants"] = variants
        super().__init__(kwargs)
