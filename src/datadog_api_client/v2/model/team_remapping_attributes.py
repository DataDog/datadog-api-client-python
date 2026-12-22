# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    unset,
    UnsetType,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.team_remapping_status import TeamRemappingStatus


class TeamRemappingAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.team_remapping_status import TeamRemappingStatus

        return {
            "activated_at": (datetime,),
            "created_at": (datetime,),
            "created_by_id": (UUID,),
            "created_via": (str,),
            "dest_handle_at_creation": (str,),
            "dest_team_handle": (str,),
            "dest_team_id": (UUID,),
            "ended_at": (datetime,),
            "ended_by_id": (UUID,),
            "ended_via": (str,),
            "expires_at": (datetime,),
            "source_team_handle": (str,),
            "source_team_id": (UUID,),
            "status": (TeamRemappingStatus,),
        }

    attribute_map = {
        "activated_at": "activated_at",
        "created_at": "created_at",
        "created_by_id": "created_by_id",
        "created_via": "created_via",
        "dest_handle_at_creation": "dest_handle_at_creation",
        "dest_team_handle": "dest_team_handle",
        "dest_team_id": "dest_team_id",
        "ended_at": "ended_at",
        "ended_by_id": "ended_by_id",
        "ended_via": "ended_via",
        "expires_at": "expires_at",
        "source_team_handle": "source_team_handle",
        "source_team_id": "source_team_id",
        "status": "status",
    }

    def __init__(
        self_,
        created_at: datetime,
        created_via: str,
        dest_handle_at_creation: str,
        dest_team_handle: str,
        dest_team_id: UUID,
        source_team_handle: str,
        status: TeamRemappingStatus,
        activated_at: Union[datetime, UnsetType] = unset,
        created_by_id: Union[UUID, UnsetType] = unset,
        ended_at: Union[datetime, UnsetType] = unset,
        ended_by_id: Union[UUID, UnsetType] = unset,
        ended_via: Union[str, UnsetType] = unset,
        expires_at: Union[datetime, UnsetType] = unset,
        source_team_id: Union[UUID, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes of a team handle remapping.

        :param activated_at: Timestamp when the remapping became active. Omitted when unset.
        :type activated_at: datetime, optional

        :param created_at: Timestamp when the remapping was created.
        :type created_at: datetime

        :param created_by_id: UUID of the user who created the remapping, if applicable. Omitted when unset.
        :type created_by_id: UUID, optional

        :param created_via: Mechanism that created the remapping. Known values include ``handle_change`` (created automatically when a team handle changed) and ``api`` (created via API). New values may be added in the future; clients must accept unknown ``created_via`` values.
        :type created_via: str

        :param dest_handle_at_creation: Handle of the destination team at the time the remapping was created.
        :type dest_handle_at_creation: str

        :param dest_team_handle: Current handle of the destination team.
        :type dest_team_handle: str

        :param dest_team_id: UUID of the destination team that receives traffic for the source handle.
        :type dest_team_id: UUID

        :param ended_at: Timestamp when the remapping ended. Omitted for active remappings or when unset.
        :type ended_at: datetime, optional

        :param ended_by_id: UUID of the user who ended the remapping, if applicable. Omitted when unset.
        :type ended_by_id: UUID, optional

        :param ended_via: Reason the remapping ended. Omitted while the remapping is active. Known values include ``expired`` (ended automatically when ``expires_at`` was reached), ``reverted`` (the destination team changed its handle back to ``source_team_handle`` ), ``dest_deleted`` (the destination team was deleted), and ``manual`` (ended early via the end endpoint). New values may be added in the future; clients must accept unknown ``ended_via`` values.
        :type ended_via: str, optional

        :param expires_at: Timestamp when the remapping is scheduled to expire automatically. Omitted when unset.
        :type expires_at: datetime, optional

        :param source_team_handle: Historical team handle being remapped to the destination team.
        :type source_team_handle: str

        :param source_team_id: UUID of the source team, if applicable. Omitted when unset.
        :type source_team_id: UUID, optional

        :param status: Current lifecycle status of a team remapping. Internal pending remappings are never exposed.
        :type status: TeamRemappingStatus
        """
        if activated_at is not unset:
            kwargs["activated_at"] = activated_at
        if created_by_id is not unset:
            kwargs["created_by_id"] = created_by_id
        if ended_at is not unset:
            kwargs["ended_at"] = ended_at
        if ended_by_id is not unset:
            kwargs["ended_by_id"] = ended_by_id
        if ended_via is not unset:
            kwargs["ended_via"] = ended_via
        if expires_at is not unset:
            kwargs["expires_at"] = expires_at
        if source_team_id is not unset:
            kwargs["source_team_id"] = source_team_id
        super().__init__(kwargs)

        self_.created_at = created_at
        self_.created_via = created_via
        self_.dest_handle_at_creation = dest_handle_at_creation
        self_.dest_team_handle = dest_team_handle
        self_.dest_team_id = dest_team_id
        self_.source_team_handle = source_team_handle
        self_.status = status
