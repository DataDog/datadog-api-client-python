# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    none_type,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client_rum.v2.model.aggregated_long_tasks_response_attributes_criteria import (
        AggregatedLongTasksResponseAttributesCriteria,
    )
    from datadog_api_client_rum.v2.model.aggregated_long_tasks_by_invoker_type import AggregatedLongTasksByInvokerType


class AggregatedLongTasksResponseAttributes(ModelNormal):
    validations = {
        "sampled_view_ids": {
            "max_items": 50,
        },
        "view_count": {
            "inclusive_maximum": 2147483647,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client_rum.v2.model.aggregated_long_tasks_response_attributes_criteria import (
            AggregatedLongTasksResponseAttributesCriteria,
        )
        from datadog_api_client_rum.v2.model.aggregated_long_tasks_by_invoker_type import (
            AggregatedLongTasksByInvokerType,
        )

        return {
            "application_id": (UUID,),
            "criteria": (AggregatedLongTasksResponseAttributesCriteria,),
            "_from": (int,),
            "long_tasks_by_invoker_type": ([AggregatedLongTasksByInvokerType],),
            "sampled_view_ids": ([str],),
            "to": (int,),
            "view_count": (int,),
            "view_name": (str,),
        }

    attribute_map = {
        "application_id": "application_id",
        "criteria": "criteria",
        "_from": "from",
        "long_tasks_by_invoker_type": "long_tasks_by_invoker_type",
        "sampled_view_ids": "sampled_view_ids",
        "to": "to",
        "view_count": "view_count",
        "view_name": "view_name",
    }

    def __init__(
        self_,
        application_id: UUID,
        criteria: Union[AggregatedLongTasksResponseAttributesCriteria, none_type],
        _from: int,
        long_tasks_by_invoker_type: List[AggregatedLongTasksByInvokerType],
        sampled_view_ids: List[str],
        to: int,
        view_count: int,
        view_name: str,
        **kwargs,
    ):
        """
        Attributes of an aggregated long tasks response.

        :param application_id: The RUM application ID that was analyzed.
        :type application_id: UUID

        :param criteria: Performance criteria used to filter view instances by a metric threshold, or null if no
            criteria were applied.
        :type criteria: AggregatedLongTasksResponseAttributesCriteria, none_type

        :param _from: Start of the analyzed time range as a Unix timestamp in seconds.
        :type _from: int

        :param long_tasks_by_invoker_type: Long task statistics grouped by invoker type, sorted by impact score descending.
        :type long_tasks_by_invoker_type: [AggregatedLongTasksByInvokerType]

        :param sampled_view_ids: IDs of sampled views that contain at least one long task. At most 50 IDs are returned.
        :type sampled_view_ids: [str]

        :param to: End of the analyzed time range as a Unix timestamp in seconds.
        :type to: int

        :param view_count: Number of sampled views that contain at least one long task.
        :type view_count: int

        :param view_name: The RUM view name that was analyzed.
        :type view_name: str
        """
        super().__init__(kwargs)

        self_.application_id = application_id
        self_.criteria = criteria
        self_._from = _from
        self_.long_tasks_by_invoker_type = long_tasks_by_invoker_type
        self_.sampled_view_ids = sampled_view_ids
        self_.to = to
        self_.view_count = view_count
        self_.view_name = view_name
