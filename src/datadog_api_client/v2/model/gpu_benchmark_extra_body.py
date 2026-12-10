# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelNormal,
)


class GpuBenchmarkExtraBody(ModelNormal):
    def __init__(self_, **kwargs):
        """
        Fields merged into the body of every request, such as sampling parameters. At most 32
        fields and 4096 bytes encoded. Fields that runs set themselves are rejected: ``model`` ,
        ``messages`` , ``prompt`` , ``stream`` , ``stream_options`` , ``n`` , ``max_tokens`` ,
        ``max_completion_tokens`` , ``min_tokens`` (see ``workload.force_min_tokens`` ) and
        ``ignore_eos``. Part of the run definition. Stored and returned as is, so not for
        secrets: use headers. On update, it replaces the stored extra body as a whole, and ``{}``
        removes it.
        """
        super().__init__(kwargs)
