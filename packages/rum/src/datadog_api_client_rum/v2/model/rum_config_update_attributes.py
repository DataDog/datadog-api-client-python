# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


class RumConfigUpdateAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "enforced_application_tags": (bool,),
        }

    attribute_map = {
        "enforced_application_tags": "enforced_application_tags",
    }

    def __init__(self_, enforced_application_tags: bool, **kwargs):
        """
        Attributes of the RUM configuration to update.

        :param enforced_application_tags: Whether application tags are enforced for the RUM applications in the organization.
        :type enforced_application_tags: bool
        """
        super().__init__(kwargs)

        self_.enforced_application_tags = enforced_application_tags
