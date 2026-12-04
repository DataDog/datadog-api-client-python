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
    from datadog_api_client_rum.v2.model.rum_sdk_config_rum_update_attributes import RumSdkConfigRumUpdateAttributes


class RumSdkConfigUpdateAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_rum.v2.model.rum_sdk_config_rum_update_attributes import RumSdkConfigRumUpdateAttributes

        return {
            "rum": (RumSdkConfigRumUpdateAttributes,),
        }

    attribute_map = {
        "rum": "rum",
    }

    def __init__(self_, rum: RumSdkConfigRumUpdateAttributes, **kwargs):
        """
        Attributes of the RUM SDK configuration to update.

        :param rum: The RUM SDK settings to apply when updating a configuration.
        :type rum: RumSdkConfigRumUpdateAttributes
        """
        super().__init__(kwargs)

        self_.rum = rum
