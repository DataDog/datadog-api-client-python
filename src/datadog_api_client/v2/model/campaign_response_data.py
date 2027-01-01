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
    from datadog_api_client.v2.model.campaign_response_attributes import CampaignResponseAttributes
    from datadog_api_client.v2.model.campaign_meta import CampaignMeta
    from datadog_api_client.v2.model.campaign_relationships import CampaignRelationships
    from datadog_api_client.v2.model.campaign_type import CampaignType


class CampaignResponseData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.campaign_response_attributes import CampaignResponseAttributes
        from datadog_api_client.v2.model.campaign_meta import CampaignMeta
        from datadog_api_client.v2.model.campaign_relationships import CampaignRelationships
        from datadog_api_client.v2.model.campaign_type import CampaignType

        return {
            "attributes": (CampaignResponseAttributes,),
            "id": (str,),
            "meta": (CampaignMeta,),
            "relationships": (CampaignRelationships,),
            "type": (CampaignType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "meta": "meta",
        "relationships": "relationships",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: CampaignResponseAttributes,
        id: str,
        type: CampaignType,
        meta: Union[CampaignMeta, UnsetType] = unset,
        relationships: Union[CampaignRelationships, UnsetType] = unset,
        **kwargs,
    ):
        """
        Campaign data.

        :param attributes: Campaign attributes.
        :type attributes: CampaignResponseAttributes

        :param id: The unique ID of the campaign.
        :type id: str

        :param meta: Counts for the campaign, returned with ``include_meta=true``. Counts can lag a few minutes behind a change to the campaign or its rules.
        :type meta: CampaignMeta, optional

        :param relationships: Resources related to a campaign.
        :type relationships: CampaignRelationships, optional

        :param type: The JSON:API type for campaigns.
        :type type: CampaignType
        """
        if meta is not unset:
            kwargs["meta"] = meta
        if relationships is not unset:
            kwargs["relationships"] = relationships
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
