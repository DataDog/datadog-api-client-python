# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class FeatureFlagChangeEventCreationSource(ModelSimple):
    """
    Reported source of the change: `UI` for the Datadog app, `MCP` for a Model Context Protocol (MCP) client, or `TF` for Terraform. Null when no source was recorded.

    :param value: Must be one of ["UI", "MCP", "TF"].
    :type value: str
    """

    allowed_values = {
        "UI",
        "MCP",
        "TF",
    }
    UI: ClassVar["FeatureFlagChangeEventCreationSource"]
    MCP: ClassVar["FeatureFlagChangeEventCreationSource"]
    TF: ClassVar["FeatureFlagChangeEventCreationSource"]

    _nullable = True

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


FeatureFlagChangeEventCreationSource.UI = FeatureFlagChangeEventCreationSource("UI")
FeatureFlagChangeEventCreationSource.MCP = FeatureFlagChangeEventCreationSource("MCP")
FeatureFlagChangeEventCreationSource.TF = FeatureFlagChangeEventCreationSource("TF")
