# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    none_type,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.muted_indicator_scope import MutedIndicatorScope


class MutedIndicatorAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.muted_indicator_scope import MutedIndicatorScope

        return {
            "author": (str, none_type),
            "indicator": (str,),
            "indicator_type": (str,),
            "muted_at": (str, none_type),
            "reason": (str, none_type),
            "scope": (MutedIndicatorScope,),
            "source": (str, none_type),
        }

    attribute_map = {
        "author": "author",
        "indicator": "indicator",
        "indicator_type": "indicator_type",
        "muted_at": "muted_at",
        "reason": "reason",
        "scope": "scope",
        "source": "source",
    }

    def __init__(
        self_,
        author: Union[str, none_type],
        indicator: str,
        indicator_type: str,
        muted_at: Union[str, none_type],
        reason: Union[str, none_type],
        scope: MutedIndicatorScope,
        source: Union[str, none_type],
        **kwargs,
    ):
        """
        Attributes of a muted indicator.

        :param author: The user who muted the indicator. Null for globally muted indicators.
        :type author: str, none_type

        :param indicator: The indicator value.
        :type indicator: str

        :param indicator_type: The indicator type, such as ``ip_address`` , ``domain`` , or ``sha256``.
        :type indicator_type: str

        :param muted_at: When the organization muted the indicator. Null for globally muted indicators.
        :type muted_at: str, none_type

        :param reason: Why the indicator is muted.
        :type reason: str, none_type

        :param scope: Where the indicator is muted: ``global`` for the Datadog known-good list, ``org`` for
            indicators muted by the organization, or ``all`` when both apply. To filter for ``all``
            rows, query ``scope:global AND scope:org``.
        :type scope: MutedIndicatorScope

        :param source: The known-good source for globally muted indicators. Null for indicators muted only by the organization.
        :type source: str, none_type
        """
        super().__init__(kwargs)

        self_.author = author
        self_.indicator = indicator
        self_.indicator_type = indicator_type
        self_.muted_at = muted_at
        self_.reason = reason
        self_.scope = scope
        self_.source = source
