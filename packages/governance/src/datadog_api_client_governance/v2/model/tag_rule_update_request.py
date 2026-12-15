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
    from datadog_api_client_governance.v2.model.tag_rule_update_data import TagRuleUpdateData


class TagRuleUpdateRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_governance.v2.model.tag_rule_update_data import TagRuleUpdateData

        return {
            "data": (TagRuleUpdateData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: TagRuleUpdateData, **kwargs):
        """
        Payload for updating an existing tag rule. Only the supplied fields are modified.

        :param data: Data object for updating a tag rule.
        :type data: TagRuleUpdateData
        """
        super().__init__(kwargs)

        self_.data = data
