# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


class MonitorNotificationRuleOptions(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "is_threaded": (bool,),
        }

    attribute_map = {
        "is_threaded": "is_threaded",
    }

    def __init__(self_, is_threaded: bool, **kwargs):
        """
        Additional options for the monitor notification rule.

        :param is_threaded: Whether notifications from this rule are threaded. When ``true`` , Datadog posts follow-up notifications
            for the same monitor alert cycle as replies in a single thread. Supported chat integrations are Slack,
            Microsoft Teams, and Google Chat. Threading is not supported on Datadog for Government sites
            (US1-FED and US2-FED). Defaults to ``false`` (not threaded) when ``rule_options`` is omitted.
            Cannot be ``true`` when ``bundle_config`` is set.
        :type is_threaded: bool
        """
        super().__init__(kwargs)

        self_.is_threaded = is_threaded
