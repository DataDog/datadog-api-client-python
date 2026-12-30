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
    from datadog_api_client.v2.model.rule_included_scorecard_attributes import RuleIncludedScorecardAttributes
    from datadog_api_client.v2.model.scorecard_type import ScorecardType


class RuleIncludedScorecard(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.rule_included_scorecard_attributes import RuleIncludedScorecardAttributes
        from datadog_api_client.v2.model.scorecard_type import ScorecardType

        return {
            "attributes": (RuleIncludedScorecardAttributes,),
            "id": (str,),
            "type": (ScorecardType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        id: str,
        type: ScorecardType,
        attributes: Union[RuleIncludedScorecardAttributes, UnsetType] = unset,
        **kwargs,
    ):
        """
        The scorecard a rule belongs to, returned with ``include=scorecard``.

        :param attributes: Attributes of a scorecard.
        :type attributes: RuleIncludedScorecardAttributes, optional

        :param id: The unique ID of the scorecard.
        :type id: str

        :param type: The JSON:API type for scorecard.
        :type type: ScorecardType
        """
        if attributes is not unset:
            kwargs["attributes"] = attributes
        super().__init__(kwargs)

        self_.id = id
        self_.type = type
