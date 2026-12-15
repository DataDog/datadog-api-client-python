# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_security_detection.v2.model.security_monitoring_suppressions_page_meta import (
        SecurityMonitoringSuppressionsPageMeta,
    )


class SecurityMonitoringSuppressionsMeta(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_security_detection.v2.model.security_monitoring_suppressions_page_meta import (
            SecurityMonitoringSuppressionsPageMeta,
        )

        return {
            "page": (SecurityMonitoringSuppressionsPageMeta,),
        }

    attribute_map = {
        "page": "page",
    }

    def __init__(self_, page: Union[SecurityMonitoringSuppressionsPageMeta, UnsetType] = unset, **kwargs):
        """
        Metadata for the suppression list response.

        :param page: Pagination metadata.
        :type page: SecurityMonitoringSuppressionsPageMeta, optional
        """
        if page is not unset:
            kwargs["page"] = page
        super().__init__(kwargs)
