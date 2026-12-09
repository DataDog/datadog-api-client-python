# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    none_type,
    unset,
    UnsetType,
)


class SecurityAgentKnowledgeProvenance(ModelNormal):
    _nullable = True

    @cached_property
    def openapi_types(_):
        return {
            "case_key": (str, none_type),
            "case_path": (str, none_type),
            "source_id": (str, none_type),
            "source_type": (str,),
        }

    attribute_map = {
        "case_key": "case_key",
        "case_path": "case_path",
        "source_id": "source_id",
        "source_type": "source_type",
    }

    def __init__(
        self_,
        source_type: str,
        case_key: Union[str, none_type, UnsetType] = unset,
        case_path: Union[str, none_type, UnsetType] = unset,
        source_id: Union[str, none_type, UnsetType] = unset,
        **kwargs,
    ):
        """
        Read-only provenance information for a learned situational knowledge entry, or ``null`` for manually authored entries.

        :param case_key: Human-readable key or label of the originating case, if applicable.
        :type case_key: str, none_type, optional

        :param case_path: Relative Datadog URL path to the originating case, if applicable.
        :type case_path: str, none_type, optional

        :param source_id: Identifier of the learning run or source item, if available.
        :type source_id: str, none_type, optional

        :param source_type: Origin of the learned entry. Always ``analyst_learning``.
        :type source_type: str
        """
        if case_key is not unset:
            kwargs["case_key"] = case_key
        if case_path is not unset:
            kwargs["case_path"] = case_path
        if source_id is not unset:
            kwargs["source_id"] = source_id
        super().__init__(kwargs)

        self_.source_type = source_type
