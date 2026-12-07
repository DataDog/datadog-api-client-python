# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


class SecurityEntityIdentityAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "account_status": ([str],),
            "account_status_detail": ([str],),
            "creation_time": ([int],),
            "department": ([str],),
            "identity_source": ([str],),
            "job_title": ([str],),
            "last_password_change": ([int],),
            "last_seen": ([int],),
            "mfa_enforced": ([str],),
            "mfa_enrolled": ([str],),
            "office_location": ([str],),
            "principal_id": (str,),
            "user_type": ([str],),
        }

    attribute_map = {
        "account_status": "accountStatus",
        "account_status_detail": "accountStatusDetail",
        "creation_time": "creationTime",
        "department": "department",
        "identity_source": "identitySource",
        "job_title": "jobTitle",
        "last_password_change": "lastPasswordChange",
        "last_seen": "lastSeen",
        "mfa_enforced": "mfaEnforced",
        "mfa_enrolled": "mfaEnrolled",
        "office_location": "officeLocation",
        "principal_id": "principalId",
        "user_type": "userType",
    }

    def __init__(
        self_,
        account_status: Union[List[str], UnsetType] = unset,
        account_status_detail: Union[List[str], UnsetType] = unset,
        creation_time: Union[List[int], UnsetType] = unset,
        department: Union[List[str], UnsetType] = unset,
        identity_source: Union[List[str], UnsetType] = unset,
        job_title: Union[List[str], UnsetType] = unset,
        last_password_change: Union[List[int], UnsetType] = unset,
        last_seen: Union[List[int], UnsetType] = unset,
        mfa_enforced: Union[List[str], UnsetType] = unset,
        mfa_enrolled: Union[List[str], UnsetType] = unset,
        office_location: Union[List[str], UnsetType] = unset,
        principal_id: Union[str, UnsetType] = unset,
        user_type: Union[List[str], UnsetType] = unset,
        **kwargs,
    ):
        """
        Identity-provider attributes associated with the entity.
        Every field is optional and only present when the underlying identity source provides it.
        Array-valued fields can hold multiple values when several identity sources map to the same entity.

        :param account_status: Account statuses reported by identity providers.
        :type account_status: [str], optional

        :param account_status_detail: Account status details reported by identity providers.
        :type account_status_detail: [str], optional

        :param creation_time: Timestamps at which the identity was created, one per identity source.
        :type creation_time: [int], optional

        :param department: Departments reported by identity providers.
        :type department: [str], optional

        :param identity_source: Identity providers that surfaced this entity.
        :type identity_source: [str], optional

        :param job_title: Job titles reported by identity providers.
        :type job_title: [str], optional

        :param last_password_change: Timestamps of the last password change, one per identity source.
        :type last_password_change: [int], optional

        :param last_seen: Timestamps at which the identity was last seen, one per identity source.
        :type last_seen: [int], optional

        :param mfa_enforced: MFA enforcement flags reported by identity providers.
        :type mfa_enforced: [str], optional

        :param mfa_enrolled: MFA enrollment flags reported by identity providers.
        :type mfa_enrolled: [str], optional

        :param office_location: Office locations reported by identity providers.
        :type office_location: [str], optional

        :param principal_id: Principal identifier used by the identity provider.
        :type principal_id: str, optional

        :param user_type: User types reported by identity providers.
        :type user_type: [str], optional
        """
        if account_status is not unset:
            kwargs["account_status"] = account_status
        if account_status_detail is not unset:
            kwargs["account_status_detail"] = account_status_detail
        if creation_time is not unset:
            kwargs["creation_time"] = creation_time
        if department is not unset:
            kwargs["department"] = department
        if identity_source is not unset:
            kwargs["identity_source"] = identity_source
        if job_title is not unset:
            kwargs["job_title"] = job_title
        if last_password_change is not unset:
            kwargs["last_password_change"] = last_password_change
        if last_seen is not unset:
            kwargs["last_seen"] = last_seen
        if mfa_enforced is not unset:
            kwargs["mfa_enforced"] = mfa_enforced
        if mfa_enrolled is not unset:
            kwargs["mfa_enrolled"] = mfa_enrolled
        if office_location is not unset:
            kwargs["office_location"] = office_location
        if principal_id is not unset:
            kwargs["principal_id"] = principal_id
        if user_type is not unset:
            kwargs["user_type"] = user_type
        super().__init__(kwargs)
