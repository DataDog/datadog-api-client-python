# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


class ExecutionPolicyAzureScopeRule(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "target_subscriptions": ([str],),
        }

    attribute_map = {
        "target_subscriptions": "target_subscriptions",
    }

    def __init__(self_, target_subscriptions: List[str], **kwargs):
        """
        A rule restricting an Azure scope to specific subscriptions.

        :param target_subscriptions: The Azure subscription IDs this rule applies to.
        :type target_subscriptions: [str]
        """
        super().__init__(kwargs)

        self_.target_subscriptions = target_subscriptions
