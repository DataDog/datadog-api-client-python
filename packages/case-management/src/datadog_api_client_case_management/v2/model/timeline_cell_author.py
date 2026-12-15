# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelComposed,
    cached_property,
)


class TimelineCellAuthor(ModelComposed):
    def __init__(self, **kwargs):
        """
        The author of the timeline cell. Currently only user authors are supported.

        :param content: Profile information for the user who authored the timeline cell.
        :type content: TimelineCellAuthorUserContent, optional

        :param type: The type of timeline cell author. Currently only `USER` is supported.
        :type type: TimelineCellAuthorUserType, optional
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
        from datadog_api_client_case_management.v2.model.timeline_cell_author_user import TimelineCellAuthorUser

        return {
            "oneOf": [
                TimelineCellAuthorUser,
            ],
        }
