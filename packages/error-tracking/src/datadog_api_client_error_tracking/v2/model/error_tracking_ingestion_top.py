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
    from datadog_api_client_error_tracking.v2.model.error_tracking_ingestion_top_value import (
        ErrorTrackingIngestionTopValue,
    )


class ErrorTrackingIngestionTop(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_error_tracking.v2.model.error_tracking_ingestion_top_value import (
            ErrorTrackingIngestionTopValue,
        )

        return {
            "field": (str,),
            "values": ([ErrorTrackingIngestionTopValue],),
        }

    attribute_map = {
        "field": "field",
        "values": "values",
    }

    def __init__(self_, field: str, values: List[ErrorTrackingIngestionTopValue], **kwargs):
        """
        Top breakdown of where errors come from.

        :param field: Event field used for the breakdown.
        :type field: str

        :param values: Top values for the breakdown field.
        :type values: [ErrorTrackingIngestionTopValue]
        """
        super().__init__(kwargs)

        self_.field = field
        self_.values = values
