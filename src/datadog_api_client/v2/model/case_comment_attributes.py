# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Any, Dict, List, Union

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


class CaseCommentAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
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
            "attachment_ids": ([str],),
            "comment": (str,),
            "mentioned_users_uuids": ([str],),
            "parent_cell_id": (str,),
        }

    attribute_map = {
        "action_metadata": "action_metadata",
        "attachment_ids": "attachment_ids",
        "comment": "comment",
        "mentioned_users_uuids": "mentioned_users_uuids",
        "parent_cell_id": "parent_cell_id",
    }

    def __init__(
        self_,
        comment: str,
        action_metadata: Union[Dict[str, Any], UnsetType] = unset,
        attachment_ids: Union[List[str], UnsetType] = unset,
        mentioned_users_uuids: Union[List[str], UnsetType] = unset,
        parent_cell_id: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Work item comment attributes

        :param action_metadata: Client-specific key-value metadata to store on the created timeline cell.
        :type action_metadata: {str: (bool, date, datetime, dict, float, int, list, str, UUID, none_type,)}, optional

        :param attachment_ids: UUIDs of attachments to link to the comment. The attachments must already be uploaded to the work item.
        :type attachment_ids: [str], optional

        :param comment: The comment message. Supports Markdown formatting. The maximum length is 20,000 characters.
        :type comment: str

        :param mentioned_users_uuids: UUIDs of users mentioned in the comment.
        :type mentioned_users_uuids: [str], optional

        :param parent_cell_id: The UUID of the root timeline cell to reply to. Omit to post a top-level comment. If the target cell's ``can_reply`` value is ``false`` , the request returns a ``400`` error.
        :type parent_cell_id: str, optional
        """
        if action_metadata is not unset:
            kwargs["action_metadata"] = action_metadata
        if attachment_ids is not unset:
            kwargs["attachment_ids"] = attachment_ids
        if mentioned_users_uuids is not unset:
            kwargs["mentioned_users_uuids"] = mentioned_users_uuids
        if parent_cell_id is not unset:
            kwargs["parent_cell_id"] = parent_cell_id
        super().__init__(kwargs)

        self_.comment = comment
