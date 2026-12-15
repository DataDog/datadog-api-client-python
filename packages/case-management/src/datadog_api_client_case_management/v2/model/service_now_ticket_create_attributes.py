# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
    UUID,
)


class ServiceNowTicketCreateAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "assignment_group": (str,),
            "instance_name": (str,),
            "template_id": (UUID,),
        }

    attribute_map = {
        "assignment_group": "assignment_group",
        "instance_name": "instance_name",
        "template_id": "template_id",
    }

    def __init__(
        self_,
        assignment_group: Union[str, UnsetType] = unset,
        instance_name: Union[str, UnsetType] = unset,
        template_id: Union[UUID, UnsetType] = unset,
        **kwargs,
    ):
        """
        ServiceNow ticket creation attributes. Either set ``template_id`` , or set ``instance_name``.

        :param assignment_group: ServiceNow assignment group. Ignored when ``template_id`` is set.
        :type assignment_group: str, optional

        :param instance_name: ServiceNow instance name. Required unless ``template_id`` is set. Ignored when ``template_id`` is set.
        :type instance_name: str, optional

        :param template_id: ID of the ServiceNow integration template to create the ticket from. The template supplies the instance, the assignment group, and the impact and urgency mapped from the case priority. It must be a ServiceNow template for cases, and the work item must be a case that doesn't already sync with another ticket.
        :type template_id: UUID, optional
        """
        if assignment_group is not unset:
            kwargs["assignment_group"] = assignment_group
        if instance_name is not unset:
            kwargs["instance_name"] = instance_name
        if template_id is not unset:
            kwargs["template_id"] = template_id
        super().__init__(kwargs)
