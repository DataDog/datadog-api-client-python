# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelComposed,
    cached_property,
)


class ListStreamRequest(ModelComposed):
    def __init__(self, **kwargs):
        """
        List Stream Request.

        :param columns: Columns to display.
        :type columns: [ListStreamColumn]

        :param query: Query union for event-list stream widget requests.
        :type query: ListStreamQuery

        :param response_format: Event list response format discriminator.
        :type response_format: ListStreamResponseFormat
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
        from datadog_api_client.v1_20270101.model.list_stream_widget_request import ListStreamWidgetRequest
        from datadog_api_client.v1_20270101.model.issue_stream_request import IssueStreamRequest

        return {
            "oneOf": [
                ListStreamWidgetRequest,
                IssueStreamRequest,
            ],
        }
