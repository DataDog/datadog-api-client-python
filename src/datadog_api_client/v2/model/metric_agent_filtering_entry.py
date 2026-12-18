# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.metric_filtering_entry_attributes import MetricFilteringEntryAttributes
    from datadog_api_client.v2.model.metric_agent_filtering_entry_type import MetricAgentFilteringEntryType


class MetricAgentFilteringEntry(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.metric_filtering_entry_attributes import MetricFilteringEntryAttributes
        from datadog_api_client.v2.model.metric_agent_filtering_entry_type import MetricAgentFilteringEntryType

        return {
            "attributes": (MetricFilteringEntryAttributes,),
            "id": (str,),
            "type": (MetricAgentFilteringEntryType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_, attributes: MetricFilteringEntryAttributes, id: str, type: MetricAgentFilteringEntryType, **kwargs
    ):
        """
        Cross-rule Agent filtering entry.

        :param attributes: Attributes of a cross-rule filtering entry.
        :type attributes: MetricFilteringEntryAttributes

        :param id: Entry ID, equal to its value.
        :type id: str

        :param type: Agent filtering entry type.
        :type type: MetricAgentFilteringEntryType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
