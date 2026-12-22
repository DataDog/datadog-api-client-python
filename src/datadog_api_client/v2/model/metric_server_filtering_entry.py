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
    from datadog_api_client.v2.model.metric_server_filtering_entry_type import MetricServerFilteringEntryType


class MetricServerFilteringEntry(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.metric_filtering_entry_attributes import MetricFilteringEntryAttributes
        from datadog_api_client.v2.model.metric_server_filtering_entry_type import MetricServerFilteringEntryType

        return {
            "attributes": (MetricFilteringEntryAttributes,),
            "id": (str,),
            "type": (MetricServerFilteringEntryType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_, attributes: MetricFilteringEntryAttributes, id: str, type: MetricServerFilteringEntryType, **kwargs
    ):
        """
        Cross-rule Server filtering entry.

        :param attributes: Attributes of a cross-rule filtering entry.
        :type attributes: MetricFilteringEntryAttributes

        :param id: Entry ID, equal to its value.
        :type id: str

        :param type: Server filtering entry type.
        :type type: MetricServerFilteringEntryType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
