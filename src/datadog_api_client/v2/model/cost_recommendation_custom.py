# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelNormal,
)


class CostRecommendationCustom(ModelNormal):
    def __init__(self_, **kwargs):
        """
        The parts of the recommendation's attributes selected by the request's ``@`` ``projection`` paths
        and the default paths, with the event's structure and JSON types: ``custom.a.b`` holds the attribute
        ``@a.b`` , so any value returned here can be used as a filter on ``@a.b``. The default paths are always
        selected: ``@code_location.file_path`` , ``@actions.recommender.id`` , and each action's work item
        ``@actions.ccm_work_item.id`` , ``@actions.ccm_work_item.key`` , and ``@actions.ccm_work_item.status``.
        Absent when nothing matched.
        """
        super().__init__(kwargs)
