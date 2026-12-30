# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class CampaignPriority(ModelSimple):
    """
    The priority of the campaign.

    :param value: Must be one of ["high", "medium", "low", "no_priority"].
    :type value: str
    """

    allowed_values = {
        "high",
        "medium",
        "low",
        "no_priority",
    }
    HIGH: ClassVar["CampaignPriority"]
    MEDIUM: ClassVar["CampaignPriority"]
    LOW: ClassVar["CampaignPriority"]
    NO_PRIORITY: ClassVar["CampaignPriority"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


CampaignPriority.HIGH = CampaignPriority("high")
CampaignPriority.MEDIUM = CampaignPriority("medium")
CampaignPriority.LOW = CampaignPriority("low")
CampaignPriority.NO_PRIORITY = CampaignPriority("no_priority")
