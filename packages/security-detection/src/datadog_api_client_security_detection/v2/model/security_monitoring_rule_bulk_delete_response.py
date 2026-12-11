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
    from datadog_api_client_security_detection.v2.model.security_monitoring_rule_bulk_delete_response_data import (
        SecurityMonitoringRuleBulkDeleteResponseData,
    )


class SecurityMonitoringRuleBulkDeleteResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_security_detection.v2.model.security_monitoring_rule_bulk_delete_response_data import (
            SecurityMonitoringRuleBulkDeleteResponseData,
        )

        return {
            "data": (SecurityMonitoringRuleBulkDeleteResponseData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: Union[SecurityMonitoringRuleBulkDeleteResponseData, UnsetType] = unset, **kwargs):
        """
        Response for bulk deleting security monitoring rules.

        :param data: Data for the bulk delete response.
        :type data: SecurityMonitoringRuleBulkDeleteResponseData, optional
        """
        if data is not unset:
            kwargs["data"] = data
        super().__init__(kwargs)
