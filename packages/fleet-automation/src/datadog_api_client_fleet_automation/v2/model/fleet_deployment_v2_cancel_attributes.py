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


class FleetDeploymentV2CancelAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "message": (str,),
            "status": (str,),
        }

    attribute_map = {
        "message": "message",
        "status": "status",
    }

    def __init__(self_, message: Union[str, UnsetType] = unset, status: Union[str, UnsetType] = unset, **kwargs):
        """
        Attributes of a deployment cancellation response.

        :param message: Human-readable message describing the outcome of the cancellation request.
        :type message: str, optional

        :param status: Status of the deployment after the cancellation request.
        :type status: str, optional
        """
        if message is not unset:
            kwargs["message"] = message
        if status is not unset:
            kwargs["status"] = status
        super().__init__(kwargs)
