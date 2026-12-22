# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class CaseInsightType(ModelSimple):
    """
    The type of resource linked to the work item as contextual evidence. Each type corresponds to a Datadog product signal (for example, a security finding, a monitor alert, or an incident) or an external link. Use `EXTERNAL_URL` for GitHub pull requests and other external links, and `DD_DEFAULT` for general Datadog resource links. `SCM_URL` and `RUM_RECOMMENDATION` are deprecated and retained for compatibility with existing work items.

    :param value: Must be one of ["SECURITY_SIGNAL", "MONITOR", "EVENT_CORRELATION", "ERROR_TRACKING", "CLOUD_COST_RECOMMENDATION", "INCIDENT", "SENSITIVE_DATA_SCANNER_ISSUE", "EVENT", "WATCHDOG_STORY", "WIDGET", "SECURITY_FINDING", "INSIGHT_SCORECARD_CAMPAIGN", "RESOURCE_POLICY", "APM_RECOMMENDATION", "SCM_URL", "PROFILING_DOWNSIZING_EXPERIMENT", "EXTERNAL_URL", "GOVERNANCE", "DD_DEFAULT", "REMEDIATION_GROUP", "RUM_RECOMMENDATION"].
    :type value: str
    """

    allowed_values = {
        "SECURITY_SIGNAL",
        "MONITOR",
        "EVENT_CORRELATION",
        "ERROR_TRACKING",
        "CLOUD_COST_RECOMMENDATION",
        "INCIDENT",
        "SENSITIVE_DATA_SCANNER_ISSUE",
        "EVENT",
        "WATCHDOG_STORY",
        "WIDGET",
        "SECURITY_FINDING",
        "INSIGHT_SCORECARD_CAMPAIGN",
        "RESOURCE_POLICY",
        "APM_RECOMMENDATION",
        "SCM_URL",
        "PROFILING_DOWNSIZING_EXPERIMENT",
        "EXTERNAL_URL",
        "GOVERNANCE",
        "DD_DEFAULT",
        "REMEDIATION_GROUP",
        "RUM_RECOMMENDATION",
    }
    SECURITY_SIGNAL: ClassVar["CaseInsightType"]
    MONITOR: ClassVar["CaseInsightType"]
    EVENT_CORRELATION: ClassVar["CaseInsightType"]
    ERROR_TRACKING: ClassVar["CaseInsightType"]
    CLOUD_COST_RECOMMENDATION: ClassVar["CaseInsightType"]
    INCIDENT: ClassVar["CaseInsightType"]
    SENSITIVE_DATA_SCANNER_ISSUE: ClassVar["CaseInsightType"]
    EVENT: ClassVar["CaseInsightType"]
    WATCHDOG_STORY: ClassVar["CaseInsightType"]
    WIDGET: ClassVar["CaseInsightType"]
    SECURITY_FINDING: ClassVar["CaseInsightType"]
    INSIGHT_SCORECARD_CAMPAIGN: ClassVar["CaseInsightType"]
    RESOURCE_POLICY: ClassVar["CaseInsightType"]
    APM_RECOMMENDATION: ClassVar["CaseInsightType"]
    SCM_URL: ClassVar["CaseInsightType"]
    PROFILING_DOWNSIZING_EXPERIMENT: ClassVar["CaseInsightType"]
    EXTERNAL_URL: ClassVar["CaseInsightType"]
    GOVERNANCE: ClassVar["CaseInsightType"]
    DD_DEFAULT: ClassVar["CaseInsightType"]
    REMEDIATION_GROUP: ClassVar["CaseInsightType"]
    RUM_RECOMMENDATION: ClassVar["CaseInsightType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


CaseInsightType.SECURITY_SIGNAL = CaseInsightType("SECURITY_SIGNAL")
CaseInsightType.MONITOR = CaseInsightType("MONITOR")
CaseInsightType.EVENT_CORRELATION = CaseInsightType("EVENT_CORRELATION")
CaseInsightType.ERROR_TRACKING = CaseInsightType("ERROR_TRACKING")
CaseInsightType.CLOUD_COST_RECOMMENDATION = CaseInsightType("CLOUD_COST_RECOMMENDATION")
CaseInsightType.INCIDENT = CaseInsightType("INCIDENT")
CaseInsightType.SENSITIVE_DATA_SCANNER_ISSUE = CaseInsightType("SENSITIVE_DATA_SCANNER_ISSUE")
CaseInsightType.EVENT = CaseInsightType("EVENT")
CaseInsightType.WATCHDOG_STORY = CaseInsightType("WATCHDOG_STORY")
CaseInsightType.WIDGET = CaseInsightType("WIDGET")
CaseInsightType.SECURITY_FINDING = CaseInsightType("SECURITY_FINDING")
CaseInsightType.INSIGHT_SCORECARD_CAMPAIGN = CaseInsightType("INSIGHT_SCORECARD_CAMPAIGN")
CaseInsightType.RESOURCE_POLICY = CaseInsightType("RESOURCE_POLICY")
CaseInsightType.APM_RECOMMENDATION = CaseInsightType("APM_RECOMMENDATION")
CaseInsightType.SCM_URL = CaseInsightType("SCM_URL")
CaseInsightType.PROFILING_DOWNSIZING_EXPERIMENT = CaseInsightType("PROFILING_DOWNSIZING_EXPERIMENT")
CaseInsightType.EXTERNAL_URL = CaseInsightType("EXTERNAL_URL")
CaseInsightType.GOVERNANCE = CaseInsightType("GOVERNANCE")
CaseInsightType.DD_DEFAULT = CaseInsightType("DD_DEFAULT")
CaseInsightType.REMEDIATION_GROUP = CaseInsightType("REMEDIATION_GROUP")
CaseInsightType.RUM_RECOMMENDATION = CaseInsightType("RUM_RECOMMENDATION")
