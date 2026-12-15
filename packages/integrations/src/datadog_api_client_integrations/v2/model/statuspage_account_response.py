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
    from datadog_api_client_integrations.v2.model.statuspage_account_response_data import StatuspageAccountResponseData


class StatuspageAccountResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_integrations.v2.model.statuspage_account_response_data import (
            StatuspageAccountResponseData,
        )

        return {
            "data": (StatuspageAccountResponseData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: StatuspageAccountResponseData, **kwargs):
        """
        Response containing a Statuspage account.

        :param data: Statuspage account data from a response.
        :type data: StatuspageAccountResponseData
        """
        super().__init__(kwargs)

        self_.data = data
