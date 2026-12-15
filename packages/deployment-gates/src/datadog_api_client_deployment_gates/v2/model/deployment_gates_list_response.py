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
    from datadog_api_client_deployment_gates.v2.model.deployment_gate_response_data import DeploymentGateResponseData
    from datadog_api_client_deployment_gates.v2.model.deployment_gates_list_response_meta import (
        DeploymentGatesListResponseMeta,
    )


class DeploymentGatesListResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_deployment_gates.v2.model.deployment_gate_response_data import (
            DeploymentGateResponseData,
        )
        from datadog_api_client_deployment_gates.v2.model.deployment_gates_list_response_meta import (
            DeploymentGatesListResponseMeta,
        )

        return {
            "data": ([DeploymentGateResponseData],),
            "meta": (DeploymentGatesListResponseMeta,),
        }

    attribute_map = {
        "data": "data",
        "meta": "meta",
    }

    def __init__(
        self_,
        data: Union[List[DeploymentGateResponseData], UnsetType] = unset,
        meta: Union[DeploymentGatesListResponseMeta, UnsetType] = unset,
        **kwargs,
    ):
        """
        Response containing a paginated list of deployment gates.

        :param data: Array of deployment gates.
        :type data: [DeploymentGateResponseData], optional

        :param meta: Metadata for a list of deployment gates response.
        :type meta: DeploymentGatesListResponseMeta, optional
        """
        if data is not unset:
            kwargs["data"] = data
        if meta is not unset:
            kwargs["meta"] = meta
        super().__init__(kwargs)
