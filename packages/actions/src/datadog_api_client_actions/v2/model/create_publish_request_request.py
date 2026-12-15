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
    from datadog_api_client_actions.v2.model.create_publish_request_request_data import CreatePublishRequestRequestData


class CreatePublishRequestRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_actions.v2.model.create_publish_request_request_data import (
            CreatePublishRequestRequestData,
        )

        return {
            "data": (CreatePublishRequestRequestData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: Union[CreatePublishRequestRequestData, UnsetType] = unset, **kwargs):
        """
        A request to ask for approval to publish an app whose protection level is ``approval_required``.

        :param data: Data for creating a publish request.
        :type data: CreatePublishRequestRequestData, optional
        """
        if data is not unset:
            kwargs["data"] = data
        super().__init__(kwargs)
