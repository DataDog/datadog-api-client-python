# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


class SecurityIaCCustomRulePublishAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "is_published": (bool,),
        }

    attribute_map = {
        "is_published": "is_published",
    }

    def __init__(self_, is_published: bool, **kwargs):
        """
        The publication state to set.

        :param is_published: ``true`` to publish the rule, so that scans run it.
            ``false`` to unpublish it, so that scans skip it.
        :type is_published: bool
        """
        super().__init__(kwargs)

        self_.is_published = is_published
