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
    from datadog_api_client_actions.v2.model.worklflow_cancel_instance_response_data import (
        WorklflowCancelInstanceResponseData,
    )


class WorklflowCancelInstanceResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_actions.v2.model.worklflow_cancel_instance_response_data import (
            WorklflowCancelInstanceResponseData,
        )

        return {
            "data": (WorklflowCancelInstanceResponseData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: Union[WorklflowCancelInstanceResponseData, UnsetType] = unset, **kwargs):
        """
        Information about the canceled instance.

        :param data: Data about the canceled instance.
        :type data: WorklflowCancelInstanceResponseData, optional
        """
        if data is not unset:
            kwargs["data"] = data
        super().__init__(kwargs)
