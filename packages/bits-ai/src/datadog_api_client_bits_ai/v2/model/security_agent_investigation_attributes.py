# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_bits_ai.v2.model.security_agent_investigation_context_knowledge import (
        SecurityAgentInvestigationContextKnowledge,
    )
    from datadog_api_client_bits_ai.v2.model.security_agent_investigation_key_entities import (
        SecurityAgentInvestigationKeyEntities,
    )
    from datadog_api_client_bits_ai.v2.model.security_agent_investigation_key_evidence import (
        SecurityAgentInvestigationKeyEvidence,
    )
    from datadog_api_client_bits_ai.v2.model.security_agent_investigation_process_lineage import (
        SecurityAgentInvestigationProcessLineage,
    )
    from datadog_api_client_bits_ai.v2.model.security_agent_investigation_response_suggestions import (
        SecurityAgentInvestigationResponseSuggestions,
    )
    from datadog_api_client_bits_ai.v2.model.security_agent_investigation_signal import SecurityAgentInvestigationSignal
    from datadog_api_client_bits_ai.v2.model.security_agent_investigation_signal_occurrences import (
        SecurityAgentInvestigationSignalOccurrences,
    )
    from datadog_api_client_bits_ai.v2.model.security_agent_investigation_state import SecurityAgentInvestigationState
    from datadog_api_client_bits_ai.v2.model.security_agent_investigation_step_detail import (
        SecurityAgentInvestigationStepDetail,
    )
    from datadog_api_client_bits_ai.v2.model.security_agent_investigation_step import SecurityAgentInvestigationStep
    from datadog_api_client_bits_ai.v2.model.security_agent_investigation_verdict import (
        SecurityAgentInvestigationVerdict,
    )


class SecurityAgentInvestigationAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_bits_ai.v2.model.security_agent_investigation_context_knowledge import (
            SecurityAgentInvestigationContextKnowledge,
        )
        from datadog_api_client_bits_ai.v2.model.security_agent_investigation_key_entities import (
            SecurityAgentInvestigationKeyEntities,
        )
        from datadog_api_client_bits_ai.v2.model.security_agent_investigation_key_evidence import (
            SecurityAgentInvestigationKeyEvidence,
        )
        from datadog_api_client_bits_ai.v2.model.security_agent_investigation_process_lineage import (
            SecurityAgentInvestigationProcessLineage,
        )
        from datadog_api_client_bits_ai.v2.model.security_agent_investigation_response_suggestions import (
            SecurityAgentInvestigationResponseSuggestions,
        )
        from datadog_api_client_bits_ai.v2.model.security_agent_investigation_signal import (
            SecurityAgentInvestigationSignal,
        )
        from datadog_api_client_bits_ai.v2.model.security_agent_investigation_signal_occurrences import (
            SecurityAgentInvestigationSignalOccurrences,
        )
        from datadog_api_client_bits_ai.v2.model.security_agent_investigation_state import (
            SecurityAgentInvestigationState,
        )
        from datadog_api_client_bits_ai.v2.model.security_agent_investigation_step_detail import (
            SecurityAgentInvestigationStepDetail,
        )
        from datadog_api_client_bits_ai.v2.model.security_agent_investigation_step import SecurityAgentInvestigationStep
        from datadog_api_client_bits_ai.v2.model.security_agent_investigation_verdict import (
            SecurityAgentInvestigationVerdict,
        )

        return {
            "conclusion": (str,),
            "context_knowledge": ([SecurityAgentInvestigationContextKnowledge],),
            "created_at": (datetime,),
            "key_entities": (SecurityAgentInvestigationKeyEntities,),
            "key_evidence": ([SecurityAgentInvestigationKeyEvidence],),
            "process_lineage": ([SecurityAgentInvestigationProcessLineage],),
            "response_suggestions": (SecurityAgentInvestigationResponseSuggestions,),
            "rule_id": (str,),
            "signal": (SecurityAgentInvestigationSignal,),
            "signal_id": (str,),
            "signal_occurrences": (SecurityAgentInvestigationSignalOccurrences,),
            "state": (SecurityAgentInvestigationState,),
            "step_details": ([SecurityAgentInvestigationStepDetail],),
            "steps": ([SecurityAgentInvestigationStep],),
            "updated_at": (datetime,),
            "verdict": (SecurityAgentInvestigationVerdict,),
            "verdict_category": (str,),
            "verdict_reasoning": (str,),
        }

    attribute_map = {
        "conclusion": "conclusion",
        "context_knowledge": "context_knowledge",
        "created_at": "created_at",
        "key_entities": "key_entities",
        "key_evidence": "key_evidence",
        "process_lineage": "process_lineage",
        "response_suggestions": "response_suggestions",
        "rule_id": "rule_id",
        "signal": "signal",
        "signal_id": "signal_id",
        "signal_occurrences": "signal_occurrences",
        "state": "state",
        "step_details": "step_details",
        "steps": "steps",
        "updated_at": "updated_at",
        "verdict": "verdict",
        "verdict_category": "verdict_category",
        "verdict_reasoning": "verdict_reasoning",
    }

    def __init__(
        self_,
        conclusion: Union[str, UnsetType] = unset,
        context_knowledge: Union[List[SecurityAgentInvestigationContextKnowledge], UnsetType] = unset,
        created_at: Union[datetime, UnsetType] = unset,
        key_entities: Union[SecurityAgentInvestigationKeyEntities, UnsetType] = unset,
        key_evidence: Union[List[SecurityAgentInvestigationKeyEvidence], UnsetType] = unset,
        process_lineage: Union[List[SecurityAgentInvestigationProcessLineage], UnsetType] = unset,
        response_suggestions: Union[SecurityAgentInvestigationResponseSuggestions, UnsetType] = unset,
        rule_id: Union[str, UnsetType] = unset,
        signal: Union[SecurityAgentInvestigationSignal, UnsetType] = unset,
        signal_id: Union[str, UnsetType] = unset,
        signal_occurrences: Union[SecurityAgentInvestigationSignalOccurrences, UnsetType] = unset,
        state: Union[SecurityAgentInvestigationState, UnsetType] = unset,
        step_details: Union[List[SecurityAgentInvestigationStepDetail], UnsetType] = unset,
        steps: Union[List[SecurityAgentInvestigationStep], UnsetType] = unset,
        updated_at: Union[datetime, UnsetType] = unset,
        verdict: Union[SecurityAgentInvestigationVerdict, UnsetType] = unset,
        verdict_category: Union[str, UnsetType] = unset,
        verdict_reasoning: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes of an investigation. When ``fields[investigations]`` is set, only listed attributes are returned.
        Attributes the investigation doesn't have yet are absent.

        :param conclusion: Summary of the investigation's findings.
        :type conclusion: str, optional

        :param context_knowledge: The organization's context knowledge that the verdict relied on. Only returned when requested in
            ``fields[investigations]``.
        :type context_knowledge: [SecurityAgentInvestigationContextKnowledge], optional

        :param created_at: When the investigation started.
        :type created_at: datetime, optional

        :param key_entities: The entities the investigation found, by role.
        :type key_entities: SecurityAgentInvestigationKeyEntities, optional

        :param key_evidence: The evidence the verdict rests on.
        :type key_evidence: [SecurityAgentInvestigationKeyEvidence], optional

        :param process_lineage: Process trees around the processes the alert was raised on, for endpoint detection signals. Only
            returned when requested in ``fields[investigations]``.
        :type process_lineage: [SecurityAgentInvestigationProcessLineage], optional

        :param response_suggestions: Suggested responses to the signal.
        :type response_suggestions: SecurityAgentInvestigationResponseSuggestions, optional

        :param rule_id: ID of the detection rule that generated the signal.
        :type rule_id: str, optional

        :param signal: Summary of the signal the investigation is about.
        :type signal: SecurityAgentInvestigationSignal, optional

        :param signal_id: ID of the signal, in its V1 form.
        :type signal_id: str, optional

        :param signal_occurrences: Signals the same detection rule generated in the 30 days up to the investigation, including this one.
            Absent when the count is unavailable.
        :type signal_occurrences: SecurityAgentInvestigationSignalOccurrences, optional

        :param state: State of the investigation: ``investigating`` while it runs, ``completed`` after it has a result, or ``failed``
            when it produced no result before its timeout.
        :type state: SecurityAgentInvestigationState, optional

        :param step_details: The full analysis of each step and the entities it looked at, in the order of ``steps``. Only returned
            when requested in ``fields[investigations]``.
        :type step_details: [SecurityAgentInvestigationStepDetail], optional

        :param steps: The steps of the investigation, in order.
        :type steps: [SecurityAgentInvestigationStep], optional

        :param updated_at: When the investigation last changed.
        :type updated_at: datetime, optional

        :param verdict: Verdict of the investigation. Only completed investigations have one.
        :type verdict: SecurityAgentInvestigationVerdict, optional

        :param verdict_category: Subcategory of the verdict, such as ``sample_or_testing_activity`` or ``spam``. Absent when none applies,
            or when it only repeats the verdict.
        :type verdict_category: str, optional

        :param verdict_reasoning: The full reasoning behind the verdict. Only returned when requested in ``fields[investigations]``.
        :type verdict_reasoning: str, optional
        """
        if conclusion is not unset:
            kwargs["conclusion"] = conclusion
        if context_knowledge is not unset:
            kwargs["context_knowledge"] = context_knowledge
        if created_at is not unset:
            kwargs["created_at"] = created_at
        if key_entities is not unset:
            kwargs["key_entities"] = key_entities
        if key_evidence is not unset:
            kwargs["key_evidence"] = key_evidence
        if process_lineage is not unset:
            kwargs["process_lineage"] = process_lineage
        if response_suggestions is not unset:
            kwargs["response_suggestions"] = response_suggestions
        if rule_id is not unset:
            kwargs["rule_id"] = rule_id
        if signal is not unset:
            kwargs["signal"] = signal
        if signal_id is not unset:
            kwargs["signal_id"] = signal_id
        if signal_occurrences is not unset:
            kwargs["signal_occurrences"] = signal_occurrences
        if state is not unset:
            kwargs["state"] = state
        if step_details is not unset:
            kwargs["step_details"] = step_details
        if steps is not unset:
            kwargs["steps"] = steps
        if updated_at is not unset:
            kwargs["updated_at"] = updated_at
        if verdict is not unset:
            kwargs["verdict"] = verdict
        if verdict_category is not unset:
            kwargs["verdict_category"] = verdict_category
        if verdict_reasoning is not unset:
            kwargs["verdict_reasoning"] = verdict_reasoning
        super().__init__(kwargs)
