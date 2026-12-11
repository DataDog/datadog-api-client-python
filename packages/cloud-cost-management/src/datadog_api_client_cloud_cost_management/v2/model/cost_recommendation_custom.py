# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelNormal,
)


class CostRecommendationCustom(ModelNormal):
    def __init__(self_, **kwargs):
        """
        The parts of the recommendation's attributes selected by the request's ``@`` ``projection`` paths,
        with the event's structure and JSON types: ``custom.a.b`` holds the attribute ``@a.b``. Present only
        when the request has ``projection`` and a path matched.
        """
        super().__init__(kwargs)
