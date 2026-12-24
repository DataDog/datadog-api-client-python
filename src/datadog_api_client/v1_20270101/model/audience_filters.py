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
    from datadog_api_client.v1_20270101.model.audience_filter_item import AudienceFilterItem
    from datadog_api_client.v1_20270101.model.audience_segment_item import AudienceSegmentItem


class AudienceFilters(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.audience_filter_item import AudienceFilterItem
        from datadog_api_client.v1_20270101.model.audience_segment_item import AudienceSegmentItem

        return {
            "accounts": ([AudienceFilterItem],),
            "segments": ([AudienceSegmentItem],),
            "users": ([AudienceFilterItem],),
        }

    attribute_map = {
        "accounts": "accounts",
        "segments": "segments",
        "users": "users",
    }

    def __init__(
        self_,
        accounts: Union[List[AudienceFilterItem], UnsetType] = unset,
        segments: Union[List[AudienceSegmentItem], UnsetType] = unset,
        users: Union[List[AudienceFilterItem], UnsetType] = unset,
        **kwargs,
    ):
        """
        Audience Filters.

        :param accounts: Accounts.
        :type accounts: [AudienceFilterItem], optional

        :param segments: Segments.
        :type segments: [AudienceSegmentItem], optional

        :param users: Users.
        :type users: [AudienceFilterItem], optional
        """
        if accounts is not unset:
            kwargs["accounts"] = accounts
        if segments is not unset:
            kwargs["segments"] = segments
        if users is not unset:
            kwargs["users"] = users
        super().__init__(kwargs)
