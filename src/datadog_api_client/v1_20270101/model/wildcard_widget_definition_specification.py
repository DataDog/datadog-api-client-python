# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Any, Dict, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    date,
    datetime,
    none_type,
    unset,
    UnsetType,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client.v1_20270101.model.wildcard_specification_type import WildcardSpecificationType


class WildcardWidgetDefinitionSpecification(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.wildcard_specification_type import WildcardSpecificationType

        return {
            "contents": (
                {
                    str: (
                        bool,
                        date,
                        datetime,
                        dict,
                        float,
                        int,
                        list,
                        str,
                        UUID,
                        none_type,
                    )
                },
            ),
            "type": (WildcardSpecificationType,),
            "version": (str,),
        }

    attribute_map = {
        "contents": "contents",
        "type": "type",
        "version": "version",
    }

    def __init__(
        self_,
        contents: Dict[str, Any],
        type: WildcardSpecificationType,
        version: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Wildcard Widget Definition Specification.

        :param contents: Vega or Vega-Lite specification JSON object.
        :type contents: {str: (bool, date, datetime, dict, float, int, list, str, UUID, none_type,)}

        :param type: Specification format for a Wildcard widget ( ``vega`` or ``vega-lite`` ).

            * ``vega-lite`` is concise and recommended for most visualizations.
            * ``vega`` provides lower-level grammar control.
        :type type: WildcardSpecificationType

        :param version: Version.
        :type version: str, optional
        """
        if version is not unset:
            kwargs["version"] = version
        super().__init__(kwargs)

        self_.contents = contents
        self_.type = type
