# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


class AiGatewayModelGroupRoutingRule(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "slug": (str,),
        }

    attribute_map = {
        "slug": "slug",
    }

    def __init__(self_, slug: str, **kwargs):
        """
        Routing rule in an AI Gateway model group.

        :param slug: Organization-unique routing rule slug.
        :type slug: str
        """
        super().__init__(kwargs)

        self_.slug = slug
