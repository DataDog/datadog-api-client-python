# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    UUID,
)


class SecurityAgentActionConnectionUpdateAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "connection_id": (UUID,),
        }

    attribute_map = {
        "connection_id": "connection_id",
    }

    def __init__(self_, connection_id: UUID, **kwargs):
        """
        Attributes for setting an external tool action connection binding.

        :param connection_id: Workflow Automation action connection UUID to bind to this external source.
        :type connection_id: UUID
        """
        super().__init__(kwargs)

        self_.connection_id = connection_id
