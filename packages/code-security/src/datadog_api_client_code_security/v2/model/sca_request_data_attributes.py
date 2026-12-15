# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    none_type,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_code_security.v2.model.sca_request_data_attributes_commit import (
        ScaRequestDataAttributesCommit,
    )
    from datadog_api_client_code_security.v2.model.sca_request_data_attributes_dependencies_items import (
        ScaRequestDataAttributesDependenciesItems,
    )
    from datadog_api_client_code_security.v2.model.sca_request_data_attributes_files_items import (
        ScaRequestDataAttributesFilesItems,
    )
    from datadog_api_client_code_security.v2.model.sca_request_data_attributes_relations_items import (
        ScaRequestDataAttributesRelationsItems,
    )
    from datadog_api_client_code_security.v2.model.sca_request_data_attributes_repository import (
        ScaRequestDataAttributesRepository,
    )
    from datadog_api_client_code_security.v2.model.sca_request_data_attributes_scan_start_timestamp import (
        ScaRequestDataAttributesScanStartTimestamp,
    )
    from datadog_api_client_code_security.v2.model.sca_request_data_attributes_tags import ScaRequestDataAttributesTags
    from datadog_api_client_code_security.v2.model.sca_request_data_attributes_vulnerabilities_items import (
        ScaRequestDataAttributesVulnerabilitiesItems,
    )


class ScaRequestDataAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_code_security.v2.model.sca_request_data_attributes_commit import (
            ScaRequestDataAttributesCommit,
        )
        from datadog_api_client_code_security.v2.model.sca_request_data_attributes_dependencies_items import (
            ScaRequestDataAttributesDependenciesItems,
        )
        from datadog_api_client_code_security.v2.model.sca_request_data_attributes_files_items import (
            ScaRequestDataAttributesFilesItems,
        )
        from datadog_api_client_code_security.v2.model.sca_request_data_attributes_relations_items import (
            ScaRequestDataAttributesRelationsItems,
        )
        from datadog_api_client_code_security.v2.model.sca_request_data_attributes_repository import (
            ScaRequestDataAttributesRepository,
        )
        from datadog_api_client_code_security.v2.model.sca_request_data_attributes_scan_start_timestamp import (
            ScaRequestDataAttributesScanStartTimestamp,
        )
        from datadog_api_client_code_security.v2.model.sca_request_data_attributes_tags import (
            ScaRequestDataAttributesTags,
        )
        from datadog_api_client_code_security.v2.model.sca_request_data_attributes_vulnerabilities_items import (
            ScaRequestDataAttributesVulnerabilitiesItems,
        )

        return {
            "commit": (ScaRequestDataAttributesCommit,),
            "dependencies": ([ScaRequestDataAttributesDependenciesItems],),
            "env": (str,),
            "files": ([ScaRequestDataAttributesFilesItems],),
            "relations": ([ScaRequestDataAttributesRelationsItems],),
            "repository": (ScaRequestDataAttributesRepository,),
            "scan_start_timestamp": (ScaRequestDataAttributesScanStartTimestamp,),
            "service": (str,),
            "tags": (ScaRequestDataAttributesTags,),
            "vulnerabilities": ([ScaRequestDataAttributesVulnerabilitiesItems],),
        }

    attribute_map = {
        "commit": "commit",
        "dependencies": "dependencies",
        "env": "env",
        "files": "files",
        "relations": "relations",
        "repository": "repository",
        "scan_start_timestamp": "scan_start_timestamp",
        "service": "service",
        "tags": "tags",
        "vulnerabilities": "vulnerabilities",
    }

    def __init__(
        self_,
        commit: Union[ScaRequestDataAttributesCommit, UnsetType] = unset,
        dependencies: Union[List[ScaRequestDataAttributesDependenciesItems], UnsetType] = unset,
        env: Union[str, UnsetType] = unset,
        files: Union[List[ScaRequestDataAttributesFilesItems], UnsetType] = unset,
        relations: Union[List[ScaRequestDataAttributesRelationsItems], UnsetType] = unset,
        repository: Union[ScaRequestDataAttributesRepository, UnsetType] = unset,
        scan_start_timestamp: Union[ScaRequestDataAttributesScanStartTimestamp, none_type, UnsetType] = unset,
        service: Union[str, UnsetType] = unset,
        tags: Union[ScaRequestDataAttributesTags, UnsetType] = unset,
        vulnerabilities: Union[List[ScaRequestDataAttributesVulnerabilitiesItems], UnsetType] = unset,
        **kwargs,
    ):
        """
        The attributes of an SCA request, containing dependency graph data, vulnerability information, and repository context.

        :param commit: Metadata about the commit associated with the SCA scan, including author, committer, and branch information.
        :type commit: ScaRequestDataAttributesCommit, optional

        :param dependencies: The list of dependencies discovered in the repository.
        :type dependencies: [ScaRequestDataAttributesDependenciesItems], optional

        :param env: The environment context in which the SCA scan was performed (e.g., production, staging).
        :type env: str, optional

        :param files: The list of dependency manifest files found in the repository.
        :type files: [ScaRequestDataAttributesFilesItems], optional

        :param relations: The dependency relations describing the inter-component dependency graph.
        :type relations: [ScaRequestDataAttributesRelationsItems], optional

        :param repository: Information about the source code repository being analyzed.
        :type repository: ScaRequestDataAttributesRepository, optional

        :param scan_start_timestamp: The time when the SCA scan started.
        :type scan_start_timestamp: ScaRequestDataAttributesScanStartTimestamp, none_type, optional

        :param service: The name of the service or application being analyzed.
        :type service: str, optional

        :param tags: A map of tags providing additional metadata for the SCA scan.
        :type tags: ScaRequestDataAttributesTags, optional

        :param vulnerabilities: The list of vulnerabilities identified in the dependency graph.
        :type vulnerabilities: [ScaRequestDataAttributesVulnerabilitiesItems], optional
        """
        if commit is not unset:
            kwargs["commit"] = commit
        if dependencies is not unset:
            kwargs["dependencies"] = dependencies
        if env is not unset:
            kwargs["env"] = env
        if files is not unset:
            kwargs["files"] = files
        if relations is not unset:
            kwargs["relations"] = relations
        if repository is not unset:
            kwargs["repository"] = repository
        if scan_start_timestamp is not unset:
            kwargs["scan_start_timestamp"] = scan_start_timestamp
        if service is not unset:
            kwargs["service"] = service
        if tags is not unset:
            kwargs["tags"] = tags
        if vulnerabilities is not unset:
            kwargs["vulnerabilities"] = vulnerabilities
        super().__init__(kwargs)
