# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SecurityAgentInvestigationField(ModelSimple):
    """
    An attribute of an investigation that `fields[investigations]` can select.

    :param value: Must be one of ["signal_id", "rule_id", "state", "verdict", "verdict_category", "conclusion", "verdict_reasoning", "signal", "signal_occurrences", "key_entities", "key_evidence", "steps", "step_details", "process_lineage", "context_knowledge", "response_suggestions", "created_at", "updated_at"].
    :type value: str
    """

    allowed_values = {
        "signal_id",
        "rule_id",
        "state",
        "verdict",
        "verdict_category",
        "conclusion",
        "verdict_reasoning",
        "signal",
        "signal_occurrences",
        "key_entities",
        "key_evidence",
        "steps",
        "step_details",
        "process_lineage",
        "context_knowledge",
        "response_suggestions",
        "created_at",
        "updated_at",
    }
    SIGNAL_ID: ClassVar["SecurityAgentInvestigationField"]
    RULE_ID: ClassVar["SecurityAgentInvestigationField"]
    STATE: ClassVar["SecurityAgentInvestigationField"]
    VERDICT: ClassVar["SecurityAgentInvestigationField"]
    VERDICT_CATEGORY: ClassVar["SecurityAgentInvestigationField"]
    CONCLUSION: ClassVar["SecurityAgentInvestigationField"]
    VERDICT_REASONING: ClassVar["SecurityAgentInvestigationField"]
    SIGNAL: ClassVar["SecurityAgentInvestigationField"]
    SIGNAL_OCCURRENCES: ClassVar["SecurityAgentInvestigationField"]
    KEY_ENTITIES: ClassVar["SecurityAgentInvestigationField"]
    KEY_EVIDENCE: ClassVar["SecurityAgentInvestigationField"]
    STEPS: ClassVar["SecurityAgentInvestigationField"]
    STEP_DETAILS: ClassVar["SecurityAgentInvestigationField"]
    PROCESS_LINEAGE: ClassVar["SecurityAgentInvestigationField"]
    CONTEXT_KNOWLEDGE: ClassVar["SecurityAgentInvestigationField"]
    RESPONSE_SUGGESTIONS: ClassVar["SecurityAgentInvestigationField"]
    CREATED_AT: ClassVar["SecurityAgentInvestigationField"]
    UPDATED_AT: ClassVar["SecurityAgentInvestigationField"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SecurityAgentInvestigationField.SIGNAL_ID = SecurityAgentInvestigationField("signal_id")
SecurityAgentInvestigationField.RULE_ID = SecurityAgentInvestigationField("rule_id")
SecurityAgentInvestigationField.STATE = SecurityAgentInvestigationField("state")
SecurityAgentInvestigationField.VERDICT = SecurityAgentInvestigationField("verdict")
SecurityAgentInvestigationField.VERDICT_CATEGORY = SecurityAgentInvestigationField("verdict_category")
SecurityAgentInvestigationField.CONCLUSION = SecurityAgentInvestigationField("conclusion")
SecurityAgentInvestigationField.VERDICT_REASONING = SecurityAgentInvestigationField("verdict_reasoning")
SecurityAgentInvestigationField.SIGNAL = SecurityAgentInvestigationField("signal")
SecurityAgentInvestigationField.SIGNAL_OCCURRENCES = SecurityAgentInvestigationField("signal_occurrences")
SecurityAgentInvestigationField.KEY_ENTITIES = SecurityAgentInvestigationField("key_entities")
SecurityAgentInvestigationField.KEY_EVIDENCE = SecurityAgentInvestigationField("key_evidence")
SecurityAgentInvestigationField.STEPS = SecurityAgentInvestigationField("steps")
SecurityAgentInvestigationField.STEP_DETAILS = SecurityAgentInvestigationField("step_details")
SecurityAgentInvestigationField.PROCESS_LINEAGE = SecurityAgentInvestigationField("process_lineage")
SecurityAgentInvestigationField.CONTEXT_KNOWLEDGE = SecurityAgentInvestigationField("context_knowledge")
SecurityAgentInvestigationField.RESPONSE_SUGGESTIONS = SecurityAgentInvestigationField("response_suggestions")
SecurityAgentInvestigationField.CREATED_AT = SecurityAgentInvestigationField("created_at")
SecurityAgentInvestigationField.UPDATED_AT = SecurityAgentInvestigationField("updated_at")
