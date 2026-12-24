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
    from datadog_api_client.v1_20270101.model.augmented_query_join_condition_augment_attribute_normalization import (
        AugmentedQueryJoinConditionAugmentAttributeNormalization,
    )
    from datadog_api_client.v1_20270101.model.join_type import JoinType


class AugmentedQueryJoinCondition(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.augmented_query_join_condition_augment_attribute_normalization import (
            AugmentedQueryJoinConditionAugmentAttributeNormalization,
        )
        from datadog_api_client.v1_20270101.model.join_type import JoinType

        return {
            "augment_attribute": (str,),
            "augment_attribute_normalization": (AugmentedQueryJoinConditionAugmentAttributeNormalization,),
            "base_attribute": (str,),
            "is_negated": (bool,),
            "join_type": (JoinType,),
        }

    attribute_map = {
        "augment_attribute": "augment_attribute",
        "augment_attribute_normalization": "augment_attribute_normalization",
        "base_attribute": "base_attribute",
        "is_negated": "is_negated",
        "join_type": "join_type",
    }

    def __init__(
        self_,
        augment_attribute: str,
        base_attribute: str,
        join_type: JoinType,
        augment_attribute_normalization: Union[
            AugmentedQueryJoinConditionAugmentAttributeNormalization, UnsetType
        ] = unset,
        is_negated: Union[bool, UnsetType] = unset,
        **kwargs,
    ):
        """
        Join condition for an augmented dataset query.

        :param augment_attribute: Augment attribute.
        :type augment_attribute: str

        :param augment_attribute_normalization: Augmented Query Join Condition Augment Attribute Normalization.
        :type augment_attribute_normalization: AugmentedQueryJoinConditionAugmentAttributeNormalization, optional

        :param base_attribute: Base attribute.
        :type base_attribute: str

        :param is_negated: Is negated.
        :type is_negated: bool, optional

        :param join_type: The join type (in SQL terms) to use. Inner will return a row only if both sides of the join have values, i.e. only when a match is found between base_attribute and augment_attribute. Left will return a row for every row of the base query, even when a corresponding row cannot be found in the augment query (if that happens, the fields from the augment query will all be null).
        :type join_type: JoinType
        """
        if augment_attribute_normalization is not unset:
            kwargs["augment_attribute_normalization"] = augment_attribute_normalization
        if is_negated is not unset:
            kwargs["is_negated"] = is_negated
        super().__init__(kwargs)

        self_.augment_attribute = augment_attribute
        self_.base_attribute = base_attribute
        self_.join_type = join_type
