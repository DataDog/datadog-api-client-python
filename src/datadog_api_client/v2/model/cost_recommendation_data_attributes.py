# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.cost_recommendation_custom import CostRecommendationCustom
    from datadog_api_client.v2.model.cost_recommendation_data_attributes_daily_cost import (
        CostRecommendationDataAttributesDailyCost,
    )
    from datadog_api_client.v2.model.cost_recommendation_extra_field import CostRecommendationExtraField
    from datadog_api_client.v2.model.cost_recommendation_data_attributes_potential_daily_savings import (
        CostRecommendationDataAttributesPotentialDailySavings,
    )
    from datadog_api_client.v2.model.cost_recommendation_tag import CostRecommendationTag
    from datadog_api_client.v2.model.cost_recommendation_work_item import CostRecommendationWorkItem


class CostRecommendationDataAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.cost_recommendation_custom import CostRecommendationCustom
        from datadog_api_client.v2.model.cost_recommendation_data_attributes_daily_cost import (
            CostRecommendationDataAttributesDailyCost,
        )
        from datadog_api_client.v2.model.cost_recommendation_extra_field import CostRecommendationExtraField
        from datadog_api_client.v2.model.cost_recommendation_data_attributes_potential_daily_savings import (
            CostRecommendationDataAttributesPotentialDailySavings,
        )
        from datadog_api_client.v2.model.cost_recommendation_tag import CostRecommendationTag
        from datadog_api_client.v2.model.cost_recommendation_work_item import CostRecommendationWorkItem

        return {
            "cloud_provider": (str,),
            "custom": (CostRecommendationCustom,),
            "daily_cost": (CostRecommendationDataAttributesDailyCost,),
            "dd_resource_key": (str,),
            "effort": (str,),
            "extra_fields": ([CostRecommendationExtraField],),
            "potential_daily_savings": (CostRecommendationDataAttributesPotentialDailySavings,),
            "recommendation_type": (str,),
            "recommender_id": (str,),
            "resource_id": (str,),
            "resource_type": (str,),
            "risk": (str,),
            "status": (str,),
            "tag": (CostRecommendationTag,),
            "tags": ([str],),
            "timestamp": (datetime,),
            "work_item": (CostRecommendationWorkItem,),
        }

    attribute_map = {
        "cloud_provider": "cloud_provider",
        "custom": "custom",
        "daily_cost": "daily_cost",
        "dd_resource_key": "dd_resource_key",
        "effort": "effort",
        "extra_fields": "extra_fields",
        "potential_daily_savings": "potential_daily_savings",
        "recommendation_type": "recommendation_type",
        "recommender_id": "recommender_id",
        "resource_id": "resource_id",
        "resource_type": "resource_type",
        "risk": "risk",
        "status": "status",
        "tag": "tag",
        "tags": "tags",
        "timestamp": "timestamp",
        "work_item": "work_item",
    }

    def __init__(
        self_,
        cloud_provider: Union[str, UnsetType] = unset,
        custom: Union[CostRecommendationCustom, UnsetType] = unset,
        daily_cost: Union[CostRecommendationDataAttributesDailyCost, UnsetType] = unset,
        dd_resource_key: Union[str, UnsetType] = unset,
        effort: Union[str, UnsetType] = unset,
        extra_fields: Union[List[CostRecommendationExtraField], UnsetType] = unset,
        potential_daily_savings: Union[CostRecommendationDataAttributesPotentialDailySavings, UnsetType] = unset,
        recommendation_type: Union[str, UnsetType] = unset,
        recommender_id: Union[str, UnsetType] = unset,
        resource_id: Union[str, UnsetType] = unset,
        resource_type: Union[str, UnsetType] = unset,
        risk: Union[str, UnsetType] = unset,
        status: Union[str, UnsetType] = unset,
        tag: Union[CostRecommendationTag, UnsetType] = unset,
        tags: Union[List[str], UnsetType] = unset,
        timestamp: Union[datetime, UnsetType] = unset,
        work_item: Union[CostRecommendationWorkItem, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes describing a single cost recommendation.

        :param cloud_provider: Cloud provider of the resource, the same value as the ``@cloud_provider`` attribute.
        :type cloud_provider: str, optional

        :param custom: The parts of the recommendation's attributes selected by the request's ``@`` ``projection`` paths,
            with the event's structure and JSON types: ``custom.a.b`` holds the attribute ``@a.b``. Present only
            when the request has ``projection`` and a path matched.
        :type custom: CostRecommendationCustom, optional

        :param daily_cost: Current daily cost of the resource, the same amount as the ``@daily_cost`` attribute. Multiply by 30
            for a monthly amount or by 365 for a yearly amount.
        :type daily_cost: CostRecommendationDataAttributesDailyCost, optional

        :param dd_resource_key: Datadog resource key identifying the recommended resource.
        :type dd_resource_key: str, optional

        :param effort: Effort to apply the recommendation ( ``low`` , ``medium`` , or ``high`` ), the same value as the ``@effort``
            attribute. Sort by ``@effort_ordinal`` to order by effort.
        :type effort: str, optional

        :param extra_fields: Selected recommendation fields. Omitted when no requested fields match.
            Deprecated: use ``projection`` and the ``custom`` attribute instead. **Deprecated**.
        :type extra_fields: [CostRecommendationExtraField], optional

        :param potential_daily_savings: Estimated daily savings if the recommendation is applied, the same amount as the
            ``@potential_daily_savings`` attribute. Multiply by 30 for a monthly amount or by 365 for a yearly
            amount. For the amount in the currency of the cloud bill, add
            ``@potential_daily_savings_details.bill.*`` to the search ``projection``.
        :type potential_daily_savings: CostRecommendationDataAttributesPotentialDailySavings, optional

        :param recommendation_type: The kind of recommendation (for example, ``terminate`` or ``rightsize`` ).
        :type recommendation_type: str, optional

        :param recommender_id: ID of the recommender that produced the recommendation (for example,
            ``aws_ec2_instance_downsize`` ).
        :type recommender_id: str, optional

        :param resource_id: Cloud provider identifier of the resource.
        :type resource_id: str, optional

        :param resource_type: Resource type (for example, ``aws_ec2_instance`` ).
        :type resource_type: str, optional

        :param risk: Risk of applying the recommendation ( ``low`` , ``medium`` , or ``high`` ), the same value as the ``@risk``
            attribute. Sort by ``@risk_ordinal`` to order by risk.
        :type risk: str, optional

        :param status: Status of the recommendation (for example, ``Open`` , ``In Progress`` , ``Completed`` , or ``Dismissed`` ).
            When the time range holds only the latest generation, this is the live status, including
            dismissals and work item changes made in the last few minutes; the ``@status`` attribute can lag
            behind it by up to about 3 minutes. Otherwise, for any range that includes an older generation
            (even one alone), it is the status stored with the row, the same value as ``@status``.
        :type status: str, optional

        :param tag: The tags selected by the request's bare ``projection`` paths, by tag key: ``tag.env`` holds the values
            of the tag ``env``. Present only when the request has ``projection`` and a tag matched.
        :type tag: CostRecommendationTag, optional

        :param tags: Tags attached to the recommended resource.
        :type tags: [str], optional

        :param timestamp: Time of the generation this row comes from. Recommendations are generated once a day, so a
            request over several days returns one row per recommendation per generation.
        :type timestamp: datetime, optional

        :param work_item: The Cloud Cost Management work item tracking the recommendation. Omitted when the recommendation
            has no work item. Use its ``key`` with the Case Management API to read or update the work item.
        :type work_item: CostRecommendationWorkItem, optional
        """
        if cloud_provider is not unset:
            kwargs["cloud_provider"] = cloud_provider
        if custom is not unset:
            kwargs["custom"] = custom
        if daily_cost is not unset:
            kwargs["daily_cost"] = daily_cost
        if dd_resource_key is not unset:
            kwargs["dd_resource_key"] = dd_resource_key
        if effort is not unset:
            kwargs["effort"] = effort
        if extra_fields is not unset:
            kwargs["extra_fields"] = extra_fields
        if potential_daily_savings is not unset:
            kwargs["potential_daily_savings"] = potential_daily_savings
        if recommendation_type is not unset:
            kwargs["recommendation_type"] = recommendation_type
        if recommender_id is not unset:
            kwargs["recommender_id"] = recommender_id
        if resource_id is not unset:
            kwargs["resource_id"] = resource_id
        if resource_type is not unset:
            kwargs["resource_type"] = resource_type
        if risk is not unset:
            kwargs["risk"] = risk
        if status is not unset:
            kwargs["status"] = status
        if tag is not unset:
            kwargs["tag"] = tag
        if tags is not unset:
            kwargs["tags"] = tags
        if timestamp is not unset:
            kwargs["timestamp"] = timestamp
        if work_item is not unset:
            kwargs["work_item"] = work_item
        super().__init__(kwargs)
