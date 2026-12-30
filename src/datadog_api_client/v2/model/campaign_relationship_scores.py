# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.campaign_relationship_score_data import CampaignRelationshipScoreData


class CampaignRelationshipScores(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.campaign_relationship_score_data import CampaignRelationshipScoreData

        return {
            "data": ([CampaignRelationshipScoreData],),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: List[CampaignRelationshipScoreData], **kwargs):
        """
        The score of each rule of the campaign that has one, returned with ``include=scores``. The resources are in ``included``.

        :param data: One item per rule score.
        :type data: [CampaignRelationshipScoreData]
        """
        super().__init__(kwargs)

        self_.data = data
