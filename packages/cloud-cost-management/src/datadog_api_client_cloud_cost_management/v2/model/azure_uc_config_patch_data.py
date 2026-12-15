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
    from datadog_api_client_cloud_cost_management.v2.model.azure_uc_config_patch_request_attributes import (
        AzureUCConfigPatchRequestAttributes,
    )
    from datadog_api_client_cloud_cost_management.v2.model.azure_uc_config_patch_request_type import (
        AzureUCConfigPatchRequestType,
    )


class AzureUCConfigPatchData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_cloud_cost_management.v2.model.azure_uc_config_patch_request_attributes import (
            AzureUCConfigPatchRequestAttributes,
        )
        from datadog_api_client_cloud_cost_management.v2.model.azure_uc_config_patch_request_type import (
            AzureUCConfigPatchRequestType,
        )

        return {
            "attributes": (AzureUCConfigPatchRequestAttributes,),
            "type": (AzureUCConfigPatchRequestType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(
        self_,
        type: AzureUCConfigPatchRequestType,
        attributes: Union[AzureUCConfigPatchRequestAttributes, UnsetType] = unset,
        **kwargs,
    ):
        """
        Azure config Patch data.

        :param attributes: Attributes for Azure config Patch Request.
        :type attributes: AzureUCConfigPatchRequestAttributes, optional

        :param type: Type of Azure config Patch Request.
        :type type: AzureUCConfigPatchRequestType
        """
        if attributes is not unset:
            kwargs["attributes"] = attributes
        super().__init__(kwargs)

        self_.type = type
