# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    none_type,
    unset,
    UnsetType,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.jira_account_external_user_account import JiraAccountExternalUserAccount
    from datadog_api_client.v2.model.jira_account_status import JiraAccountStatus


class JiraAccountAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.jira_account_external_user_account import JiraAccountExternalUserAccount
        from datadog_api_client.v2.model.jira_account_status import JiraAccountStatus

        return {
            "atlassian_oauth_account_id": (UUID,),
            "cloud_id": (UUID,),
            "consumer_key": (str, none_type),
            "external_user_account": (JiraAccountExternalUserAccount,),
            "installed_at": (datetime,),
            "instance_url": (str,),
            "last_webhook_timestamp": (datetime,),
            "status": (JiraAccountStatus,),
            "status_message": (str,),
        }

    attribute_map = {
        "atlassian_oauth_account_id": "atlassian_oauth_account_id",
        "cloud_id": "cloud_id",
        "consumer_key": "consumer_key",
        "external_user_account": "external_user_account",
        "installed_at": "installed_at",
        "instance_url": "instance_url",
        "last_webhook_timestamp": "last_webhook_timestamp",
        "status": "status",
        "status_message": "status_message",
    }

    def __init__(
        self_,
        consumer_key: Union[str, none_type],
        instance_url: str,
        atlassian_oauth_account_id: Union[UUID, UnsetType] = unset,
        cloud_id: Union[UUID, UnsetType] = unset,
        external_user_account: Union[JiraAccountExternalUserAccount, UnsetType] = unset,
        installed_at: Union[datetime, UnsetType] = unset,
        last_webhook_timestamp: Union[datetime, UnsetType] = unset,
        status: Union[JiraAccountStatus, UnsetType] = unset,
        status_message: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes of a Jira account

        :param atlassian_oauth_account_id: The ID of the Atlassian OAuth 2.0 account linked to this Jira account. Only present for accounts connected with OAuth 2.0.
        :type atlassian_oauth_account_id: UUID, optional

        :param cloud_id: The Atlassian cloud ID of the Jira site. Only present for accounts connected with OAuth 2.0.
        :type cloud_id: UUID, optional

        :param consumer_key: The consumer key for the Jira account. Null for accounts connected with OAuth 2.0.
        :type consumer_key: str, none_type

        :param external_user_account: The Atlassian user that authorized the OAuth 2.0 connection. Only present for accounts connected with OAuth 2.0.
        :type external_user_account: JiraAccountExternalUserAccount, optional

        :param installed_at: Timestamp when the OAuth 2.0 connection was installed. Only present for accounts connected with OAuth 2.0.
        :type installed_at: datetime, optional

        :param instance_url: The URL of the Jira instance
        :type instance_url: str

        :param last_webhook_timestamp: Timestamp of the last webhook received
        :type last_webhook_timestamp: datetime, optional

        :param status: Status of the OAuth 2.0 connection for a Jira account. Only present for accounts connected with OAuth 2.0.
        :type status: JiraAccountStatus, optional

        :param status_message: Details about the status of the OAuth 2.0 connection, such as the reason for an error.
        :type status_message: str, optional
        """
        if atlassian_oauth_account_id is not unset:
            kwargs["atlassian_oauth_account_id"] = atlassian_oauth_account_id
        if cloud_id is not unset:
            kwargs["cloud_id"] = cloud_id
        if external_user_account is not unset:
            kwargs["external_user_account"] = external_user_account
        if installed_at is not unset:
            kwargs["installed_at"] = installed_at
        if last_webhook_timestamp is not unset:
            kwargs["last_webhook_timestamp"] = last_webhook_timestamp
        if status is not unset:
            kwargs["status"] = status
        if status_message is not unset:
            kwargs["status_message"] = status_message
        super().__init__(kwargs)

        self_.consumer_key = consumer_key
        self_.instance_url = instance_url
