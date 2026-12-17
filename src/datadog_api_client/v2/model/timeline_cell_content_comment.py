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
    from datadog_api_client.v2.model.timeline_cell_content_comment_attachment import (
        TimelineCellContentCommentAttachment,
    )


class TimelineCellContentComment(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.timeline_cell_content_comment_attachment import (
            TimelineCellContentCommentAttachment,
        )

        return {
            "attachments": ([TimelineCellContentCommentAttachment],),
            "message": (str,),
        }

    attribute_map = {
        "attachments": "attachments",
        "message": "message",
    }

    def __init__(
        self_, message: str, attachments: Union[List[TimelineCellContentCommentAttachment], UnsetType] = unset, **kwargs
    ):
        """
        The content of a comment timeline cell.

        :param attachments: Attachments linked to the comment.
        :type attachments: [TimelineCellContentCommentAttachment], optional

        :param message: The text content of the comment. Supports Markdown formatting.
        :type message: str
        """
        if attachments is not unset:
            kwargs["attachments"] = attachments
        super().__init__(kwargs)

        self_.message = message
