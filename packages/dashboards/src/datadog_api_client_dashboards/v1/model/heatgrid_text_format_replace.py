# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelComposed,
    cached_property,
)


class HeatgridTextFormatReplace(ModelComposed):
    def __init__(self, **kwargs):
        """
        Replace all or part of a matching group label.

        :param type: Replace the entire matching group label.
        :type type: HeatgridTextFormatReplaceAllType

        :param _with: Replacement string.
        :type _with: str

        :param substring: Substring to replace.
        :type substring: str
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
        from datadog_api_client_dashboards.v1.model.heatgrid_text_format_replace_all import HeatgridTextFormatReplaceAll
        from datadog_api_client_dashboards.v1.model.heatgrid_text_format_replace_substring import (
            HeatgridTextFormatReplaceSubstring,
        )

        return {
            "oneOf": [
                HeatgridTextFormatReplaceAll,
                HeatgridTextFormatReplaceSubstring,
            ],
        }
