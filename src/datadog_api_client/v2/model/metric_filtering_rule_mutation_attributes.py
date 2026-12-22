# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


class MetricFilteringRuleMutationAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "filtered_out_entries_count": (int,),
            "filtered_out_entries_message": (str,),
        }

    attribute_map = {
        "filtered_out_entries_count": "filtered_out_entries_count",
        "filtered_out_entries_message": "filtered_out_entries_message",
    }

    def __init__(
        self_, filtered_out_entries_count: int, filtered_out_entries_message: Union[str, UnsetType] = unset, **kwargs
    ):
        """
        Result of a create, replace, or update of a filtering rule.

        :param filtered_out_entries_count: Number of requested entries that were filtered out and not saved.
        :type filtered_out_entries_count: int

        :param filtered_out_entries_message: Human-readable message about the filtered out entries. Omitted when ``filtered_out_entries_count`` is ``0``.
        :type filtered_out_entries_message: str, optional
        """
        if filtered_out_entries_message is not unset:
            kwargs["filtered_out_entries_message"] = filtered_out_entries_message
        super().__init__(kwargs)

        self_.filtered_out_entries_count = filtered_out_entries_count
