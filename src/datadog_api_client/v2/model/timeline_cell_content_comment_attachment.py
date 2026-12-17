# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    unset,
    UnsetType,
)


class TimelineCellContentCommentAttachment(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "deleted_at": (datetime,),
            "deleted_by": (str,),
            "id": (str,),
        }

    attribute_map = {
        "deleted_at": "deleted_at",
        "deleted_by": "deleted_by",
        "id": "id",
    }
    read_only_vars = {
        "deleted_at",
        "deleted_by",
    }

    def __init__(
        self_,
        id: str,
        deleted_at: Union[datetime, UnsetType] = unset,
        deleted_by: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        An attachment linked to a comment timeline cell.

        :param deleted_at: Timestamp of when the attachment was deleted.
        :type deleted_at: datetime, optional

        :param deleted_by: The UUID of the user who deleted the attachment.
        :type deleted_by: str, optional

        :param id: The UUID of the attachment.
        :type id: str
        """
        if deleted_at is not unset:
            kwargs["deleted_at"] = deleted_at
        if deleted_by is not unset:
            kwargs["deleted_by"] = deleted_by
        super().__init__(kwargs)

        self_.id = id
