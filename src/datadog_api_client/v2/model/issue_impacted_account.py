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


class IssueImpactedAccount(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "error_count": (int,),
            "id": (str,),
            "name": (str,),
            "segment_ids": ([str],),
        }

    attribute_map = {
        "error_count": "error_count",
        "id": "id",
        "name": "name",
        "segment_ids": "segment_ids",
    }

    def __init__(
        self_, error_count: int, id: str, segment_ids: List[str], name: Union[str, UnsetType] = unset, **kwargs
    ):
        """
        An account affected by the issue.

        :param error_count: Number of the issue's error events for this account.
        :type error_count: int

        :param id: Account ID, from the ``account.id`` attribute.
        :type id: str

        :param name: Account name from the errors or, if absent, from the Product Analytics account profile. Omitted when
            unavailable.
        :type name: str, optional

        :param segment_ids: IDs of the requested segments the account belongs to.
        :type segment_ids: [str]
        """
        if name is not unset:
            kwargs["name"] = name
        super().__init__(kwargs)

        self_.error_count = error_count
        self_.id = id
        self_.segment_ids = segment_ids
