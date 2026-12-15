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
    from datadog_api_client_security_detection.v2.model.security_monitoring_dataset_dependents_attributes import (
        SecurityMonitoringDatasetDependentsAttributes,
    )
    from datadog_api_client_security_detection.v2.model.security_monitoring_dataset_dependents_type import (
        SecurityMonitoringDatasetDependentsType,
    )


class SecurityMonitoringDatasetDependentsData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_security_detection.v2.model.security_monitoring_dataset_dependents_attributes import (
            SecurityMonitoringDatasetDependentsAttributes,
        )
        from datadog_api_client_security_detection.v2.model.security_monitoring_dataset_dependents_type import (
            SecurityMonitoringDatasetDependentsType,
        )

        return {
            "attributes": (SecurityMonitoringDatasetDependentsAttributes,),
            "id": (str,),
            "type": (SecurityMonitoringDatasetDependentsType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: SecurityMonitoringDatasetDependentsAttributes,
        id: str,
        type: SecurityMonitoringDatasetDependentsType,
        **kwargs,
    ):
        """
        A single entry describing the dependents of one dataset.

        :param attributes: The attributes of a dataset dependents entry.
        :type attributes: SecurityMonitoringDatasetDependentsAttributes

        :param id: The UUID of the dataset.
        :type id: str

        :param type: The type of resource for a dataset dependents entry.
        :type type: SecurityMonitoringDatasetDependentsType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
