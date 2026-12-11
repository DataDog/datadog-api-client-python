# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelComposed,
    cached_property,
)


class FeatureFlagForbiddenResponse(ModelComposed):
    def __init__(self, **kwargs):
        """
        A permission error. A request that fails the route permission check returns error messages. A request that fails a feature flag permission check in the service returns JSON:API error objects.

        :param errors: The authorization error messages.
        :type errors: [str]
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
        from datadog_api_client_feature_flags.v2.model.feature_flag_api_error_response import (
            FeatureFlagAPIErrorResponse,
        )
        from datadog_api_client_feature_flags.v2.model.feature_flag_jsonapi_error_response import (
            FeatureFlagJSONAPIErrorResponse,
        )

        return {
            "oneOf": [
                FeatureFlagAPIErrorResponse,
                FeatureFlagJSONAPIErrorResponse,
            ],
        }
