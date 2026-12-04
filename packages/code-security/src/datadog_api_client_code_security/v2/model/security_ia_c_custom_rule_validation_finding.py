# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


class SecurityIaCCustomRuleValidationFinding(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "end_line": (int,),
            "resource_name": (str,),
            "resource_type": (str,),
            "search_key": (str,),
            "start_line": (int,),
        }

    attribute_map = {
        "end_line": "end_line",
        "resource_name": "resource_name",
        "resource_type": "resource_type",
        "search_key": "search_key",
        "start_line": "start_line",
    }

    def __init__(
        self_, end_line: int, resource_name: str, resource_type: str, search_key: str, start_line: int, **kwargs
    ):
        """
        A resource of the sample file that the rule detects.

        :param end_line: The last line of the finding in ``sample_file`` , starting at ``1``.
        :type end_line: int

        :param resource_name: The name of the detected resource, as the rule reports it.
        :type resource_name: str

        :param resource_type: The type of the detected resource, as the rule reports it.
        :type resource_type: str

        :param search_key: The search key that the rule reports, which locates the detected value in ``sample_file``.
        :type search_key: str

        :param start_line: The first line of the finding in ``sample_file`` , starting at ``1``.
        :type start_line: int
        """
        super().__init__(kwargs)

        self_.end_line = end_line
        self_.resource_name = resource_name
        self_.resource_type = resource_type
        self_.search_key = search_key
        self_.start_line = start_line
