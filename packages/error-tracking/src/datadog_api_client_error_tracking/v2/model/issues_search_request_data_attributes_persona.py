# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class IssuesSearchRequestDataAttributesPersona(ModelSimple):
    """
    Type of application to search errors from: `BROWSER`, `MOBILE`, `BACKEND`, `AGENT` for Agent Observability,
        or `ALL`. Unlike `track`, `persona` also matches errors sent directly to Error Tracking.
        Specify `track` or `persona`. If you specify both, the search uses `track`.

    :param value: Must be one of ["ALL", "BROWSER", "MOBILE", "BACKEND", "AGENT"].
    :type value: str
    """

    allowed_values = {
        "ALL",
        "BROWSER",
        "MOBILE",
        "BACKEND",
        "AGENT",
    }
    ALL: ClassVar["IssuesSearchRequestDataAttributesPersona"]
    BROWSER: ClassVar["IssuesSearchRequestDataAttributesPersona"]
    MOBILE: ClassVar["IssuesSearchRequestDataAttributesPersona"]
    BACKEND: ClassVar["IssuesSearchRequestDataAttributesPersona"]
    AGENT: ClassVar["IssuesSearchRequestDataAttributesPersona"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


IssuesSearchRequestDataAttributesPersona.ALL = IssuesSearchRequestDataAttributesPersona("ALL")
IssuesSearchRequestDataAttributesPersona.BROWSER = IssuesSearchRequestDataAttributesPersona("BROWSER")
IssuesSearchRequestDataAttributesPersona.MOBILE = IssuesSearchRequestDataAttributesPersona("MOBILE")
IssuesSearchRequestDataAttributesPersona.BACKEND = IssuesSearchRequestDataAttributesPersona("BACKEND")
IssuesSearchRequestDataAttributesPersona.AGENT = IssuesSearchRequestDataAttributesPersona("AGENT")
