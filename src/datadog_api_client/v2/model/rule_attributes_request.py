# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.scorecard_policy_scope import ScorecardPolicyScope
    from datadog_api_client.v2.model.rule_policy_type import RulePolicyType


class RuleAttributesRequest(ModelNormal):
    validations = {
        "description": {
            "max_length": 512,
        },
        "level": {
            "inclusive_maximum": 3,
            "inclusive_minimum": 1,
        },
        "name": {
            "max_length": 150,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.scorecard_policy_scope import ScorecardPolicyScope
        from datadog_api_client.v2.model.rule_policy_type import RulePolicyType

        return {
            "category": (str,),
            "description": (str,),
            "enabled": (bool,),
            "level": (int,),
            "name": (str,),
            "owner": (str,),
            "policy_definition": (str,),
            "policy_scope": (ScorecardPolicyScope,),
            "policy_type": (RulePolicyType,),
            "scope_query": (str,),
            "scorecard_id": (str,),
            "scorecard_name": (str,),
        }

    attribute_map = {
        "category": "category",
        "description": "description",
        "enabled": "enabled",
        "level": "level",
        "name": "name",
        "owner": "owner",
        "policy_definition": "policy_definition",
        "policy_scope": "policy_scope",
        "policy_type": "policy_type",
        "scope_query": "scope_query",
        "scorecard_id": "scorecard_id",
        "scorecard_name": "scorecard_name",
    }

    def __init__(
        self_,
        category: Union[str, UnsetType] = unset,
        description: Union[str, UnsetType] = unset,
        enabled: Union[bool, UnsetType] = unset,
        level: Union[int, UnsetType] = unset,
        name: Union[str, UnsetType] = unset,
        owner: Union[str, UnsetType] = unset,
        policy_definition: Union[str, UnsetType] = unset,
        policy_scope: Union[ScorecardPolicyScope, UnsetType] = unset,
        policy_type: Union[RulePolicyType, UnsetType] = unset,
        scope_query: Union[str, UnsetType] = unset,
        scorecard_id: Union[str, UnsetType] = unset,
        scorecard_name: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes for creating or updating a rule. Server-managed fields (created_at, modified_at, custom) are excluded.
        Set the scorecard with one of ``scorecard_id`` or ``scorecard_name``. When both are sent, ``scorecard_id`` is used.
        For a rule defined in a Git repository ( ``source_repo_id`` or ``source_file_path`` is set), an update ignores the policy and scope fields and changes only the other attributes.

        :param category: The scorecard name to which this rule must belong. Use ``scorecard_name`` instead. **Deprecated**.
        :type category: str, optional

        :param description: Explanation of the rule.
        :type description: str, optional

        :param enabled: If enabled, the rule is calculated as part of the score.
        :type enabled: bool, optional

        :param level: The maturity level of the rule (1, 2, or 3).
        :type level: int, optional

        :param name: Name of the rule. Must be unique in the organization; a duplicate name returns 400.
        :type name: str, optional

        :param owner: Handle of the team that owns the rule. Datadog does not check that the team exists.
        :type owner: str, optional

        :param policy_definition: The DDSQL query that evaluates the rule, required when ``policy_type`` is ``ddsql``.
            The query must be a single ``SELECT`` statement that returns these string columns. Other columns are ignored.

            * ``entity_kind`` : the kind of the entity, for example ``service``.
            * ``entity_key`` : the name of the entity, for example ``my-service``. Together with ``entity_kind`` , it must form a valid entity reference.
            * ``state`` : ``pass`` , ``fail`` , or ``skip``. The column must be able to produce both ``pass`` and ``fail`` , for example with ``CASE WHEN ... THEN 'pass' ELSE 'fail' END AS state``.

            An entity can appear in several rows only with the same state, and the query can return at most 100,000 entities. The query cannot use common table expressions ( ``WITH`` ) or set operations ( ``UNION`` , ``INTERSECT`` , ``EXCEPT`` ).
            It can read these tables: ``dd.services`` , ``dd.queues`` , ``dd.datastores`` , ``dd.systems`` , ``dd.teams`` , ``dd.monitors`` , ``dd.monitor_groups`` , ``dd.service_level_objectives`` , ``dd.service_deployments`` , ``dd.logs`` , ``dd.oncall_units`` , and ``dd.services_to_oncall_units``. Some organizations can also read infrastructure tables.
            The entities the rule applies to are the ones the query returns: put the entity filter in the query's ``WHERE`` clause rather than in ``policy_scope``.

            Datadog runs the query when the rule is saved. A query that reads data the user cannot access returns 403. An invalid query returns 400, and the error in the raw response body has one of these values in its ``code`` field: ``timeout`` , ``invalid_syntax`` , ``result_too_large`` , ``cte_not_allowed`` , ``set_operation_not_allowed`` , ``unsupported_table`` , ``invalid_state_definition`` , ``missing_columns`` , ``invalid_state`` , or ``invalid_entity``.

            Examples:

            * Services with a deployment recorded in ``dd.service_deployments`` pass: ``SELECT 'service' AS entity_kind, service.name AS entity_key, CASE WHEN service.name IN (SELECT service_name FROM dd.service_deployments) THEN 'pass' ELSE 'fail' END AS state FROM dd.services AS service WHERE service.is_archived = FALSE``
            * Services with at least one contact pass: ``SELECT 'service' AS entity_kind, s.name AS entity_key, CASE WHEN BOOL_OR(contact IS NOT NULL) THEN 'pass' ELSE 'fail' END AS state FROM dd.services AS s LEFT JOIN json_array_elements(s.contacts) AS contact ON true WHERE s.is_archived = FALSE GROUP BY s.name``
        :type policy_definition: str, optional

        :param policy_scope: The entities a rule or campaign applies to, as one entity query per kind. Replaces ``scope_query`` on rules and ``entity_scope`` on campaigns; do not send both.
        :type policy_scope: ScorecardPolicyScope, optional

        :param policy_type: How the rule is evaluated. ``ddsql`` evaluates the DDSQL query in ``policy_definition``. ``manual`` takes its outcomes from a linked workflow or from the outcomes API, and must be sent without ``policy_definition``.
            ``policy_type`` and ``policy_definition`` go together: send both for a ``ddsql`` rule, and an invalid query returns 400.
            On create, only ``ddsql`` is accepted. To create a manual rule, omit ``policy_type`` and ``policy_definition``.
            On update, omitting both keeps the stored policy, and ``manual`` removes the DDSQL query.
        :type policy_type: RulePolicyType, optional

        :param scope_query: The legacy query that filters which entities this rule applies to. Use ``policy_scope`` instead. Do not send both. **Deprecated**.
        :type scope_query: str, optional

        :param scorecard_id: ID of an existing scorecard the rule belongs to. An unknown ID returns 400.
        :type scorecard_id: str, optional

        :param scorecard_name: Name of the scorecard the rule belongs to. The scorecard is created if no scorecard has this name. A scorecard is deleted when its last rule is deleted.
        :type scorecard_name: str, optional
        """
        if category is not unset:
            kwargs["category"] = category
        if description is not unset:
            kwargs["description"] = description
        if enabled is not unset:
            kwargs["enabled"] = enabled
        if level is not unset:
            kwargs["level"] = level
        if name is not unset:
            kwargs["name"] = name
        if owner is not unset:
            kwargs["owner"] = owner
        if policy_definition is not unset:
            kwargs["policy_definition"] = policy_definition
        if policy_scope is not unset:
            kwargs["policy_scope"] = policy_scope
        if policy_type is not unset:
            kwargs["policy_type"] = policy_type
        if scope_query is not unset:
            kwargs["scope_query"] = scope_query
        if scorecard_id is not unset:
            kwargs["scorecard_id"] = scorecard_id
        if scorecard_name is not unset:
            kwargs["scorecard_name"] = scorecard_name
        super().__init__(kwargs)
