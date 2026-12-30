# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.campaign_response_data import CampaignResponseData
    from datadog_api_client.v2.model.campaign_response_included_item import CampaignResponseIncludedItem
    from datadog_api_client.v2.model.paginated_response_meta import PaginatedResponseMeta
    from datadog_api_client.v2.model.scorecard_included_policy_scope import ScorecardIncludedPolicyScope
    from datadog_api_client.v2.model.campaign_included_score import CampaignIncludedScore


class ListCampaignsResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.campaign_response_data import CampaignResponseData
        from datadog_api_client.v2.model.campaign_response_included_item import CampaignResponseIncludedItem
        from datadog_api_client.v2.model.paginated_response_meta import PaginatedResponseMeta

        return {
            "data": ([CampaignResponseData],),
            "included": ([CampaignResponseIncludedItem],),
            "meta": (PaginatedResponseMeta,),
        }

    attribute_map = {
        "data": "data",
        "included": "included",
        "meta": "meta",
    }

    def __init__(
        self_,
        data: List[CampaignResponseData],
        meta: PaginatedResponseMeta,
        included: Union[
            List[Union[CampaignResponseIncludedItem, ScorecardIncludedPolicyScope, CampaignIncludedScore]], UnsetType
        ] = unset,
        **kwargs,
    ):
        """
        Response containing a list of campaigns.

        :param data: Array of campaigns.
        :type data: [CampaignResponseData]

        :param included: Resources related to the returned campaigns. Holds the policy scope of each campaign that has one, and the scores returned with ``include=scores``.
        :type included: [CampaignResponseIncludedItem], optional

        :param meta: Metadata for scores response.
        :type meta: PaginatedResponseMeta
        """
        if included is not unset:
            kwargs["included"] = included
        super().__init__(kwargs)

        self_.data = data
        self_.meta = meta
