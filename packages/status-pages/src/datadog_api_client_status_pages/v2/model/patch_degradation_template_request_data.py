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
    from datadog_api_client_status_pages.v2.model.patch_degradation_template_request_data_attributes import (
        PatchDegradationTemplateRequestDataAttributes,
    )
    from datadog_api_client_status_pages.v2.model.patch_degradation_template_request_data_type import (
        PatchDegradationTemplateRequestDataType,
    )


class PatchDegradationTemplateRequestData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_status_pages.v2.model.patch_degradation_template_request_data_attributes import (
            PatchDegradationTemplateRequestDataAttributes,
        )
        from datadog_api_client_status_pages.v2.model.patch_degradation_template_request_data_type import (
            PatchDegradationTemplateRequestDataType,
        )

        return {
            "attributes": (PatchDegradationTemplateRequestDataAttributes,),
            "id": (str,),
            "type": (PatchDegradationTemplateRequestDataType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        id: str,
        type: PatchDegradationTemplateRequestDataType,
        attributes: Union[PatchDegradationTemplateRequestDataAttributes, UnsetType] = unset,
        **kwargs,
    ):
        """
        The data object for updating a degradation template.

        :param attributes: The supported attributes for updating a degradation template.
        :type attributes: PatchDegradationTemplateRequestDataAttributes, optional

        :param id: The ID of the degradation template.
        :type id: str

        :param type: Degradation templates resource type.
        :type type: PatchDegradationTemplateRequestDataType
        """
        if attributes is not unset:
            kwargs["attributes"] = attributes
        super().__init__(kwargs)

        self_.id = id
        self_.type = type
