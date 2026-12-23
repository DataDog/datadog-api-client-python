# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.deployment_gate_feedback_data import DeploymentGateFeedbackData
    from datadog_api_client.v2.model.deployment_gate_feedback_list_meta import DeploymentGateFeedbackListMeta


class DeploymentGateFeedbackListResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.deployment_gate_feedback_data import DeploymentGateFeedbackData
        from datadog_api_client.v2.model.deployment_gate_feedback_list_meta import DeploymentGateFeedbackListMeta

        return {
            "data": ([DeploymentGateFeedbackData],),
            "meta": (DeploymentGateFeedbackListMeta,),
        }

    attribute_map = {
        "data": "data",
        "meta": "meta",
    }

    def __init__(self_, data: List[DeploymentGateFeedbackData], meta: DeploymentGateFeedbackListMeta, **kwargs):
        """
        Paginated deployment gate feedback response.

        :param data:
        :type data: [DeploymentGateFeedbackData]

        :param meta: Pagination metadata for deployment gate feedback.
        :type meta: DeploymentGateFeedbackListMeta
        """
        super().__init__(kwargs)

        self_.data = data
        self_.meta = meta
