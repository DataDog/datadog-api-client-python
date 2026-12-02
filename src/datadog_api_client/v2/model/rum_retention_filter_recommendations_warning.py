# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


class RUMRetentionFilterRecommendationsWarning(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "code": (str,),
            "detail": (str,),
            "title": (str,),
        }

    attribute_map = {
        "code": "code",
        "detail": "detail",
        "title": "title",
    }

    def __init__(self_, code: str, detail: str, title: str, **kwargs):
        """
        A warning about the recommendations or their coverage.

        :param code: A machine-readable warning code.
        :type code: str

        :param detail: Details explaining the effect on the response.
        :type detail: str

        :param title: A short description of the warning.
        :type title: str
        """
        super().__init__(kwargs)

        self_.code = code
        self_.detail = detail
        self_.title = title
