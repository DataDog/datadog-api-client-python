# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


class CampaignMeta(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "entity_count": (int,),
            "rule_count": (int,),
        }

    attribute_map = {
        "entity_count": "entity_count",
        "rule_count": "rule_count",
    }

    def __init__(
        self_, entity_count: Union[int, UnsetType] = unset, rule_count: Union[int, UnsetType] = unset, **kwargs
    ):
        """
        Counts for the campaign, returned with ``include_meta=true``. Counts can lag a few minutes behind a change to the campaign or its rules.

        :param entity_count: The number of entities in the campaign.
        :type entity_count: int, optional

        :param rule_count: The number of rules in the campaign.
        :type rule_count: int, optional
        """
        if entity_count is not unset:
            kwargs["entity_count"] = entity_count
        if rule_count is not unset:
            kwargs["rule_count"] = rule_count
        super().__init__(kwargs)
