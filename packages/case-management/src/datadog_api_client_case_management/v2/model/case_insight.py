# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_case_management.v2.model.case_insight_type import CaseInsightType


class CaseInsight(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_case_management.v2.model.case_insight_type import CaseInsightType

        return {
            "ref": (str,),
            "resource_id": (str,),
            "type": (CaseInsightType,),
        }

    attribute_map = {
        "ref": "ref",
        "resource_id": "resource_id",
        "type": "type",
    }

    def __init__(self_, ref: str, resource_id: str, type: CaseInsightType, **kwargs):
        """
        A link from a work item to a related resource, in Datadog or at an external URL, which gives the work item
        its context.
        The ``type`` and ``resource_id`` pair identifies the insight, so a work item holds each resource at most once.

        :param ref: The path of the resource in Datadog (for example, ``/security/signals?event=<signal_id>`` ,
            ``/error-tracking/issue/<issue_id>`` , or ``/monitors/<monitor_id>`` ), or an absolute URL
            for ``EXTERNAL_URL`` insights.
        :type ref: str

        :param resource_id: The ID of the resource in its own product, for example a security signal ID, an Error Tracking issue ID,
            or a monitor ID.
            Products that link their resources back to the work item find it through this ID.
        :type resource_id: str

        :param type: The type of Datadog resource linked to the work item as contextual evidence. Each type corresponds to a different Datadog product signal (for example, a security finding, a monitor alert, or an incident).
        :type type: CaseInsightType
        """
        super().__init__(kwargs)

        self_.ref = ref
        self_.resource_id = resource_id
        self_.type = type
