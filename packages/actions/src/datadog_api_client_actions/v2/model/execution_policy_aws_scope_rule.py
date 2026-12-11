# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


class ExecutionPolicyAWSScopeRule(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "target_regions": ([str],),
        }

    attribute_map = {
        "target_regions": "target_regions",
    }

    def __init__(self_, target_regions: List[str], **kwargs):
        """
        A rule restricting an AWS scope to specific regions.

        :param target_regions: The AWS regions this rule applies to.
        :type target_regions: [str]
        """
        super().__init__(kwargs)

        self_.target_regions = target_regions
