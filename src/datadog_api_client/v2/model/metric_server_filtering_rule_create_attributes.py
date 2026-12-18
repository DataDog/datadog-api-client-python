# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.metric_server_filtering_entry_input import MetricServerFilteringEntryInput


class MetricServerFilteringRuleCreateAttributes(ModelNormal):
    validations = {
        "entries": {
            "min_items": 1,
        },
        "name": {
            "max_length": 200,
            "min_length": 1,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.metric_server_filtering_entry_input import MetricServerFilteringEntryInput

        return {
            "entries": ([MetricServerFilteringEntryInput],),
            "name": (str,),
        }

    attribute_map = {
        "entries": "entries",
        "name": "name",
    }

    def __init__(self_, entries: List[MetricServerFilteringEntryInput], name: str, **kwargs):
        """
        Server filtering rule create attributes.

        :param entries: Rule entries.
        :type entries: [MetricServerFilteringEntryInput]

        :param name: Name of the filtering rule.
        :type name: str
        """
        super().__init__(kwargs)

        self_.entries = entries
        self_.name = name
