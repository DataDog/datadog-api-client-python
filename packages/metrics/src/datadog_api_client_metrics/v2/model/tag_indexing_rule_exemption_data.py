# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_metrics.v2.model.tag_indexing_rule_exemption_attributes import (
        TagIndexingRuleExemptionAttributes,
    )
    from datadog_api_client_metrics.v2.model.tag_indexing_rule_exemption_type import TagIndexingRuleExemptionType


class TagIndexingRuleExemptionData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_metrics.v2.model.tag_indexing_rule_exemption_attributes import (
            TagIndexingRuleExemptionAttributes,
        )
        from datadog_api_client_metrics.v2.model.tag_indexing_rule_exemption_type import TagIndexingRuleExemptionType

        return {
            "attributes": (TagIndexingRuleExemptionAttributes,),
            "id": (str,),
            "type": (TagIndexingRuleExemptionType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: Union[TagIndexingRuleExemptionAttributes, UnsetType] = unset,
        id: Union[str, UnsetType] = unset,
        type: Union[TagIndexingRuleExemptionType, UnsetType] = unset,
        **kwargs,
    ):
        """
        A tag indexing rule exemption resource object.

        :param attributes: Attributes of a tag indexing rule exemption.
        :type attributes: TagIndexingRuleExemptionAttributes, optional

        :param id: The metric name, used as the resource ID.
        :type id: str, optional

        :param type: The tag indexing rule exemption resource type.
        :type type: TagIndexingRuleExemptionType, optional
        """
        if attributes is not unset:
            kwargs["attributes"] = attributes
        if id is not unset:
            kwargs["id"] = id
        if type is not unset:
            kwargs["type"] = type
        super().__init__(kwargs)
