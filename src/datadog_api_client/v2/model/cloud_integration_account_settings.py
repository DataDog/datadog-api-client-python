# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelNormal,
)


class CloudIntegrationAccountSettings(ModelNormal):
    def __init__(self_, **kwargs):
        """
        Integration-specific settings of the account, validated against the integration's schema.
        """
        super().__init__(kwargs)
