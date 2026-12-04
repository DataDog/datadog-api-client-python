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
    from datadog_api_client_integrations.v2.model.web_integration_account_update_request_data import (
        WebIntegrationAccountUpdateRequestData,
    )


class WebIntegrationAccountUpdateRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_integrations.v2.model.web_integration_account_update_request_data import (
            WebIntegrationAccountUpdateRequestData,
        )

        return {
            "data": (WebIntegrationAccountUpdateRequestData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: WebIntegrationAccountUpdateRequestData, **kwargs):
        """
        Payload schema when updating a web integration account.

        :param data: Data object for updating a web integration account.
        :type data: WebIntegrationAccountUpdateRequestData
        """
        super().__init__(kwargs)

        self_.data = data
