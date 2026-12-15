# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


class ObservabilityPipelineOpentelemetrySourceHttp(ModelNormal):
    validations = {
        "headers": {
            "max_items": 10,
        },
    }

    @cached_property
    def openapi_types(_):
        return {
            "headers": ([str],),
        }

    attribute_map = {
        "headers": "headers",
    }

    def __init__(self_, headers: Union[List[str], UnsetType] = unset, **kwargs):
        """
        Settings for the HTTP listener of the ``opentelemetry`` source. Only supported in logs pipelines;
        does not apply to OTLP over gRPC. Requires Observability Pipelines Worker 2.27.0 or later.

        :param headers: Exact HTTP request header names whose values are copied onto each log event, as top-level fields
            named after the header. Names are matched case-insensitively. A field that already exists on the
            event is kept, and a header missing from the request sets its field to ``null``.

            Header values become event data: they are sent to downstream destinations and appear in Live
            Capture samples. Credential headers, such as ``Authorization`` and the source's own token headers,
            are rejected.
        :type headers: [str], optional
        """
        if headers is not unset:
            kwargs["headers"] = headers
        super().__init__(kwargs)
