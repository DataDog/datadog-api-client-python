# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Any, Dict, List, Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    date,
    datetime,
    none_type,
    unset,
    UnsetType,
    UUID,
)


class ActionPlatformCatalogBundleAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "actions": (
                [
                    {
                        str: (
                            bool,
                            date,
                            datetime,
                            dict,
                            float,
                            int,
                            list,
                            str,
                            UUID,
                            none_type,
                        )
                    }
                ],
            ),
            "azure_scope": (str,),
            "deprecated": (str,),
            "description": (str,),
            "documentation_url": (str,),
            "environments": ([str],),
            "icon_data": (
                {
                    str: (
                        bool,
                        date,
                        datetime,
                        dict,
                        float,
                        int,
                        list,
                        str,
                        UUID,
                        none_type,
                    )
                },
            ),
            "integration": (str,),
            "obo_auth_registration": (
                {
                    str: (
                        bool,
                        date,
                        datetime,
                        dict,
                        float,
                        int,
                        list,
                        str,
                        UUID,
                        none_type,
                    )
                },
            ),
            "schema_version": (str,),
            "tags": ([str],),
            "title": (str,),
            "types": (
                {
                    str: (
                        bool,
                        date,
                        datetime,
                        dict,
                        float,
                        int,
                        list,
                        str,
                        UUID,
                        none_type,
                    )
                },
            ),
            "version": (str,),
        }

    attribute_map = {
        "actions": "actions",
        "azure_scope": "azureScope",
        "deprecated": "deprecated",
        "description": "description",
        "documentation_url": "documentationUrl",
        "environments": "environments",
        "icon_data": "iconData",
        "integration": "integration",
        "obo_auth_registration": "oboAuthRegistration",
        "schema_version": "schemaVersion",
        "tags": "tags",
        "title": "title",
        "types": "types",
        "version": "version",
    }

    def __init__(
        self_,
        actions: Union[List[Dict[str, Any]], UnsetType] = unset,
        azure_scope: Union[str, UnsetType] = unset,
        deprecated: Union[str, UnsetType] = unset,
        description: Union[str, UnsetType] = unset,
        documentation_url: Union[str, UnsetType] = unset,
        environments: Union[List[str], UnsetType] = unset,
        icon_data: Union[Dict[str, Any], UnsetType] = unset,
        integration: Union[str, UnsetType] = unset,
        obo_auth_registration: Union[Dict[str, Any], UnsetType] = unset,
        schema_version: Union[str, UnsetType] = unset,
        tags: Union[List[str], UnsetType] = unset,
        title: Union[str, UnsetType] = unset,
        types: Union[Dict[str, Any], UnsetType] = unset,
        version: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Action bundle attributes. Property names use camel case.

        :param actions: Actions in this bundle.
        :type actions: [{str: (bool, date, datetime, dict, float, int, list, str, UUID, none_type,)}], optional

        :param azure_scope: Azure authorization scope.
        :type azure_scope: str, optional

        :param deprecated: Deprecation message.
        :type deprecated: str, optional

        :param description: Bundle description.
        :type description: str, optional

        :param documentation_url: Documentation URL.
        :type documentation_url: str, optional

        :param environments: Supported environments.
        :type environments: [str], optional

        :param icon_data: Bundle icon data.
        :type icon_data: {str: (bool, date, datetime, dict, float, int, list, str, UUID, none_type,)}, optional

        :param integration: Integration enum name.
        :type integration: str, optional

        :param obo_auth_registration: On-behalf-of authorization metadata.
        :type obo_auth_registration: {str: (bool, date, datetime, dict, float, int, list, str, UUID, none_type,)}, optional

        :param schema_version: Manifest schema version.
        :type schema_version: str, optional

        :param tags: Bundle tags.
        :type tags: [str], optional

        :param title: Bundle title.
        :type title: str, optional

        :param types: Named JSON schema definitions.
        :type types: {str: (bool, date, datetime, dict, float, int, list, str, UUID, none_type,)}, optional

        :param version: Bundle version.
        :type version: str, optional
        """
        if actions is not unset:
            kwargs["actions"] = actions
        if azure_scope is not unset:
            kwargs["azure_scope"] = azure_scope
        if deprecated is not unset:
            kwargs["deprecated"] = deprecated
        if description is not unset:
            kwargs["description"] = description
        if documentation_url is not unset:
            kwargs["documentation_url"] = documentation_url
        if environments is not unset:
            kwargs["environments"] = environments
        if icon_data is not unset:
            kwargs["icon_data"] = icon_data
        if integration is not unset:
            kwargs["integration"] = integration
        if obo_auth_registration is not unset:
            kwargs["obo_auth_registration"] = obo_auth_registration
        if schema_version is not unset:
            kwargs["schema_version"] = schema_version
        if tags is not unset:
            kwargs["tags"] = tags
        if title is not unset:
            kwargs["title"] = title
        if types is not unset:
            kwargs["types"] = types
        if version is not unset:
            kwargs["version"] = version
        super().__init__(kwargs)
