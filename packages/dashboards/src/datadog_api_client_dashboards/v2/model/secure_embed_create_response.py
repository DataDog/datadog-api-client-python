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
    from datadog_api_client_dashboards.v2.model.secure_embed_create_response_data import SecureEmbedCreateResponseData


class SecureEmbedCreateResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_dashboards.v2.model.secure_embed_create_response_data import (
            SecureEmbedCreateResponseData,
        )

        return {
            "data": (SecureEmbedCreateResponseData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: SecureEmbedCreateResponseData, **kwargs):
        """
        Response for creating a secure embed shared dashboard.

        :param data: Data object for a secure embed create response.
        :type data: SecureEmbedCreateResponseData
        """
        super().__init__(kwargs)

        self_.data = data
