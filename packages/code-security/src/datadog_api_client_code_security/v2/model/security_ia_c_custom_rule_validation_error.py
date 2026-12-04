# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


class SecurityIaCCustomRuleValidationError(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "code": (str,),
            "end_column": (int,),
            "end_line": (int,),
            "message": (str,),
            "start_column": (int,),
            "start_line": (int,),
        }

    attribute_map = {
        "code": "code",
        "end_column": "end_column",
        "end_line": "end_line",
        "message": "message",
        "start_column": "start_column",
        "start_line": "start_line",
    }

    def __init__(
        self_, code: str, end_column: int, end_line: int, message: str, start_column: int, start_line: int, **kwargs
    ):
        """
        An error that the Rego compiler or the scanner reports.

        :param code: The error code, for example ``rego_parse_error`` , ``rego_runtime_error`` , or ``scanner_timeout`` when the scanner doesn't finish within 30 seconds.
        :type code: str

        :param end_column: The column where the error ends, starting at ``1``. ``0`` when the position is unknown.
        :type end_column: int

        :param end_line: The line where the error ends, starting at ``1``. ``0`` when the position is unknown.
        :type end_line: int

        :param message: The error message.
        :type message: str

        :param start_column: The column where the error starts, starting at ``1``. ``0`` when the position is unknown.
        :type start_column: int

        :param start_line: The line where the error starts, starting at ``1``. ``0`` when the position is unknown.
        :type start_line: int
        """
        super().__init__(kwargs)

        self_.code = code
        self_.end_column = end_column
        self_.end_line = end_line
        self_.message = message
        self_.start_column = start_column
        self_.start_line = start_line
