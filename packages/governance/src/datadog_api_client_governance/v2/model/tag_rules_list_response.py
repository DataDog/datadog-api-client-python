# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_governance.v2.model.tag_rule_data import TagRuleData
    from datadog_api_client_governance.v2.model.tag_rule_score_data import TagRuleScoreData


class TagRulesListResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_governance.v2.model.tag_rule_data import TagRuleData
        from datadog_api_client_governance.v2.model.tag_rule_score_data import TagRuleScoreData

        return {
            "data": ([TagRuleData],),
            "included": ([TagRuleScoreData],),
        }

    attribute_map = {
        "data": "data",
        "included": "included",
    }

    def __init__(self_, data: List[TagRuleData], included: Union[List[TagRuleScoreData], UnsetType] = unset, **kwargs):
        """
        A page of tag rules.

        :param data: An array of tag rule data objects.
        :type data: [TagRuleData]

        :param included: Related resources fetched alongside the primary tag rules. Populated when an ``include`` query parameter is supplied.
        :type included: [TagRuleScoreData], optional
        """
        if included is not unset:
            kwargs["included"] = included
        super().__init__(kwargs)

        self_.data = data
