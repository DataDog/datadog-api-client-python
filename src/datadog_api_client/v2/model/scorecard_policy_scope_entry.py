# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


class ScorecardPolicyScopeEntry(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "kind": (str,),
            "query": (str,),
        }

    attribute_map = {
        "kind": "kind",
        "query": "query",
    }

    def __init__(self_, kind: str, query: str, **kwargs):
        """
        The entities of one kind the scope selects.

        :param kind: The entity kind.
        :type kind: str

        :param query: An entity query that selects the entities of this kind. Use ``*:*`` for every entity of the kind.
        :type query: str
        """
        super().__init__(kwargs)

        self_.kind = kind
        self_.query = query
