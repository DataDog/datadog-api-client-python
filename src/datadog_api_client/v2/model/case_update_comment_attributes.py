# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


class CaseUpdateCommentAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "attachment_ids": ([str],),
            "comment": (str,),
        }

    attribute_map = {
        "attachment_ids": "attachment_ids",
        "comment": "comment",
    }

    def __init__(self_, comment: str, attachment_ids: Union[List[str], UnsetType] = unset, **kwargs):
        """
        Attributes for updating a comment.

        :param attachment_ids: UUIDs of attachments to link to the comment. The attachments must already be uploaded to the work item. Attachments already linked to the comment are preserved.
        :type attachment_ids: [str], optional

        :param comment: The updated comment message. Supports Markdown formatting. The maximum length is 20,000 characters.
        :type comment: str
        """
        if attachment_ids is not unset:
            kwargs["attachment_ids"] = attachment_ids
        super().__init__(kwargs)

        self_.comment = comment
