# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    none_type,
)


class SecurityAgentSituationalKnowledgeSource(ModelNormal):
    _nullable = True

    @cached_property
    def openapi_types(_):
        return {
            "label": (str, none_type),
            "observed_at": (datetime, none_type),
            "platform_type": (str,),
            "url": (str, none_type),
        }

    attribute_map = {
        "label": "label",
        "observed_at": "observed_at",
        "platform_type": "platform_type",
        "url": "url",
    }

    def __init__(
        self_,
        label: Union[str, none_type],
        observed_at: Union[datetime, none_type],
        platform_type: str,
        url: Union[str, none_type],
        **kwargs,
    ):
        """
        Read-only. Where an entry Bits Security Analyst learned came from. ``null`` for entries saved by users and when
        the source cannot be resolved.

        :param label: The name of the source item.
        :type label: str, none_type

        :param observed_at: When the source item was closed.
        :type observed_at: datetime, none_type

        :param platform_type: The platform the entry was learned from. New values can appear without notice.
        :type platform_type: str

        :param url: A relative link to the source item in Datadog.
        :type url: str, none_type
        """
        super().__init__(kwargs)

        self_.label = label
        self_.observed_at = observed_at
        self_.platform_type = platform_type
        self_.url = url
