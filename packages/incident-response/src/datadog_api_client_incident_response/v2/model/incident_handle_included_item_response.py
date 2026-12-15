# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelComposed,
    cached_property,
)


class IncidentHandleIncludedItemResponse(ModelComposed):
    def __init__(self, **kwargs):
        """
        A single included resource item in an incident handle response, which can be a user or an incident type.

        :param attributes: Attributes of user object returned by the API.
        :type attributes: IncidentUserAttributes, optional

        :param id: ID of the user.
        :type id: str, optional

        :param type: Users resource type.
        :type type: UsersType, optional

        :param relationships: The incident type's resource relationships.
        :type relationships: IncidentTypeRelationships, optional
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
        from datadog_api_client_incident_response.v2.model.incident_user_data import IncidentUserData
        from datadog_api_client_incident_response.v2.model.incident_type_object import IncidentTypeObject

        return {
            "oneOf": [
                IncidentUserData,
                IncidentTypeObject,
            ],
        }
