# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Any, Dict, List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    date,
    datetime,
    none_type,
    unset,
    UnsetType,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client_ai_observability.v2.model.llm_obs_span_evaluation_metric_error import (
        LLMObsSpanEvaluationMetricError,
    )


class LLMObsSpanEvaluationMetric(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_ai_observability.v2.model.llm_obs_span_evaluation_metric_error import (
            LLMObsSpanEvaluationMetricError,
        )

        return {
            "action": (str,),
            "assessment": (str,),
            "error": (LLMObsSpanEvaluationMetricError,),
            "eval_metric_type": (str,),
            "eval_scope": (str,),
            "eval_version": (str,),
            "higher_is_better": (bool,),
            "llm_output": (str,),
            "metadata": (
                {
                    str: (
                        bool,
                        date,
                        datetime,
                        dict,
                        float,
                        int,
                        list,
                        str,
                        UUID,
                        none_type,
                    )
                },
            ),
            "reasoning": (str,),
            "status": (str,),
            "tags": ([str],),
            "value": (
                bool,
                date,
                datetime,
                dict,
                float,
                int,
                list,
                str,
                UUID,
                none_type,
            ),
        }

    attribute_map = {
        "action": "action",
        "assessment": "assessment",
        "error": "error",
        "eval_metric_type": "eval_metric_type",
        "eval_scope": "eval_scope",
        "eval_version": "eval_version",
        "higher_is_better": "higher_is_better",
        "llm_output": "llm_output",
        "metadata": "metadata",
        "reasoning": "reasoning",
        "status": "status",
        "tags": "tags",
        "value": "value",
    }

    def __init__(
        self_,
        action: Union[str, UnsetType] = unset,
        assessment: Union[str, UnsetType] = unset,
        error: Union[LLMObsSpanEvaluationMetricError, UnsetType] = unset,
        eval_metric_type: Union[str, UnsetType] = unset,
        eval_scope: Union[str, UnsetType] = unset,
        eval_version: Union[str, UnsetType] = unset,
        higher_is_better: Union[bool, UnsetType] = unset,
        llm_output: Union[str, UnsetType] = unset,
        metadata: Union[Dict[str, Any], UnsetType] = unset,
        reasoning: Union[str, UnsetType] = unset,
        status: Union[str, UnsetType] = unset,
        tags: Union[List[str], UnsetType] = unset,
        value: Union[Any, UnsetType] = unset,
        **kwargs,
    ):
        """
        An evaluation metric associated with an Agent Observability span.

        :param action: Action taken based on the evaluation result.
        :type action: str, optional

        :param assessment: Assessment result (e.g., pass or fail).
        :type assessment: str, optional

        :param error: Error information for an evaluation that failed or was skipped.
        :type error: LLMObsSpanEvaluationMetricError, optional

        :param eval_metric_type: Type of the evaluation metric (e.g., score, categorical, boolean).
        :type eval_metric_type: str, optional

        :param eval_scope: Granularity of the evaluation (e.g., span, trace, session).
        :type eval_scope: str, optional

        :param eval_version: Version of the custom evaluator configuration that produced this result.
        :type eval_version: str, optional

        :param higher_is_better: Whether a higher numeric score is better. Absent when the metric has no score direction.
        :type higher_is_better: bool, optional

        :param llm_output: Raw output from the LLM call used to determine the evaluation result.
        :type llm_output: str, optional

        :param metadata: Arbitrary JSON data associated with the evaluation.
        :type metadata: {str: (bool, date, datetime, dict, float, int, list, str, UUID, none_type,)}, optional

        :param reasoning: Human-readable reasoning for the evaluation result.
        :type reasoning: str, optional

        :param status: Status of the evaluation execution.
        :type status: str, optional

        :param tags: Tags associated with the evaluation metric.
        :type tags: [str], optional

        :param value: Value of the evaluation result.
        :type value: bool, date, datetime, dict, float, int, list, str, UUID, none_type, optional
        """
        if action is not unset:
            kwargs["action"] = action
        if assessment is not unset:
            kwargs["assessment"] = assessment
        if error is not unset:
            kwargs["error"] = error
        if eval_metric_type is not unset:
            kwargs["eval_metric_type"] = eval_metric_type
        if eval_scope is not unset:
            kwargs["eval_scope"] = eval_scope
        if eval_version is not unset:
            kwargs["eval_version"] = eval_version
        if higher_is_better is not unset:
            kwargs["higher_is_better"] = higher_is_better
        if llm_output is not unset:
            kwargs["llm_output"] = llm_output
        if metadata is not unset:
            kwargs["metadata"] = metadata
        if reasoning is not unset:
            kwargs["reasoning"] = reasoning
        if status is not unset:
            kwargs["status"] = status
        if tags is not unset:
            kwargs["tags"] = tags
        if value is not unset:
            kwargs["value"] = value
        super().__init__(kwargs)
