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
    from datadog_api_client_security_detection.v2.model.security_monitoring_rule_bulk_delete_attributes import (
        SecurityMonitoringRuleBulkDeleteAttributes,
    )
    from datadog_api_client_security_detection.v2.model.security_monitoring_rule_bulk_delete_request_data_type import (
        SecurityMonitoringRuleBulkDeleteRequestDataType,
    )


class SecurityMonitoringRuleBulkDeleteData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_security_detection.v2.model.security_monitoring_rule_bulk_delete_attributes import (
            SecurityMonitoringRuleBulkDeleteAttributes,
        )
        from datadog_api_client_security_detection.v2.model.security_monitoring_rule_bulk_delete_request_data_type import (
            SecurityMonitoringRuleBulkDeleteRequestDataType,
        )

        return {
            "attributes": (SecurityMonitoringRuleBulkDeleteAttributes,),
            "id": (str,),
            "type": (SecurityMonitoringRuleBulkDeleteRequestDataType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: SecurityMonitoringRuleBulkDeleteAttributes,
        type: SecurityMonitoringRuleBulkDeleteRequestDataType,
        id: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Data for bulk deleting security monitoring rules.

        :param attributes: Attributes for bulk deleting security monitoring rules.
        :type attributes: SecurityMonitoringRuleBulkDeleteAttributes

        :param id: Request ID. This value is echoed back as the response's resource ID.
        :type id: str, optional

        :param type: The resource type for a bulk delete request.
        :type type: SecurityMonitoringRuleBulkDeleteRequestDataType
        """
        if id is not unset:
            kwargs["id"] = id
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
