# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


class SteerInvestigationResponseDataAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "status": (str,),
            "steer_request_uuid": (str,),
        }

    attribute_map = {
        "status": "status",
        "steer_request_uuid": "steer_request_uuid",
    }

    def __init__(self_, status: str, steer_request_uuid: str, **kwargs):
        """
        Attributes for the steer investigation response.

        :param status: The processing status of the steering message when it was accepted.
        :type status: str

        :param steer_request_uuid: The unique identifier of the steering message.
        :type steer_request_uuid: str
        """
        super().__init__(kwargs)

        self_.status = status
        self_.steer_request_uuid = steer_request_uuid
