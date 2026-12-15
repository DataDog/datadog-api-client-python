# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelComposed,
    cached_property,
)


class DegradationUpdateIncluded(ModelComposed):
    def __init__(self, **kwargs):
        """
        Resources included in a degradation update response.

        :param attributes: Attributes of the Datadog user.
        :type attributes: StatusPagesUserAttributes, optional

        :param id: The ID of the Datadog user.
        :type id: UUID, optional

        :param type: Users resource type.
        :type type: StatusPagesUserType

        :param data: The data object for a degradation.
        :type data: DegradationData, optional

        :param included: The included related resources of a degradation. Client must explicitly request these resources by name in the `include` query parameter.
        :type included: [DegradationIncluded], optional

        :param relationships: The relationships of a status page.
        :type relationships: StatusPageAsIncludedRelationships, optional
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
        from datadog_api_client_status_pages.v2.model.status_pages_user import StatusPagesUser
        from datadog_api_client_status_pages.v2.model.degradation import Degradation
        from datadog_api_client_status_pages.v2.model.status_page_as_included import StatusPageAsIncluded

        return {
            "oneOf": [
                StatusPagesUser,
                Degradation,
                StatusPageAsIncluded,
            ],
        }
