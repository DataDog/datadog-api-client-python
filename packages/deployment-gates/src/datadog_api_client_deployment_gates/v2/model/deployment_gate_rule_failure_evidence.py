# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


class DeploymentGateRuleFailureEvidence(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "category": (str,),
            "finding": (str,),
        }

    attribute_map = {
        "category": "category",
        "finding": "finding",
    }

    def __init__(self_, category: str, finding: str, **kwargs):
        """
        Supporting evidence item for a deployment gate rule failure.

        :param category: Category of the finding, such as ``error_rate``.
        :type category: str

        :param finding: Human-readable explanation of what the analysis found.
        :type finding: str
        """
        super().__init__(kwargs)

        self_.category = category
        self_.finding = finding
