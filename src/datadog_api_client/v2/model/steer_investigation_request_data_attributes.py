# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


class SteerInvestigationRequestDataAttributes(ModelNormal):
    validations = {
        "message": {
            "max_length": 4096,
            "min_length": 1,
        },
    }

    @cached_property
    def openapi_types(_):
        return {
            "message": (str,),
        }

    attribute_map = {
        "message": "message",
    }

    def __init__(self_, message: str, **kwargs):
        """
        Attributes for the steer investigation request.

        :param message: The guidance to give the running investigation, such as a service, hypothesis, or time range to focus on, up to 4,096 characters.
        :type message: str
        """
        super().__init__(kwargs)

        self_.message = message
