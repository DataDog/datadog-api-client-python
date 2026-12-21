# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    none_type,
    unset,
    UnsetType,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.rum_operation_user import RUMOperationUser
    from datadog_api_client.v2.model.rum_operation_journey_rum import RUMOperationJourneyRUM


class RUMOperationResponseAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.rum_operation_user import RUMOperationUser
        from datadog_api_client.v2.model.rum_operation_journey_rum import RUMOperationJourneyRUM

        return {
            "application_id": (UUID,),
            "category": (str, none_type),
            "created_at": (datetime,),
            "created_by": (RUMOperationUser,),
            "description": (str, none_type),
            "display_name": (str,),
            "feature_ids": ([str], none_type),
            "journey_rum": (RUMOperationJourneyRUM,),
            "name": (str,),
            "org_id": (int,),
            "paused": (bool,),
            "tags": ([str], none_type),
            "updated_at": (datetime, none_type),
            "updated_by": (RUMOperationUser,),
        }

    attribute_map = {
        "application_id": "application_id",
        "category": "category",
        "created_at": "created_at",
        "created_by": "created_by",
        "description": "description",
        "display_name": "display_name",
        "feature_ids": "feature_ids",
        "journey_rum": "journey_rum",
        "name": "name",
        "org_id": "org_id",
        "paused": "paused",
        "tags": "tags",
        "updated_at": "updated_at",
        "updated_by": "updated_by",
    }
    read_only_vars = {
        "created_at",
        "org_id",
        "updated_at",
    }

    def __init__(
        self_,
        journey_rum: RUMOperationJourneyRUM,
        name: str,
        tags: Union[List[str], none_type],
        application_id: Union[UUID, none_type, UnsetType] = unset,
        category: Union[str, none_type, UnsetType] = unset,
        created_at: Union[datetime, UnsetType] = unset,
        created_by: Union[RUMOperationUser, none_type, UnsetType] = unset,
        description: Union[str, none_type, UnsetType] = unset,
        display_name: Union[str, UnsetType] = unset,
        feature_ids: Union[List[str], none_type, UnsetType] = unset,
        org_id: Union[int, UnsetType] = unset,
        paused: Union[bool, UnsetType] = unset,
        updated_at: Union[datetime, none_type, UnsetType] = unset,
        updated_by: Union[RUMOperationUser, none_type, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes of a RUM operation response.

        :param application_id: RUM application ID.
        :type application_id: UUID, none_type, optional

        :param category: The category of the RUM operation.
        :type category: str, none_type, optional

        :param created_at: The timestamp when the RUM operation was created.
        :type created_at: datetime, optional

        :param created_by: A Datadog user referenced by a RUM operation. ``null`` when the user could not be resolved.
        :type created_by: RUMOperationUser, none_type, optional

        :param description: A description of the RUM operation.
        :type description: str, none_type, optional

        :param display_name: A human-readable display name for the RUM operation.
        :type display_name: str, optional

        :param feature_ids: The list of journey IDs associated with the RUM operation.
        :type feature_ids: [str], none_type, optional

        :param journey_rum: The definition of a RUM operation's journey, used to detect it from RUM events.
        :type journey_rum: RUMOperationJourneyRUM

        :param name: The unique name of the RUM operation. Must not contain spaces.
        :type name: str

        :param org_id: The ID of the organization the RUM operation belongs to.
        :type org_id: int, optional

        :param paused: When true, the operation's configuration is kept but no operation steps are produced.
        :type paused: bool, optional

        :param tags: A list of tags associated with the RUM operation.
        :type tags: [str], none_type

        :param updated_at: The timestamp when the RUM operation was last updated.
        :type updated_at: datetime, none_type, optional

        :param updated_by: A Datadog user referenced by a RUM operation. ``null`` when the user could not be resolved.
        :type updated_by: RUMOperationUser, none_type, optional
        """
        if application_id is not unset:
            kwargs["application_id"] = application_id
        if category is not unset:
            kwargs["category"] = category
        if created_at is not unset:
            kwargs["created_at"] = created_at
        if created_by is not unset:
            kwargs["created_by"] = created_by
        if description is not unset:
            kwargs["description"] = description
        if display_name is not unset:
            kwargs["display_name"] = display_name
        if feature_ids is not unset:
            kwargs["feature_ids"] = feature_ids
        if org_id is not unset:
            kwargs["org_id"] = org_id
        if paused is not unset:
            kwargs["paused"] = paused
        if updated_at is not unset:
            kwargs["updated_at"] = updated_at
        if updated_by is not unset:
            kwargs["updated_by"] = updated_by
        super().__init__(kwargs)

        self_.journey_rum = journey_rum
        self_.name = name
        self_.tags = tags
