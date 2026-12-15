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
    from datadog_api_client_cloud_security.v2.model.aws_on_demand_create_data import AwsOnDemandCreateData


class AwsOnDemandCreateRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_cloud_security.v2.model.aws_on_demand_create_data import AwsOnDemandCreateData

        return {
            "data": (AwsOnDemandCreateData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: AwsOnDemandCreateData, **kwargs):
        """
        Request object that includes the on demand task to submit.

        :param data: Object for a single AWS on demand task.
        :type data: AwsOnDemandCreateData
        """
        super().__init__(kwargs)

        self_.data = data
