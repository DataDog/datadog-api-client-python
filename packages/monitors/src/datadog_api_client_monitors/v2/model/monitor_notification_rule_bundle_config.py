# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


class MonitorNotificationRuleBundleConfig(ModelNormal):
    validations = {
        "duration": {
            "inclusive_maximum": 2147483647,
        },
    }

    @cached_property
    def openapi_types(_):
        return {
            "duration": (int,),
            "enabled": (bool,),
        }

    attribute_map = {
        "duration": "duration",
        "enabled": "enabled",
    }

    def __init__(self_, duration: Union[int, UnsetType] = unset, enabled: Union[bool, UnsetType] = unset, **kwargs):
        """
        Use bundle config to enable alert bundling to reduce monitor signal noises. **Note** : This feature is in preview and is subject to change.
        If you have any feedback, contact `Datadog support <https://docs.datadoghq.com/help/>`_.

        :param duration: Duration of the bundling period.
        :type duration: int, optional

        :param enabled: Whether alert bundling is enabled for this rule. **Note** : This field is in preview and is subject to change.
            If you have any feedback, contact `Datadog support <https://docs.datadoghq.com/help/>`_.
        :type enabled: bool, optional
        """
        if duration is not unset:
            kwargs["duration"] = duration
        if enabled is not unset:
            kwargs["enabled"] = enabled
        super().__init__(kwargs)
