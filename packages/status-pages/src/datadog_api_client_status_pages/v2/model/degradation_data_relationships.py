# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_status_pages.v2.model.degradation_data_relationships_created_by_user import (
        DegradationDataRelationshipsCreatedByUser,
    )
    from datadog_api_client_status_pages.v2.model.degradation_data_relationships_last_modified_by_user import (
        DegradationDataRelationshipsLastModifiedByUser,
    )
    from datadog_api_client_status_pages.v2.model.degradation_data_relationships_status_page import (
        DegradationDataRelationshipsStatusPage,
    )
    from datadog_api_client_status_pages.v2.model.degradation_data_relationships_template import (
        DegradationDataRelationshipsTemplate,
    )


class DegradationDataRelationships(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_status_pages.v2.model.degradation_data_relationships_created_by_user import (
            DegradationDataRelationshipsCreatedByUser,
        )
        from datadog_api_client_status_pages.v2.model.degradation_data_relationships_last_modified_by_user import (
            DegradationDataRelationshipsLastModifiedByUser,
        )
        from datadog_api_client_status_pages.v2.model.degradation_data_relationships_status_page import (
            DegradationDataRelationshipsStatusPage,
        )
        from datadog_api_client_status_pages.v2.model.degradation_data_relationships_template import (
            DegradationDataRelationshipsTemplate,
        )

        return {
            "created_by_user": (DegradationDataRelationshipsCreatedByUser,),
            "last_modified_by_user": (DegradationDataRelationshipsLastModifiedByUser,),
            "status_page": (DegradationDataRelationshipsStatusPage,),
            "template": (DegradationDataRelationshipsTemplate,),
        }

    attribute_map = {
        "created_by_user": "created_by_user",
        "last_modified_by_user": "last_modified_by_user",
        "status_page": "status_page",
        "template": "template",
    }

    def __init__(
        self_,
        created_by_user: Union[DegradationDataRelationshipsCreatedByUser, UnsetType] = unset,
        last_modified_by_user: Union[DegradationDataRelationshipsLastModifiedByUser, UnsetType] = unset,
        status_page: Union[DegradationDataRelationshipsStatusPage, UnsetType] = unset,
        template: Union[DegradationDataRelationshipsTemplate, UnsetType] = unset,
        **kwargs,
    ):
        """
        The relationships of a degradation.

        :param created_by_user: The Datadog user who created the degradation.
        :type created_by_user: DegradationDataRelationshipsCreatedByUser, optional

        :param last_modified_by_user: The Datadog user who last modified the degradation.
        :type last_modified_by_user: DegradationDataRelationshipsLastModifiedByUser, optional

        :param status_page: The status page the degradation belongs to.
        :type status_page: DegradationDataRelationshipsStatusPage, optional

        :param template: The template the degradation was created from.
        :type template: DegradationDataRelationshipsTemplate, optional
        """
        if created_by_user is not unset:
            kwargs["created_by_user"] = created_by_user
        if last_modified_by_user is not unset:
            kwargs["last_modified_by_user"] = last_modified_by_user
        if status_page is not unset:
            kwargs["status_page"] = status_page
        if template is not unset:
            kwargs["template"] = template
        super().__init__(kwargs)
