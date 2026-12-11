# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    none_type,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_delivery_performance.v2.model.dora_git_info_response import DORAGitInfoResponse


class DORADeploymentObjectAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_delivery_performance.v2.model.dora_git_info_response import DORAGitInfoResponse

        return {
            "custom_tags": ([str],),
            "env": (str,),
            "finished_at": (datetime,),
            "git": (DORAGitInfoResponse,),
            "service": (str,),
            "started_at": (datetime,),
            "team": (str,),
            "version": (str,),
        }

    attribute_map = {
        "custom_tags": "custom_tags",
        "env": "env",
        "finished_at": "finished_at",
        "git": "git",
        "service": "service",
        "started_at": "started_at",
        "team": "team",
        "version": "version",
    }

    def __init__(
        self_,
        service: str,
        started_at: datetime,
        custom_tags: Union[List[str], none_type, UnsetType] = unset,
        env: Union[str, UnsetType] = unset,
        finished_at: Union[datetime, UnsetType] = unset,
        git: Union[DORAGitInfoResponse, UnsetType] = unset,
        team: Union[str, UnsetType] = unset,
        version: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        The attributes of the deployment event.

        :param custom_tags: A list of user-defined tags. The tags must follow the ``key:value`` pattern. Up to 100 may be added per event.
        :type custom_tags: [str], none_type, optional

        :param env: Environment name to where the service was deployed.
        :type env: str, optional

        :param finished_at: The time when the deployment finished.
        :type finished_at: datetime, optional

        :param git: Git info returned by DORA Metrics events.
        :type git: DORAGitInfoResponse, optional

        :param service: Service name.
        :type service: str

        :param started_at: The time when the deployment started.
        :type started_at: datetime

        :param team: Name of the team owning the deployed service.
        :type team: str, optional

        :param version: Version to correlate with APM Deployment Tracking.
        :type version: str, optional
        """
        if custom_tags is not unset:
            kwargs["custom_tags"] = custom_tags
        if env is not unset:
            kwargs["env"] = env
        if finished_at is not unset:
            kwargs["finished_at"] = finished_at
        if git is not unset:
            kwargs["git"] = git
        if team is not unset:
            kwargs["team"] = team
        if version is not unset:
            kwargs["version"] = version
        super().__init__(kwargs)

        self_.service = service
        self_.started_at = started_at
