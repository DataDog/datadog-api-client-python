# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


class SecurityMonitoringRuleHealthLogCount(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "covered_date": (str,),
            "log_count": (int,),
        }

    attribute_map = {
        "covered_date": "coveredDate",
        "log_count": "logCount",
    }

    def __init__(self_, covered_date: str, log_count: int, **kwargs):
        """
        The log count of a field for one day.

        :param covered_date: The day the log count covers, in ``YYYY-MM-DD`` format.
        :type covered_date: str

        :param log_count: The number of logs containing the field on that day.
        :type log_count: int
        """
        super().__init__(kwargs)

        self_.covered_date = covered_date
        self_.log_count = log_count
