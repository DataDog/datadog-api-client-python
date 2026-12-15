# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelComposed,
    cached_property,
)


class IncidentNotificationRuleIncludedItems(ModelComposed):
    def __init__(self, **kwargs):
        """
        Objects related to a notification rule.

        :param attributes: Attributes of user object returned by the API.
        :type attributes: UserAttributes, optional

        :param id: ID of the user.
        :type id: str, optional

        :param relationships: Relationships of the user object returned by the API.
        :type relationships: UserResponseRelationships, optional

        :param type: Users resource type.
        :type type: UsersType, optional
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
        from datadog_api_client_incident_response.v2.model.user import User
        from datadog_api_client_incident_response.v2.model.incident_type_object import IncidentTypeObject
        from datadog_api_client_incident_response.v2.model.incident_notification_template_object import (
            IncidentNotificationTemplateObject,
        )

        return {
            "oneOf": [
                User,
                IncidentTypeObject,
                IncidentNotificationTemplateObject,
            ],
        }
