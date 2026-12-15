# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_cloud_cost_management.v2.model.azure_uc_config_pair import AzureUCConfigPair


class AzureUCConfigsResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_cloud_cost_management.v2.model.azure_uc_config_pair import AzureUCConfigPair

        return {
            "data": ([AzureUCConfigPair],),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: List[AzureUCConfigPair], **kwargs):
        """
        List of Azure accounts with configs.

        :param data: An Azure config pair.
        :type data: [AzureUCConfigPair]
        """
        super().__init__(kwargs)

        self_.data = data
