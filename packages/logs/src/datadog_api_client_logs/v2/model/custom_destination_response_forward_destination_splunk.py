# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    none_type,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_logs.v2.model.custom_destination_response_forward_destination_splunk_type import (
        CustomDestinationResponseForwardDestinationSplunkType,
    )


class CustomDestinationResponseForwardDestinationSplunk(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_logs.v2.model.custom_destination_response_forward_destination_splunk_type import (
            CustomDestinationResponseForwardDestinationSplunkType,
        )

        return {
            "endpoint": (str,),
            "sourcetype": (str, none_type),
            "type": (CustomDestinationResponseForwardDestinationSplunkType,),
        }

    attribute_map = {
        "endpoint": "endpoint",
        "sourcetype": "sourcetype",
        "type": "type",
    }

    def __init__(
        self_,
        endpoint: str,
        type: CustomDestinationResponseForwardDestinationSplunkType,
        sourcetype: Union[str, none_type, UnsetType] = unset,
        **kwargs,
    ):
        """
        The Splunk HTTP Event Collector (HEC) destination.

        :param endpoint: The destination for which logs will be forwarded to.
            Must have HTTPS scheme and forwarding back to Datadog is not allowed.
        :type endpoint: str

        :param sourcetype: The Splunk sourcetype for the events sent to this Splunk destination.

            If the field is absent from the request and no sourcetype has been previously set on this destination, the default sourcetype ``_json`` is used.
            On update, if the field is absent from the request but a sourcetype was previously set, the previous value is kept.
            If set to ``null`` , the sourcetype field is omitted from the forwarded event entirely.
            Otherwise, the provided string value is used as the sourcetype.
        :type sourcetype: str, none_type, optional

        :param type: Type of the Splunk HTTP Event Collector (HEC) destination.
        :type type: CustomDestinationResponseForwardDestinationSplunkType
        """
        if sourcetype is not unset:
            kwargs["sourcetype"] = sourcetype
        super().__init__(kwargs)

        self_.endpoint = endpoint
        self_.type = type
