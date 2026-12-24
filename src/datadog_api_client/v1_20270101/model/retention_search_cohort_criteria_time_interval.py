# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v1_20270101.model.retention_search_cohort_criteria_time_interval_type import (
        RetentionSearchCohortCriteriaTimeIntervalType,
    )
    from datadog_api_client.v1_20270101.model.retention_search_cohort_criteria_time_interval_value import (
        RetentionSearchCohortCriteriaTimeIntervalValue,
    )
    from datadog_api_client.v1_20270101.model.calendar_interval_day import CalendarIntervalDay
    from datadog_api_client.v1_20270101.model.calendar_interval_week import CalendarIntervalWeek
    from datadog_api_client.v1_20270101.model.calendar_interval_month import CalendarIntervalMonth


class RetentionSearchCohortCriteriaTimeInterval(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.retention_search_cohort_criteria_time_interval_type import (
            RetentionSearchCohortCriteriaTimeIntervalType,
        )
        from datadog_api_client.v1_20270101.model.retention_search_cohort_criteria_time_interval_value import (
            RetentionSearchCohortCriteriaTimeIntervalValue,
        )

        return {
            "type": (RetentionSearchCohortCriteriaTimeIntervalType,),
            "value": (RetentionSearchCohortCriteriaTimeIntervalValue,),
        }

    attribute_map = {
        "type": "type",
        "value": "value",
    }

    def __init__(
        self_,
        type: RetentionSearchCohortCriteriaTimeIntervalType,
        value: Union[
            RetentionSearchCohortCriteriaTimeIntervalValue,
            CalendarIntervalDay,
            CalendarIntervalWeek,
            CalendarIntervalMonth,
        ],
        **kwargs,
    ):
        """
        Retention Search Cohort Criteria Time Interval.

        :param type: Type discriminator.
        :type type: RetentionSearchCohortCriteriaTimeIntervalType

        :param value: Retention Search Cohort Criteria Time Interval Value.
        :type value: RetentionSearchCohortCriteriaTimeIntervalValue
        """
        super().__init__(kwargs)

        self_.type = type
        self_.value = value
