# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class CloudIntegrationSchemaType(ModelSimple):
    """
    The type of the cloud integration schema resource. Always `integration-schema`.

    :param value: If omitted defaults to "integration-schema". Must be one of ["integration-schema"].
    :type value: str
    """

    allowed_values = {
        "integration-schema",
    }
    INTEGRATION_SCHEMA: ClassVar["CloudIntegrationSchemaType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


CloudIntegrationSchemaType.INTEGRATION_SCHEMA = CloudIntegrationSchemaType("integration-schema")
