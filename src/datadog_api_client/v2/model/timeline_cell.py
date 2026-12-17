# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Any, Dict, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    date,
    datetime,
    none_type,
    unset,
    UnsetType,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.timeline_cell_author import TimelineCellAuthor
    from datadog_api_client.v2.model.timeline_cell_content import TimelineCellContent
    from datadog_api_client.v2.model.timeline_cell_type import TimelineCellType
    from datadog_api_client.v2.model.timeline_cell_author_user import TimelineCellAuthorUser
    from datadog_api_client.v2.model.timeline_cell_content_comment import TimelineCellContentComment
    from datadog_api_client.v2.model.timeline_cell_content_case_created import TimelineCellContentCaseCreated
    from datadog_api_client.v2.model.timeline_cell_content_lifecycle import TimelineCellContentLifecycle
    from datadog_api_client.v2.model.timeline_cell_content_attribute_update import TimelineCellContentAttributeUpdate
    from datadog_api_client.v2.model.timeline_cell_content_custom_attribute_update import (
        TimelineCellContentCustomAttributeUpdate,
    )


class TimelineCell(ModelNormal):
    validations = {
        "reply_count": {
            "inclusive_minimum": 0,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.timeline_cell_author import TimelineCellAuthor
        from datadog_api_client.v2.model.timeline_cell_content import TimelineCellContent
        from datadog_api_client.v2.model.timeline_cell_type import TimelineCellType

        return {
            "action_metadata": (
                {
                    str: (
                        bool,
                        date,
                        datetime,
                        dict,
                        float,
                        int,
                        list,
                        str,
                        UUID,
                        none_type,
                    )
                },
            ),
            "author": (TimelineCellAuthor,),
            "can_reply": (bool,),
            "cell_content": (TimelineCellContent,),
            "created_at": (datetime,),
            "deleted_at": (datetime,),
            "deleted_by": (str,),
            "modified_at": (datetime,),
            "parent_cell_id": (str,),
            "reply_count": (int,),
            "type": (TimelineCellType,),
        }

    attribute_map = {
        "action_metadata": "action_metadata",
        "author": "author",
        "can_reply": "can_reply",
        "cell_content": "cell_content",
        "created_at": "created_at",
        "deleted_at": "deleted_at",
        "deleted_by": "deleted_by",
        "modified_at": "modified_at",
        "parent_cell_id": "parent_cell_id",
        "reply_count": "reply_count",
        "type": "type",
    }
    read_only_vars = {
        "action_metadata",
        "can_reply",
        "created_at",
        "deleted_at",
        "deleted_by",
        "modified_at",
        "parent_cell_id",
        "reply_count",
    }

    def __init__(
        self_,
        action_metadata: Union[Dict[str, Any], UnsetType] = unset,
        author: Union[TimelineCellAuthor, TimelineCellAuthorUser, UnsetType] = unset,
        can_reply: Union[bool, UnsetType] = unset,
        cell_content: Union[
            TimelineCellContent,
            TimelineCellContentComment,
            TimelineCellContentCaseCreated,
            TimelineCellContentLifecycle,
            TimelineCellContentAttributeUpdate,
            TimelineCellContentCustomAttributeUpdate,
            UnsetType,
        ] = unset,
        created_at: Union[datetime, UnsetType] = unset,
        deleted_at: Union[datetime, UnsetType] = unset,
        deleted_by: Union[str, UnsetType] = unset,
        modified_at: Union[datetime, UnsetType] = unset,
        parent_cell_id: Union[str, UnsetType] = unset,
        reply_count: Union[int, UnsetType] = unset,
        type: Union[TimelineCellType, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes of a timeline cell, representing a single event in a work item's chronological activity log (for example, a comment, status change, or assignment update).

        :param action_metadata: Optional client-specific metadata attached when the timeline cell was created.
        :type action_metadata: {str: (bool, date, datetime, dict, float, int, list, str, UUID, none_type,)}, optional

        :param author: The author of the timeline cell. Currently only user authors are supported.
        :type author: TimelineCellAuthor, optional

        :param can_reply: Whether replies can be posted to this timeline cell using ``parent_cell_id``.
        :type can_reply: bool, optional

        :param cell_content: The content payload of a timeline cell, varying by cell type. Cell types without a typed payload do not match any of these schemas, so strictly typed clients receive their ``cell_content`` unparsed.
        :type cell_content: TimelineCellContent, optional

        :param created_at: Timestamp of when the cell was created
        :type created_at: datetime, optional

        :param deleted_at: Timestamp of when the cell was deleted
        :type deleted_at: datetime, optional

        :param deleted_by: The UUID of the user who deleted the cell.
        :type deleted_by: str, optional

        :param modified_at: Timestamp of when the cell was last modified
        :type modified_at: datetime, optional

        :param parent_cell_id: The UUID of the root timeline cell this cell replies to. Omitted for root cells.
        :type parent_cell_id: str, optional

        :param reply_count: The number of active direct replies to this root timeline cell. Always 0 for reply cells.
        :type reply_count: int, optional

        :param type: The type of the timeline event. ``COMMENT`` cells carry a comment message, ``CASE_CREATED`` the work item's initial fields, ``CASE_LIFECYCLE`` a status change, ``ATTRIBUTE_UPDATE`` and ``CUSTOM_ATTRIBUTE_UPDATED`` a field change. The other types have no typed content, so strictly typed clients receive their ``cell_content`` unparsed.
        :type type: TimelineCellType, optional
        """
        if action_metadata is not unset:
            kwargs["action_metadata"] = action_metadata
        if author is not unset:
            kwargs["author"] = author
        if can_reply is not unset:
            kwargs["can_reply"] = can_reply
        if cell_content is not unset:
            kwargs["cell_content"] = cell_content
        if created_at is not unset:
            kwargs["created_at"] = created_at
        if deleted_at is not unset:
            kwargs["deleted_at"] = deleted_at
        if deleted_by is not unset:
            kwargs["deleted_by"] = deleted_by
        if modified_at is not unset:
            kwargs["modified_at"] = modified_at
        if parent_cell_id is not unset:
            kwargs["parent_cell_id"] = parent_cell_id
        if reply_count is not unset:
            kwargs["reply_count"] = reply_count
        if type is not unset:
            kwargs["type"] = type
        super().__init__(kwargs)
