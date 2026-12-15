# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelComposed,
    cached_property,
)


class SpansGroupByMissing(ModelComposed):
    def __init__(self, **kwargs):
        """
        The value to use for spans that don't have the facet used to group by.
        Spans that lack the facet are left out of the results unless this is set.
        With several group-by entries, only spans that carry every facet without a ``missing`` value are counted,
        so a combined grouping can come back empty.
        """
        super().__init__(kwargs)

    @cached_property
    def _composed_schemas(_):
        # we need this here to make our import statements work
        # we must store _composed_schemas in here so the code is only run
        # when we invoke this method. If we kept this at the class
        # level we would get an error because the class level
        # code would be run when this module is imported, and these composed
        # classes don't exist yet because their module has not finished
        # loading
        return {
            "oneOf": [
                str,
                float,
            ],
        }
