# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


class LLMObsSpanEvaluationMetricError(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "message": (str,),
            "recommended_resolution": (str,),
            "stack": (str,),
            "type": (str,),
        }

    attribute_map = {
        "message": "message",
        "recommended_resolution": "recommended_resolution",
        "stack": "stack",
        "type": "type",
    }

    def __init__(
        self_,
        message: Union[str, UnsetType] = unset,
        recommended_resolution: Union[str, UnsetType] = unset,
        stack: Union[str, UnsetType] = unset,
        type: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Error information for an evaluation that failed or was skipped.

        :param message: A description of the error. This may include reasons the evaluation was skipped or an error message generated while running the evaluation.
        :type message: str, optional

        :param recommended_resolution: The steps required to resolve the error.
        :type recommended_resolution: str, optional

        :param stack: The stack trace associated with the evaluation error.
        :type stack: str, optional

        :param type: The error category. One of a fixed set of reasons indicating why the evaluation was skipped or failed.
        :type type: str, optional
        """
        if message is not unset:
            kwargs["message"] = message
        if recommended_resolution is not unset:
            kwargs["recommended_resolution"] = recommended_resolution
        if stack is not unset:
            kwargs["stack"] = stack
        if type is not unset:
            kwargs["type"] = type
        super().__init__(kwargs)
