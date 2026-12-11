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
    from datadog_api_client_actions.v2.model.update_app_version_name_request_data_attributes import (
        UpdateAppVersionNameRequestDataAttributes,
    )
    from datadog_api_client_actions.v2.model.app_version_name_type import AppVersionNameType


class UpdateAppVersionNameRequestData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_actions.v2.model.update_app_version_name_request_data_attributes import (
            UpdateAppVersionNameRequestDataAttributes,
        )
        from datadog_api_client_actions.v2.model.app_version_name_type import AppVersionNameType

        return {
            "attributes": (UpdateAppVersionNameRequestDataAttributes,),
            "type": (AppVersionNameType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: Union[UpdateAppVersionNameRequestDataAttributes, UnsetType] = unset,
        type: Union[AppVersionNameType, UnsetType] = unset,
        **kwargs,
    ):
        """
        Data for naming a specific app version.

        :param attributes: Attributes for naming a specific app version.
        :type attributes: UpdateAppVersionNameRequestDataAttributes, optional

        :param type: The version-name resource type.
        :type type: AppVersionNameType, optional
        """
        if attributes is not unset:
            kwargs["attributes"] = attributes
        if type is not unset:
            kwargs["type"] = type
        super().__init__(kwargs)
