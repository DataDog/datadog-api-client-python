# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    unset,
    UnsetType,
)


class RuleAttributes(ModelNormal):
    validations = {
        "level": {
            "inclusive_maximum": 3,
            "inclusive_minimum": 1,
        },
    }

    @cached_property
    def openapi_types(_):
        return {
            "category": (str,),
            "commit_sha": (str,),
            "created_at": (datetime,),
            "custom": (bool,),
            "description": (str,),
            "enabled": (bool,),
            "ingestion_source": (str,),
            "level": (int,),
            "modified_at": (datetime,),
            "name": (str,),
            "owner": (str,),
            "policy_definition": (str,),
            "policy_type": (str,),
            "scope_query": (str,),
            "scorecard_name": (str,),
            "source_file_path": (str,),
            "source_repo_id": (str,),
        }

    attribute_map = {
        "category": "category",
        "commit_sha": "commit_sha",
        "created_at": "created_at",
        "custom": "custom",
        "description": "description",
        "enabled": "enabled",
        "ingestion_source": "ingestion_source",
        "level": "level",
        "modified_at": "modified_at",
        "name": "name",
        "owner": "owner",
        "policy_definition": "policy_definition",
        "policy_type": "policy_type",
        "scope_query": "scope_query",
        "scorecard_name": "scorecard_name",
        "source_file_path": "source_file_path",
        "source_repo_id": "source_repo_id",
    }

    def __init__(
        self_,
        category: Union[str, UnsetType] = unset,
        commit_sha: Union[str, UnsetType] = unset,
        created_at: Union[datetime, UnsetType] = unset,
        custom: Union[bool, UnsetType] = unset,
        description: Union[str, UnsetType] = unset,
        enabled: Union[bool, UnsetType] = unset,
        ingestion_source: Union[str, UnsetType] = unset,
        level: Union[int, UnsetType] = unset,
        modified_at: Union[datetime, UnsetType] = unset,
        name: Union[str, UnsetType] = unset,
        owner: Union[str, UnsetType] = unset,
        policy_definition: Union[str, UnsetType] = unset,
        policy_type: Union[str, UnsetType] = unset,
        scope_query: Union[str, UnsetType] = unset,
        scorecard_name: Union[str, UnsetType] = unset,
        source_file_path: Union[str, UnsetType] = unset,
        source_repo_id: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Details of a rule.

        :param category: The scorecard name to which this rule must belong. Use ``scorecard_name`` instead. **Deprecated**.
        :type category: str, optional

        :param commit_sha: Commit of the Git repository the rule was last ingested from. Set for rules managed in Git.
        :type commit_sha: str, optional

        :param created_at: Creation time of the rule outcome.
        :type created_at: datetime, optional

        :param custom: Defines if the rule is a custom rule.
        :type custom: bool, optional

        :param description: Explanation of the rule.
        :type description: str, optional

        :param enabled: If enabled, the rule is calculated as part of the score.
        :type enabled: bool, optional

        :param ingestion_source: How a rule defined in a Git repository was ingested. Omitted for rules managed through the API or the UI.
        :type ingestion_source: str, optional

        :param level: The maturity level of the rule (1, 2, or 3).
        :type level: int, optional

        :param modified_at: Time of the last rule outcome modification.
        :type modified_at: datetime, optional

        :param name: Name of the rule.
        :type name: str, optional

        :param owner: Handle of the team that owns the rule. Datadog does not check that the team exists.
        :type owner: str, optional

        :param policy_definition: The DDSQL query that evaluates a ``ddsql`` rule. See ``policy_definition`` in the create request for the query contract.
        :type policy_definition: str, optional

        :param policy_type: How the rule is evaluated: ``ddsql`` for a rule evaluated by the DDSQL query in ``policy_definition`` , or ``manual`` for a rule whose outcomes come from a linked workflow or from the outcomes API.
            Omitted for a manual rule created without a policy type. Built-in rules can return other values, such as ``com.datadoghq.*`` types.
        :type policy_type: str, optional

        :param scope_query: The legacy query that filters which entities this rule applies to.
            Read the ``policy_scope`` resource instead, returned in ``included`` on create and update, and with ``include=policy_scope`` on list. **Deprecated**.
        :type scope_query: str, optional

        :param scorecard_name: The scorecard name to which this rule must belong.
        :type scorecard_name: str, optional

        :param source_file_path: Path of the file that defines the rule in its Git repository. Set for rules managed in Git.
        :type source_file_path: str, optional

        :param source_repo_id: ID of the Git repository that defines the rule. Set for rules managed in Git, whose policy and scope cannot be changed through the API.
        :type source_repo_id: str, optional
        """
        if category is not unset:
            kwargs["category"] = category
        if commit_sha is not unset:
            kwargs["commit_sha"] = commit_sha
        if created_at is not unset:
            kwargs["created_at"] = created_at
        if custom is not unset:
            kwargs["custom"] = custom
        if description is not unset:
            kwargs["description"] = description
        if enabled is not unset:
            kwargs["enabled"] = enabled
        if ingestion_source is not unset:
            kwargs["ingestion_source"] = ingestion_source
        if level is not unset:
            kwargs["level"] = level
        if modified_at is not unset:
            kwargs["modified_at"] = modified_at
        if name is not unset:
            kwargs["name"] = name
        if owner is not unset:
            kwargs["owner"] = owner
        if policy_definition is not unset:
            kwargs["policy_definition"] = policy_definition
        if policy_type is not unset:
            kwargs["policy_type"] = policy_type
        if scope_query is not unset:
            kwargs["scope_query"] = scope_query
        if scorecard_name is not unset:
            kwargs["scorecard_name"] = scorecard_name
        if source_file_path is not unset:
            kwargs["source_file_path"] = source_file_path
        if source_repo_id is not unset:
            kwargs["source_repo_id"] = source_repo_id
        super().__init__(kwargs)
