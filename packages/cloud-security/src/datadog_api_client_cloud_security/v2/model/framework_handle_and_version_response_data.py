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
    from datadog_api_client_cloud_security.v2.model.custom_framework_data_handle_and_version import (
        CustomFrameworkDataHandleAndVersion,
    )
    from datadog_api_client_cloud_security.v2.model.custom_framework_type import CustomFrameworkType


class FrameworkHandleAndVersionResponseData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_cloud_security.v2.model.custom_framework_data_handle_and_version import (
            CustomFrameworkDataHandleAndVersion,
        )
        from datadog_api_client_cloud_security.v2.model.custom_framework_type import CustomFrameworkType

        return {
            "attributes": (CustomFrameworkDataHandleAndVersion,),
            "id": (str,),
            "type": (CustomFrameworkType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(self_, attributes: CustomFrameworkDataHandleAndVersion, id: str, type: CustomFrameworkType, **kwargs):
        """
        Contains type and attributes for custom frameworks.

        :param attributes: Framework Handle and Version.
        :type attributes: CustomFrameworkDataHandleAndVersion

        :param id: The ID of the custom framework.
        :type id: str

        :param type: The type of the resource. The value must be ``custom_framework``.
        :type type: CustomFrameworkType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
