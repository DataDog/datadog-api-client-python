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
    from datadog_api_client.v2.model.campaign_included_score_attributes import CampaignIncludedScoreAttributes
    from datadog_api_client.v2.model.scorecard_score_data_type import ScorecardScoreDataType


class CampaignIncludedScore(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.campaign_included_score_attributes import CampaignIncludedScoreAttributes
        from datadog_api_client.v2.model.scorecard_score_data_type import ScorecardScoreDataType

        return {
            "attributes": (CampaignIncludedScoreAttributes,),
            "id": (str,),
            "type": (ScorecardScoreDataType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        id: str,
        type: ScorecardScoreDataType,
        attributes: Union[CampaignIncludedScoreAttributes, UnsetType] = unset,
        **kwargs,
    ):
        """
        A score of a campaign, returned with ``include=scores``. The campaign score has the ID of the campaign and the aggregation ``campaign``.
        A rule score has the aggregation ``campaign-rule``. Scores can lag a few minutes behind a change to the campaign or its rules.

        :param attributes: Attributes of a campaign score.
        :type attributes: CampaignIncludedScoreAttributes, optional

        :param id: The ID of the score.
        :type id: str

        :param type: The JSON:API resource type.
        :type type: ScorecardScoreDataType
        """
        if attributes is not unset:
            kwargs["attributes"] = attributes
        super().__init__(kwargs)

        self_.id = id
        self_.type = type
