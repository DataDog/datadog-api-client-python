# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


class ObservabilityPipelineDatadogMetricsDestinationRoute(ModelNormal):
    validations = {
        "api_key_key": {},
        "name": {
            "max_length": 128,
        },
    }

    @cached_property
    def openapi_types(_):
        return {
            "api_key_key": (str,),
            "include": (str,),
            "name": (str,),
            "route_id": (str,),
            "site": (str,),
        }

    attribute_map = {
        "api_key_key": "api_key_key",
        "include": "include",
        "name": "name",
        "route_id": "route_id",
        "site": "site",
    }

    def __init__(
        self_, api_key_key: str, include: str, route_id: str, site: str, name: Union[str, UnsetType] = unset, **kwargs
    ):
        """
        Defines how the ``datadog_metrics`` destination routes matching metrics to a Datadog
        organization using a specific API key.

        :param api_key_key: Name of the environment variable or secret that stores the Datadog API key used by this route.
        :type api_key_key: str

        :param include: A Datadog metrics search query on metric name and tags that determines which
            metrics are forwarded using this route. Query the ``name`` and ``tags`` fields, for
            example ``name:checkout.*`` or ``tags:(env\:prod)``. A bare tag query such as ``env:prod``
            matches no metrics. This destination can also receive metrics from a Generate
            Metrics processor in ``logs`` and ``traces`` pipelines. The query uses metrics search
            syntax there too, even in a ``logs`` pipeline that uses the legacy search syntax.
        :type include: str

        :param name: A human-readable name for this route.
        :type name: str, optional

        :param route_id: Unique identifier for this route. It must be unique across the pipeline,
            including other component IDs and route IDs.
        :type route_id: str

        :param site: Datadog site key where matching metrics are sent, for example ``us1`` or ``eu``
            (case-insensitive). See `Datadog Sites <https://docs.datadoghq.com/getting_started/site/>`_.
        :type site: str
        """
        if name is not unset:
            kwargs["name"] = name
        super().__init__(kwargs)

        self_.api_key_key = api_key_key
        self_.include = include
        self_.route_id = route_id
        self_.site = site
