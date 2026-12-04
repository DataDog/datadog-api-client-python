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
    from datadog_api_client_case_management.v2.model.custom_attribute_config_attributes_create import (
        CustomAttributeConfigAttributesCreate,
    )
    from datadog_api_client_case_management.v2.model.custom_attribute_config_resource_type import (
        CustomAttributeConfigResourceType,
    )


class CustomAttributeConfigCreate(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_case_management.v2.model.custom_attribute_config_attributes_create import (
            CustomAttributeConfigAttributesCreate,
        )
        from datadog_api_client_case_management.v2.model.custom_attribute_config_resource_type import (
            CustomAttributeConfigResourceType,
        )

        return {
            "attributes": (CustomAttributeConfigAttributesCreate,),
            "type": (CustomAttributeConfigResourceType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(
        self_, attributes: CustomAttributeConfigAttributesCreate, type: CustomAttributeConfigResourceType, **kwargs
    ):
        """
        Data object for creating a custom attribute configuration.

        :param attributes: Attributes required to create a custom attribute configuration.
        :type attributes: CustomAttributeConfigAttributesCreate

        :param type: JSON:API resource type for custom attribute configurations.
        :type type: CustomAttributeConfigResourceType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
