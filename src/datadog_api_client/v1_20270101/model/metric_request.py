# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


class MetricRequest(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        return {
            "q": (str,),
        }

    attribute_map = {
        "q": "q",
    }

    def __init__(self_, q: str, **kwargs):
        """
        Metric Request.

        :param q: Widget query. Deprecated - Use ``queries`` and ``formulas`` instead.
        :type q: str
        """
        super().__init__(kwargs)

        self_.q = q
