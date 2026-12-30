# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


class LLMObsCustomPricingCatalogMeta(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "after": (str,),
        }

    attribute_map = {
        "after": "after",
    }

    def __init__(self_, after: str, **kwargs):
        """
        Pagination metadata of a catalog search.

        :param after: Cursor for the next page. Pass it as ``page[cursor]`` to get the next page.
            Empty on the last page.
        :type after: str
        """
        super().__init__(kwargs)

        self_.after = after
