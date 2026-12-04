# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Any, Dict

from datadog_api_client_core.api_client import ApiClient, Endpoint as _Endpoint, package_user_agent
from datadog_api_client_core.configuration import Configuration
from datadog_api_client_account_management.v2.model.customer_org_disable_response import CustomerOrgDisableResponse
from datadog_api_client_account_management.v2.model.customer_org_disable_request import CustomerOrgDisableRequest
from datadog_api_client_account_management.version import __version__

_USER_AGENT = package_user_agent("account-management", __version__)


class CustomerOrgApi:
    """
    Programmatic management of a customer's Datadog organization. Use this API to perform
    self-service organization lifecycle actions such as disabling the authenticated org.
    """

    def __init__(self, api_client=None):
        if api_client is None:
            api_client = ApiClient(Configuration())
        self.api_client = api_client

        self._disable_customer_org_endpoint = _Endpoint(
            settings={
                "response_type": (CustomerOrgDisableResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/org/disable",
                "operation_id": "disable_customer_org",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (CustomerOrgDisableRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

    def disable_customer_org(
        self,
        body: CustomerOrgDisableRequest,
    ) -> CustomerOrgDisableResponse:
        """Disable the authenticated customer organization.

        Disable the Datadog organization associated with the authenticated user or API key.
        The request body uses JSON:API format. If ``org_uuid`` is supplied, it must match
        the authenticated org or the request is rejected. Successful calls disable the org
        and return the resulting state from the downstream service. Requires the
        ``org_management`` permission.

        **Limitations** :

        * **Organization age** : Only organizations created within the last 10 days can be disabled
          through this endpoint. This restriction is a safeguard against accidentally disabling
          long-running organizations. Attempting to disable an older organization returns a ``403 Forbidden``.
        * **Feature flag** : The feature flag ``org_disable_self_service_enabled`` must be enabled for the
          target organization or one of its ancestor organizations. Contact
          `Datadog support <https://docs.datadoghq.com/help/>`_ to enable this for your organization.
          Requests for organizations without this flag return a ``403 Forbidden``.
        * **Already-disabled organizations** : If the target organization is already disabled, the request
          returns a ``409 Conflict``.

        :type body: CustomerOrgDisableRequest
        :rtype: CustomerOrgDisableResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._disable_customer_org_endpoint.call_with_http_info(**kwargs)
