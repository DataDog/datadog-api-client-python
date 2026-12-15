# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


class IntegrationServiceNow(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "template_id": (str,),
        }

    attribute_map = {
        "template_id": "template_id",
    }

    def __init__(self_, template_id: Union[str, UnsetType] = unset, **kwargs):
        """
        ServiceNow integration settings.

        :param template_id: Identifier of the ServiceNow integration template pinned to this project as its default destination. Set to an empty string on update to clear the pin.
        :type template_id: str, optional
        """
        if template_id is not unset:
            kwargs["template_id"] = template_id
        super().__init__(kwargs)
