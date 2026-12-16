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
    UUID,
)


class CostRecommendationWorkItem(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "id": (UUID,),
            "key": (str,),
            "status": (str,),
            "updated_at": (datetime,),
        }

    attribute_map = {
        "id": "id",
        "key": "key",
        "status": "status",
        "updated_at": "updated_at",
    }

    def __init__(self_, id: UUID, key: str, status: str, updated_at: Union[datetime, UnsetType] = unset, **kwargs):
        """
        The Cloud Cost Management work item tracking the recommendation. Omitted when the recommendation
        has no work item. Use its ``key`` with the Case Management API to read or update the work item.

        :param id: UUID of the work item's case. Required by the Case Management link-cases and watch APIs, which
            do not accept the key.
        :type id: UUID

        :param key: Key of the work item (for example, ``CCM-123`` ).
        :type key: str

        :param status: Status of the work item (for example, ``Open`` , ``In Progress`` , ``Completed`` , or ``Dismissed`` ). It
            follows the same live rules as the recommendation's ``status``.
        :type status: str

        :param updated_at: Time the work item was last updated. Omitted when unknown.
        :type updated_at: datetime, optional
        """
        if updated_at is not unset:
            kwargs["updated_at"] = updated_at
        super().__init__(kwargs)

        self_.id = id
        self_.key = key
        self_.status = status
