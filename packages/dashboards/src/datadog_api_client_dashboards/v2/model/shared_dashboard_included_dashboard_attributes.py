# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


class SharedDashboardIncludedDashboardAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "title": (str,),
        }

    attribute_map = {
        "title": "title",
    }

    def __init__(self_, title: str, **kwargs):
        """
        Attributes of the included dashboard.

        :param title: Dashboard title.
        :type title: str
        """
        super().__init__(kwargs)

        self_.title = title
