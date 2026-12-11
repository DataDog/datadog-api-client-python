# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_usage_metering.v2.model.temporary_grant_request_create_attributes import (
        TemporaryGrantRequestCreateAttributes,
    )
    from datadog_api_client_usage_metering.v2.model.temporary_grant_request_type import TemporaryGrantRequestType


class TemporaryGrantRequestCreateData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_usage_metering.v2.model.temporary_grant_request_create_attributes import (
            TemporaryGrantRequestCreateAttributes,
        )
        from datadog_api_client_usage_metering.v2.model.temporary_grant_request_type import TemporaryGrantRequestType

        return {
            "attributes": (TemporaryGrantRequestCreateAttributes,),
            "type": (TemporaryGrantRequestType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(self_, attributes: TemporaryGrantRequestCreateAttributes, type: TemporaryGrantRequestType, **kwargs):
        """
        The request resource to create. The server generates its ID.

        :param attributes: Immutable terms and justification for a temporary grant request.
        :type attributes: TemporaryGrantRequestCreateAttributes

        :param type: The temporary grant request resource type.
        :type type: TemporaryGrantRequestType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
