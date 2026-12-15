# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class TimelineCellType(ModelSimple):
    """
    The type of the timeline event. `COMMENT` cells carry a comment message, `CASE_CREATED` the work item's initial fields, `CASE_LIFECYCLE` a status change, `ATTRIBUTE_UPDATE` and `CUSTOM_ATTRIBUTE_UPDATED` a field change. The other types have no typed content, so strictly typed clients receive their `cell_content` unparsed.

    :param value: Must be one of ["COMMENT", "ATTRIBUTE_UPDATE", "CASE_LIFECYCLE", "CASE_CREATED", "INTEGRATION", "NOTEBOOK_ADDED", "AUTO_CLOSED", "PROJECT_UPDATED", "EC_SIGNALS_DELETED", "CUSTOM", "RECOMMENDATION_ERROR_TRACKING_FIX", "CASE_LINK_AFFECTED", "CASE_MERGED", "CUSTOM_ATTRIBUTE_UPDATED", "ATTACHMENT", "REVIEW_DECISIONS_REQUESTED", "REVIEW_DECISION_RESOLVED", "REVIEW_DELETED", "REVIEW_UPDATED", "AGENT_SESSION_STARTED"].
    :type value: str
    """

    allowed_values = {
        "COMMENT",
        "ATTRIBUTE_UPDATE",
        "CASE_LIFECYCLE",
        "CASE_CREATED",
        "INTEGRATION",
        "NOTEBOOK_ADDED",
        "AUTO_CLOSED",
        "PROJECT_UPDATED",
        "EC_SIGNALS_DELETED",
        "CUSTOM",
        "RECOMMENDATION_ERROR_TRACKING_FIX",
        "CASE_LINK_AFFECTED",
        "CASE_MERGED",
        "CUSTOM_ATTRIBUTE_UPDATED",
        "ATTACHMENT",
        "REVIEW_DECISIONS_REQUESTED",
        "REVIEW_DECISION_RESOLVED",
        "REVIEW_DELETED",
        "REVIEW_UPDATED",
        "AGENT_SESSION_STARTED",
    }
    COMMENT: ClassVar["TimelineCellType"]
    ATTRIBUTE_UPDATE: ClassVar["TimelineCellType"]
    CASE_LIFECYCLE: ClassVar["TimelineCellType"]
    CASE_CREATED: ClassVar["TimelineCellType"]
    INTEGRATION: ClassVar["TimelineCellType"]
    NOTEBOOK_ADDED: ClassVar["TimelineCellType"]
    AUTO_CLOSED: ClassVar["TimelineCellType"]
    PROJECT_UPDATED: ClassVar["TimelineCellType"]
    EC_SIGNALS_DELETED: ClassVar["TimelineCellType"]
    CUSTOM: ClassVar["TimelineCellType"]
    RECOMMENDATION_ERROR_TRACKING_FIX: ClassVar["TimelineCellType"]
    CASE_LINK_AFFECTED: ClassVar["TimelineCellType"]
    CASE_MERGED: ClassVar["TimelineCellType"]
    CUSTOM_ATTRIBUTE_UPDATED: ClassVar["TimelineCellType"]
    ATTACHMENT: ClassVar["TimelineCellType"]
    REVIEW_DECISIONS_REQUESTED: ClassVar["TimelineCellType"]
    REVIEW_DECISION_RESOLVED: ClassVar["TimelineCellType"]
    REVIEW_DELETED: ClassVar["TimelineCellType"]
    REVIEW_UPDATED: ClassVar["TimelineCellType"]
    AGENT_SESSION_STARTED: ClassVar["TimelineCellType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


TimelineCellType.COMMENT = TimelineCellType("COMMENT")
TimelineCellType.ATTRIBUTE_UPDATE = TimelineCellType("ATTRIBUTE_UPDATE")
TimelineCellType.CASE_LIFECYCLE = TimelineCellType("CASE_LIFECYCLE")
TimelineCellType.CASE_CREATED = TimelineCellType("CASE_CREATED")
TimelineCellType.INTEGRATION = TimelineCellType("INTEGRATION")
TimelineCellType.NOTEBOOK_ADDED = TimelineCellType("NOTEBOOK_ADDED")
TimelineCellType.AUTO_CLOSED = TimelineCellType("AUTO_CLOSED")
TimelineCellType.PROJECT_UPDATED = TimelineCellType("PROJECT_UPDATED")
TimelineCellType.EC_SIGNALS_DELETED = TimelineCellType("EC_SIGNALS_DELETED")
TimelineCellType.CUSTOM = TimelineCellType("CUSTOM")
TimelineCellType.RECOMMENDATION_ERROR_TRACKING_FIX = TimelineCellType("RECOMMENDATION_ERROR_TRACKING_FIX")
TimelineCellType.CASE_LINK_AFFECTED = TimelineCellType("CASE_LINK_AFFECTED")
TimelineCellType.CASE_MERGED = TimelineCellType("CASE_MERGED")
TimelineCellType.CUSTOM_ATTRIBUTE_UPDATED = TimelineCellType("CUSTOM_ATTRIBUTE_UPDATED")
TimelineCellType.ATTACHMENT = TimelineCellType("ATTACHMENT")
TimelineCellType.REVIEW_DECISIONS_REQUESTED = TimelineCellType("REVIEW_DECISIONS_REQUESTED")
TimelineCellType.REVIEW_DECISION_RESOLVED = TimelineCellType("REVIEW_DECISION_RESOLVED")
TimelineCellType.REVIEW_DELETED = TimelineCellType("REVIEW_DELETED")
TimelineCellType.REVIEW_UPDATED = TimelineCellType("REVIEW_UPDATED")
TimelineCellType.AGENT_SESSION_STARTED = TimelineCellType("AGENT_SESSION_STARTED")
