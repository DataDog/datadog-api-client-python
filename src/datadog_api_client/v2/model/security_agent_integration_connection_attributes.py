# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


class SecurityAgentIntegrationConnectionAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "connection_id": (str,),
        }

    attribute_map = {
        "connection_id": "connection_id",
    }

    def __init__(self_, connection_id: str, **kwargs):
        """
        Attributes of an integration connection.

        :param connection_id: The ID of the Action Platform connection, a lowercase UUID. Its credentials are not checked. The connection
            must exist, you must be able to view it, and its type must fit the tool. Connection groups are not
            supported. To set it with an application key, turn on Actions API access for the key. If access to the
            connection is restricted and Bits Security Analyst does not have it yet, you must be able to edit the
            connection.
        :type connection_id: str
        """
        super().__init__(kwargs)

        self_.connection_id = connection_id
