# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_cloud_security.v2.model.aws_on_demand_data import AwsOnDemandData


class AwsOnDemandListResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_cloud_security.v2.model.aws_on_demand_data import AwsOnDemandData

        return {
            "data": ([AwsOnDemandData],),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: Union[List[AwsOnDemandData], UnsetType] = unset, **kwargs):
        """
        Response object that includes a list of AWS on demand tasks.

        :param data: A list of on demand tasks.
        :type data: [AwsOnDemandData], optional
        """
        if data is not unset:
            kwargs["data"] = data
        super().__init__(kwargs)
