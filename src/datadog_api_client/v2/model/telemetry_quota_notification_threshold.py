# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


class TelemetryQuotaNotificationThreshold(ModelNormal):
    validations = {
        "targets": {
            "max_items": 10,
            "min_items": 1,
        },
        "threshold": {
            "inclusive_maximum": 150,
            "inclusive_minimum": 0,
        },
    }

    @cached_property
    def openapi_types(_):
        return {
            "targets": ([str],),
            "threshold": (int,),
        }

    attribute_map = {
        "targets": "targets",
        "threshold": "threshold",
    }

    def __init__(self_, targets: List[str], threshold: int, **kwargs):
        """
        A usage percentage at which notifications are sent, and the targets that receive them.

        :param targets: The notification targets, such as ``@user@example.com`` or ``@slack-channel``. Between 1 and 10
            targets, each at most 200 characters.
        :type targets: [str]

        :param threshold: The percentage of the quota limit at which notifications are sent, from 0 to 150. Each
            threshold of a quota must be unique.
        :type threshold: int
        """
        super().__init__(kwargs)

        self_.targets = targets
        self_.threshold = threshold
