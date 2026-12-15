# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_ai_observability.v2.model.llm_obs_experiment_data_response import (
        LLMObsExperimentDataResponse,
    )
    from datadog_api_client_ai_observability.v2.model.llm_obs_cursor_meta import LLMObsCursorMeta


class LLMObsExperimentsResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_ai_observability.v2.model.llm_obs_experiment_data_response import (
            LLMObsExperimentDataResponse,
        )
        from datadog_api_client_ai_observability.v2.model.llm_obs_cursor_meta import LLMObsCursorMeta

        return {
            "data": ([LLMObsExperimentDataResponse],),
            "meta": (LLMObsCursorMeta,),
        }

    attribute_map = {
        "data": "data",
        "meta": "meta",
    }

    def __init__(
        self_, data: List[LLMObsExperimentDataResponse], meta: Union[LLMObsCursorMeta, UnsetType] = unset, **kwargs
    ):
        """
        Response containing a list of Agent Observability experiments.

        :param data: List of experiments.
        :type data: [LLMObsExperimentDataResponse]

        :param meta: Pagination cursor metadata.
        :type meta: LLMObsCursorMeta, optional
        """
        if meta is not unset:
            kwargs["meta"] = meta
        super().__init__(kwargs)

        self_.data = data
