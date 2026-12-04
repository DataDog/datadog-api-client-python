# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelNormal,
)


class IssueSampleEvent(ModelNormal):
    def __init__(self_, **kwargs):
        """
        Raw error event, as stored by its data source. Its fields differ between APM, logs, and RUM.
        """
        super().__init__(kwargs)
