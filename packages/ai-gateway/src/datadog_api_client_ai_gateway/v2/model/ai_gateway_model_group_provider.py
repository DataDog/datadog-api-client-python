# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


class AiGatewayModelGroupProvider(ModelNormal):
    validations = {
        "id": {
            "inclusive_minimum": 1,
        },
    }

    @cached_property
    def openapi_types(_):
        return {
            "id": (int,),
            "name": (str,),
        }

    attribute_map = {
        "id": "id",
        "name": "name",
    }

    def __init__(self_, id: int, name: str, **kwargs):
        """
        Explicitly selected provider. Its current and future models are covered.

        :param id: Provider ID.
        :type id: int

        :param name: Provider display name.
        :type name: str
        """
        super().__init__(kwargs)

        self_.id = id
        self_.name = name
