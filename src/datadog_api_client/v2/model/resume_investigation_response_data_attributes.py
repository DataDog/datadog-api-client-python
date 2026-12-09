# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


class ResumeInvestigationResponseDataAttributes(ModelNormal):
    validations = {
        "attempt_number": {
            "inclusive_maximum": 2147483647,
        },
    }

    @cached_property
    def openapi_types(_):
        return {
            "attempt_number": (int,),
            "job_id": (str,),
            "steer_request_uuid": (str,),
        }

    attribute_map = {
        "attempt_number": "attempt_number",
        "job_id": "job_id",
        "steer_request_uuid": "steer_request_uuid",
    }

    def __init__(self_, attempt_number: int, job_id: str, steer_request_uuid: str, **kwargs):
        """
        Attributes for the resume investigation response.

        :param attempt_number: The number of the resumed attempt. The original run is attempt ``0`` , and resumed attempts are numbered from ``1``.
        :type attempt_number: int

        :param job_id: The identifier of the job that runs the resumed attempt.
        :type job_id: str

        :param steer_request_uuid: The unique identifier of the follow-up message that starts the resumed attempt.
        :type steer_request_uuid: str
        """
        super().__init__(kwargs)

        self_.attempt_number = attempt_number
        self_.job_id = job_id
        self_.steer_request_uuid = steer_request_uuid
