# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class FeatureFlagCreationSource(ModelSimple):
    """
    Caller-reported source of a feature flag change: `UI` for the Datadog app, `MCP` for a Model Context Protocol (MCP) client, or `TF` for Terraform.

    :param value: Must be one of ["UI", "MCP", "TF"].
    :type value: str
    """

    allowed_values = {
        "UI",
        "MCP",
        "TF",
    }
    UI: ClassVar["FeatureFlagCreationSource"]
    MCP: ClassVar["FeatureFlagCreationSource"]
    TF: ClassVar["FeatureFlagCreationSource"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


FeatureFlagCreationSource.UI = FeatureFlagCreationSource("UI")
FeatureFlagCreationSource.MCP = FeatureFlagCreationSource("MCP")
FeatureFlagCreationSource.TF = FeatureFlagCreationSource("TF")
