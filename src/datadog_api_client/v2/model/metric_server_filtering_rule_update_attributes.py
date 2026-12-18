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
    from datadog_api_client.v2.model.metric_server_filtering_entry_input import MetricServerFilteringEntryInput


class MetricServerFilteringRuleUpdateAttributes(ModelNormal):
    validations = {
        "name": {
            "max_length": 200,
            "min_length": 1,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.metric_server_filtering_entry_input import MetricServerFilteringEntryInput

        return {
            "entries_to_add": ([MetricServerFilteringEntryInput],),
            "entries_to_remove": ([MetricServerFilteringEntryInput],),
            "name": (str,),
        }

    attribute_map = {
        "entries_to_add": "entries_to_add",
        "entries_to_remove": "entries_to_remove",
        "name": "name",
    }

    def __init__(
        self_,
        entries_to_add: Union[List[MetricServerFilteringEntryInput], UnsetType] = unset,
        entries_to_remove: Union[List[MetricServerFilteringEntryInput], UnsetType] = unset,
        name: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Server filtering rule update attributes.

        :param entries_to_add: Entries to add.
        :type entries_to_add: [MetricServerFilteringEntryInput], optional

        :param entries_to_remove: Entries to remove.
        :type entries_to_remove: [MetricServerFilteringEntryInput], optional

        :param name: Name of the filtering rule.
        :type name: str, optional
        """
        if entries_to_add is not unset:
            kwargs["entries_to_add"] = entries_to_add
        if entries_to_remove is not unset:
            kwargs["entries_to_remove"] = entries_to_remove
        if name is not unset:
            kwargs["name"] = name
        super().__init__(kwargs)
