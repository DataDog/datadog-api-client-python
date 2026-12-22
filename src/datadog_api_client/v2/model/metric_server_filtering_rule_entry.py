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
    from datadog_api_client.v2.model.metric_filtering_rule_entry_attributes import MetricFilteringRuleEntryAttributes
    from datadog_api_client.v2.model.metric_server_filtering_entry_type import MetricServerFilteringEntryType


class MetricServerFilteringRuleEntry(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.metric_filtering_rule_entry_attributes import (
            MetricFilteringRuleEntryAttributes,
        )
        from datadog_api_client.v2.model.metric_server_filtering_entry_type import MetricServerFilteringEntryType

        return {
            "attributes": (MetricFilteringRuleEntryAttributes,),
            "id": (str,),
            "type": (MetricServerFilteringEntryType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_, attributes: MetricFilteringRuleEntryAttributes, id: str, type: MetricServerFilteringEntryType, **kwargs
    ):
        """
        Entry of a Server filtering rule.

        :param attributes: Attributes of an entry of a filtering rule.
        :type attributes: MetricFilteringRuleEntryAttributes

        :param id: Entry ID, equal to its value.
        :type id: str

        :param type: Server filtering entry type.
        :type type: MetricServerFilteringEntryType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
