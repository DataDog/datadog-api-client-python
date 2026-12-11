from datadog_api_client_software_catalog.v2.model.api_error_response import APIErrorResponse
from datadog_api_client_software_catalog.v2.model.campaign_response import CampaignResponse
from datadog_api_client_software_catalog.v2.model.campaign_response_attributes import CampaignResponseAttributes
from datadog_api_client_software_catalog.v2.model.campaign_response_data import CampaignResponseData
from datadog_api_client_software_catalog.v2.model.campaign_status import CampaignStatus
from datadog_api_client_software_catalog.v2.model.campaign_type import CampaignType
from datadog_api_client_software_catalog.v2.model.create_campaign_request import CreateCampaignRequest
from datadog_api_client_software_catalog.v2.model.create_campaign_request_attributes import (
    CreateCampaignRequestAttributes,
)
from datadog_api_client_software_catalog.v2.model.create_campaign_request_data import CreateCampaignRequestData
from datadog_api_client_software_catalog.v2.model.create_open_api_response import CreateOpenAPIResponse
from datadog_api_client_software_catalog.v2.model.create_open_api_response_attributes import (
    CreateOpenAPIResponseAttributes,
)
from datadog_api_client_software_catalog.v2.model.create_open_api_response_data import CreateOpenAPIResponseData
from datadog_api_client_software_catalog.v2.model.create_rule_request import CreateRuleRequest
from datadog_api_client_software_catalog.v2.model.create_rule_request_data import CreateRuleRequestData
from datadog_api_client_software_catalog.v2.model.create_rule_response import CreateRuleResponse
from datadog_api_client_software_catalog.v2.model.create_rule_response_data import CreateRuleResponseData
from datadog_api_client_software_catalog.v2.model.entity_attributes import EntityAttributes
from datadog_api_client_software_catalog.v2.model.entity_data import EntityData
from datadog_api_client_software_catalog.v2.model.entity_integration_config_attributes import (
    EntityIntegrationConfigAttributes,
)
from datadog_api_client_software_catalog.v2.model.entity_integration_config_data import EntityIntegrationConfigData
from datadog_api_client_software_catalog.v2.model.entity_integration_config_payload import (
    EntityIntegrationConfigPayload,
)
from datadog_api_client_software_catalog.v2.model.entity_integration_config_request import (
    EntityIntegrationConfigRequest,
)
from datadog_api_client_software_catalog.v2.model.entity_integration_config_request_attributes import (
    EntityIntegrationConfigRequestAttributes,
)
from datadog_api_client_software_catalog.v2.model.entity_integration_config_request_data import (
    EntityIntegrationConfigRequestData,
)
from datadog_api_client_software_catalog.v2.model.entity_integration_config_request_type import (
    EntityIntegrationConfigRequestType,
)
from datadog_api_client_software_catalog.v2.model.entity_integration_config_response import (
    EntityIntegrationConfigResponse,
)
from datadog_api_client_software_catalog.v2.model.entity_integration_config_type import EntityIntegrationConfigType
from datadog_api_client_software_catalog.v2.model.entity_meta import EntityMeta
from datadog_api_client_software_catalog.v2.model.entity_relationships import EntityRelationships
from datadog_api_client_software_catalog.v2.model.entity_response_array import EntityResponseArray
from datadog_api_client_software_catalog.v2.model.entity_response_data_attributes import EntityResponseDataAttributes
from datadog_api_client_software_catalog.v2.model.entity_response_data_relationships import (
    EntityResponseDataRelationships,
)
from datadog_api_client_software_catalog.v2.model.entity_response_data_relationships_incidents import (
    EntityResponseDataRelationshipsIncidents,
)
from datadog_api_client_software_catalog.v2.model.entity_response_data_relationships_incidents_data_items import (
    EntityResponseDataRelationshipsIncidentsDataItems,
)
from datadog_api_client_software_catalog.v2.model.entity_response_data_relationships_incidents_data_items_type import (
    EntityResponseDataRelationshipsIncidentsDataItemsType,
)
from datadog_api_client_software_catalog.v2.model.entity_response_data_relationships_oncalls import (
    EntityResponseDataRelationshipsOncalls,
)
from datadog_api_client_software_catalog.v2.model.entity_response_data_relationships_oncalls_data_items import (
    EntityResponseDataRelationshipsOncallsDataItems,
)
from datadog_api_client_software_catalog.v2.model.entity_response_data_relationships_oncalls_data_items_type import (
    EntityResponseDataRelationshipsOncallsDataItemsType,
)
from datadog_api_client_software_catalog.v2.model.entity_response_data_relationships_raw_schema import (
    EntityResponseDataRelationshipsRawSchema,
)
from datadog_api_client_software_catalog.v2.model.entity_response_data_relationships_raw_schema_data import (
    EntityResponseDataRelationshipsRawSchemaData,
)
from datadog_api_client_software_catalog.v2.model.entity_response_data_relationships_raw_schema_data_type import (
    EntityResponseDataRelationshipsRawSchemaDataType,
)
from datadog_api_client_software_catalog.v2.model.entity_response_data_relationships_related_entities import (
    EntityResponseDataRelationshipsRelatedEntities,
)
from datadog_api_client_software_catalog.v2.model.entity_response_data_relationships_related_entities_data_items import (
    EntityResponseDataRelationshipsRelatedEntitiesDataItems,
)
from datadog_api_client_software_catalog.v2.model.entity_response_data_relationships_related_entities_data_items_type import (
    EntityResponseDataRelationshipsRelatedEntitiesDataItemsType,
)
from datadog_api_client_software_catalog.v2.model.entity_response_data_relationships_schema import (
    EntityResponseDataRelationshipsSchema,
)
from datadog_api_client_software_catalog.v2.model.entity_response_data_relationships_schema_data import (
    EntityResponseDataRelationshipsSchemaData,
)
from datadog_api_client_software_catalog.v2.model.entity_response_data_relationships_schema_data_type import (
    EntityResponseDataRelationshipsSchemaDataType,
)
from datadog_api_client_software_catalog.v2.model.entity_response_data_type import EntityResponseDataType
from datadog_api_client_software_catalog.v2.model.entity_response_included_incident import (
    EntityResponseIncludedIncident,
)
from datadog_api_client_software_catalog.v2.model.entity_response_included_incident_type import (
    EntityResponseIncludedIncidentType,
)
from datadog_api_client_software_catalog.v2.model.entity_response_included_oncall import EntityResponseIncludedOncall
from datadog_api_client_software_catalog.v2.model.entity_response_included_oncall_type import (
    EntityResponseIncludedOncallType,
)
from datadog_api_client_software_catalog.v2.model.entity_response_included_raw_schema import (
    EntityResponseIncludedRawSchema,
)
from datadog_api_client_software_catalog.v2.model.entity_response_included_raw_schema_attributes import (
    EntityResponseIncludedRawSchemaAttributes,
)
from datadog_api_client_software_catalog.v2.model.entity_response_included_raw_schema_type import (
    EntityResponseIncludedRawSchemaType,
)
from datadog_api_client_software_catalog.v2.model.entity_response_included_related_entity import (
    EntityResponseIncludedRelatedEntity,
)
from datadog_api_client_software_catalog.v2.model.entity_response_included_related_entity_attributes import (
    EntityResponseIncludedRelatedEntityAttributes,
)
from datadog_api_client_software_catalog.v2.model.entity_response_included_related_entity_meta import (
    EntityResponseIncludedRelatedEntityMeta,
)
from datadog_api_client_software_catalog.v2.model.entity_response_included_related_entity_type import (
    EntityResponseIncludedRelatedEntityType,
)
from datadog_api_client_software_catalog.v2.model.entity_response_included_related_incident_attributes import (
    EntityResponseIncludedRelatedIncidentAttributes,
)
from datadog_api_client_software_catalog.v2.model.entity_response_included_related_oncall_attributes import (
    EntityResponseIncludedRelatedOncallAttributes,
)
from datadog_api_client_software_catalog.v2.model.entity_response_included_related_oncall_escalation_item import (
    EntityResponseIncludedRelatedOncallEscalationItem,
)
from datadog_api_client_software_catalog.v2.model.entity_response_included_schema import EntityResponseIncludedSchema
from datadog_api_client_software_catalog.v2.model.entity_response_included_schema_attributes import (
    EntityResponseIncludedSchemaAttributes,
)
from datadog_api_client_software_catalog.v2.model.entity_response_included_schema_type import (
    EntityResponseIncludedSchemaType,
)
from datadog_api_client_software_catalog.v2.model.entity_response_meta import EntityResponseMeta
from datadog_api_client_software_catalog.v2.model.entity_to_incidents import EntityToIncidents
from datadog_api_client_software_catalog.v2.model.entity_to_oncalls import EntityToOncalls
from datadog_api_client_software_catalog.v2.model.entity_to_raw_schema import EntityToRawSchema
from datadog_api_client_software_catalog.v2.model.entity_to_related_entities import EntityToRelatedEntities
from datadog_api_client_software_catalog.v2.model.entity_to_schema import EntityToSchema
from datadog_api_client_software_catalog.v2.model.entity_v3 import EntityV3
from datadog_api_client_software_catalog.v2.model.entity_v3_api import EntityV3API
from datadog_api_client_software_catalog.v2.model.entity_v3_api_datadog import EntityV3APIDatadog
from datadog_api_client_software_catalog.v2.model.entity_v3_api_kind import EntityV3APIKind
from datadog_api_client_software_catalog.v2.model.entity_v3_api_spec import EntityV3APISpec
from datadog_api_client_software_catalog.v2.model.entity_v3_api_spec_interface import EntityV3APISpecInterface
from datadog_api_client_software_catalog.v2.model.entity_v3_api_spec_interface_definition import (
    EntityV3APISpecInterfaceDefinition,
)
from datadog_api_client_software_catalog.v2.model.entity_v3_api_spec_interface_file_ref import (
    EntityV3APISpecInterfaceFileRef,
)
from datadog_api_client_software_catalog.v2.model.entity_v3_api_version import EntityV3APIVersion
from datadog_api_client_software_catalog.v2.model.entity_v3_datadog_code_location_item import (
    EntityV3DatadogCodeLocationItem,
)
from datadog_api_client_software_catalog.v2.model.entity_v3_datadog_event_item import EntityV3DatadogEventItem
from datadog_api_client_software_catalog.v2.model.entity_v3_datadog_integration_opsgenie import (
    EntityV3DatadogIntegrationOpsgenie,
)
from datadog_api_client_software_catalog.v2.model.entity_v3_datadog_integration_pagerduty import (
    EntityV3DatadogIntegrationPagerduty,
)
from datadog_api_client_software_catalog.v2.model.entity_v3_datadog_log_item import EntityV3DatadogLogItem
from datadog_api_client_software_catalog.v2.model.entity_v3_datadog_performance import EntityV3DatadogPerformance
from datadog_api_client_software_catalog.v2.model.entity_v3_datadog_pipelines import EntityV3DatadogPipelines
from datadog_api_client_software_catalog.v2.model.entity_v3_datastore import EntityV3Datastore
from datadog_api_client_software_catalog.v2.model.entity_v3_datastore_datadog import EntityV3DatastoreDatadog
from datadog_api_client_software_catalog.v2.model.entity_v3_datastore_kind import EntityV3DatastoreKind
from datadog_api_client_software_catalog.v2.model.entity_v3_datastore_spec import EntityV3DatastoreSpec
from datadog_api_client_software_catalog.v2.model.entity_v3_integrations import EntityV3Integrations
from datadog_api_client_software_catalog.v2.model.entity_v3_metadata import EntityV3Metadata
from datadog_api_client_software_catalog.v2.model.entity_v3_metadata_additional_owners_items import (
    EntityV3MetadataAdditionalOwnersItems,
)
from datadog_api_client_software_catalog.v2.model.entity_v3_metadata_contacts_items import EntityV3MetadataContactsItems
from datadog_api_client_software_catalog.v2.model.entity_v3_metadata_links_items import EntityV3MetadataLinksItems
from datadog_api_client_software_catalog.v2.model.entity_v3_queue import EntityV3Queue
from datadog_api_client_software_catalog.v2.model.entity_v3_queue_datadog import EntityV3QueueDatadog
from datadog_api_client_software_catalog.v2.model.entity_v3_queue_kind import EntityV3QueueKind
from datadog_api_client_software_catalog.v2.model.entity_v3_queue_spec import EntityV3QueueSpec
from datadog_api_client_software_catalog.v2.model.entity_v3_service import EntityV3Service
from datadog_api_client_software_catalog.v2.model.entity_v3_service_datadog import EntityV3ServiceDatadog
from datadog_api_client_software_catalog.v2.model.entity_v3_service_kind import EntityV3ServiceKind
from datadog_api_client_software_catalog.v2.model.entity_v3_service_spec import EntityV3ServiceSpec
from datadog_api_client_software_catalog.v2.model.entity_v3_system import EntityV3System
from datadog_api_client_software_catalog.v2.model.entity_v3_system_datadog import EntityV3SystemDatadog
from datadog_api_client_software_catalog.v2.model.entity_v3_system_kind import EntityV3SystemKind
from datadog_api_client_software_catalog.v2.model.entity_v3_system_spec import EntityV3SystemSpec
from datadog_api_client_software_catalog.v2.model.include_type import IncludeType
from datadog_api_client_software_catalog.v2.model.jsonapi_error_item import JSONAPIErrorItem
from datadog_api_client_software_catalog.v2.model.jsonapi_error_item_source import JSONAPIErrorItemSource
from datadog_api_client_software_catalog.v2.model.jsonapi_error_response import JSONAPIErrorResponse
from datadog_api_client_software_catalog.v2.model.kind_attributes import KindAttributes
from datadog_api_client_software_catalog.v2.model.kind_data import KindData
from datadog_api_client_software_catalog.v2.model.kind_metadata import KindMetadata
from datadog_api_client_software_catalog.v2.model.kind_obj import KindObj
from datadog_api_client_software_catalog.v2.model.kind_response_meta import KindResponseMeta
from datadog_api_client_software_catalog.v2.model.list_apis_response import ListAPIsResponse
from datadog_api_client_software_catalog.v2.model.list_apis_response_data import ListAPIsResponseData
from datadog_api_client_software_catalog.v2.model.list_apis_response_data_attributes import (
    ListAPIsResponseDataAttributes,
)
from datadog_api_client_software_catalog.v2.model.list_apis_response_meta import ListAPIsResponseMeta
from datadog_api_client_software_catalog.v2.model.list_apis_response_meta_pagination import (
    ListAPIsResponseMetaPagination,
)
from datadog_api_client_software_catalog.v2.model.list_campaigns_response import ListCampaignsResponse
from datadog_api_client_software_catalog.v2.model.list_entity_catalog_response import ListEntityCatalogResponse
from datadog_api_client_software_catalog.v2.model.list_entity_catalog_response_included_item import (
    ListEntityCatalogResponseIncludedItem,
)
from datadog_api_client_software_catalog.v2.model.list_entity_catalog_response_links import (
    ListEntityCatalogResponseLinks,
)
from datadog_api_client_software_catalog.v2.model.list_kind_catalog_response import ListKindCatalogResponse
from datadog_api_client_software_catalog.v2.model.list_relation_catalog_response import ListRelationCatalogResponse
from datadog_api_client_software_catalog.v2.model.list_relation_catalog_response_links import (
    ListRelationCatalogResponseLinks,
)
from datadog_api_client_software_catalog.v2.model.list_rules_response import ListRulesResponse
from datadog_api_client_software_catalog.v2.model.list_rules_response_data_item import ListRulesResponseDataItem
from datadog_api_client_software_catalog.v2.model.list_rules_response_links import ListRulesResponseLinks
from datadog_api_client_software_catalog.v2.model.list_scorecard_scores_meta import ListScorecardScoresMeta
from datadog_api_client_software_catalog.v2.model.list_scorecard_scores_response import ListScorecardScoresResponse
from datadog_api_client_software_catalog.v2.model.list_scorecards_response import ListScorecardsResponse
from datadog_api_client_software_catalog.v2.model.open_api_endpoint import OpenAPIEndpoint
from datadog_api_client_software_catalog.v2.model.open_api_file import OpenAPIFile
from datadog_api_client_software_catalog.v2.model.outcome_type import OutcomeType
from datadog_api_client_software_catalog.v2.model.outcomes_batch_attributes import OutcomesBatchAttributes
from datadog_api_client_software_catalog.v2.model.outcomes_batch_request import OutcomesBatchRequest
from datadog_api_client_software_catalog.v2.model.outcomes_batch_request_data import OutcomesBatchRequestData
from datadog_api_client_software_catalog.v2.model.outcomes_batch_request_item import OutcomesBatchRequestItem
from datadog_api_client_software_catalog.v2.model.outcomes_batch_response import OutcomesBatchResponse
from datadog_api_client_software_catalog.v2.model.outcomes_batch_response_attributes import (
    OutcomesBatchResponseAttributes,
)
from datadog_api_client_software_catalog.v2.model.outcomes_batch_response_meta import OutcomesBatchResponseMeta
from datadog_api_client_software_catalog.v2.model.outcomes_batch_type import OutcomesBatchType
from datadog_api_client_software_catalog.v2.model.outcomes_response import OutcomesResponse
from datadog_api_client_software_catalog.v2.model.outcomes_response_data_item import OutcomesResponseDataItem
from datadog_api_client_software_catalog.v2.model.outcomes_response_included_item import OutcomesResponseIncludedItem
from datadog_api_client_software_catalog.v2.model.outcomes_response_included_rule_attributes import (
    OutcomesResponseIncludedRuleAttributes,
)
from datadog_api_client_software_catalog.v2.model.outcomes_response_links import OutcomesResponseLinks
from datadog_api_client_software_catalog.v2.model.paginated_response_meta import PaginatedResponseMeta
from datadog_api_client_software_catalog.v2.model.preview_entity_response_data import PreviewEntityResponseData
from datadog_api_client_software_catalog.v2.model.relation_attributes import RelationAttributes
from datadog_api_client_software_catalog.v2.model.relation_entity import RelationEntity
from datadog_api_client_software_catalog.v2.model.relation_include_type import RelationIncludeType
from datadog_api_client_software_catalog.v2.model.relation_meta import RelationMeta
from datadog_api_client_software_catalog.v2.model.relation_relationships import RelationRelationships
from datadog_api_client_software_catalog.v2.model.relation_response import RelationResponse
from datadog_api_client_software_catalog.v2.model.relation_response_meta import RelationResponseMeta
from datadog_api_client_software_catalog.v2.model.relation_response_type import RelationResponseType
from datadog_api_client_software_catalog.v2.model.relation_to_entity import RelationToEntity
from datadog_api_client_software_catalog.v2.model.relation_type import RelationType
from datadog_api_client_software_catalog.v2.model.relationship_item import RelationshipItem
from datadog_api_client_software_catalog.v2.model.relationship_to_outcome import RelationshipToOutcome
from datadog_api_client_software_catalog.v2.model.relationship_to_outcome_data import RelationshipToOutcomeData
from datadog_api_client_software_catalog.v2.model.relationship_to_rule import RelationshipToRule
from datadog_api_client_software_catalog.v2.model.relationship_to_rule_data import RelationshipToRuleData
from datadog_api_client_software_catalog.v2.model.relationship_to_rule_data_object import RelationshipToRuleDataObject
from datadog_api_client_software_catalog.v2.model.rule_attributes import RuleAttributes
from datadog_api_client_software_catalog.v2.model.rule_attributes_request import RuleAttributesRequest
from datadog_api_client_software_catalog.v2.model.rule_outcome_relationships import RuleOutcomeRelationships
from datadog_api_client_software_catalog.v2.model.rule_type import RuleType
from datadog_api_client_software_catalog.v2.model.scorecard_list_response_attributes import (
    ScorecardListResponseAttributes,
)
from datadog_api_client_software_catalog.v2.model.scorecard_list_response_data import ScorecardListResponseData
from datadog_api_client_software_catalog.v2.model.scorecard_list_type import ScorecardListType
from datadog_api_client_software_catalog.v2.model.scorecard_score_attributes import ScorecardScoreAttributes
from datadog_api_client_software_catalog.v2.model.scorecard_score_data import ScorecardScoreData
from datadog_api_client_software_catalog.v2.model.scorecard_score_data_type import ScorecardScoreDataType
from datadog_api_client_software_catalog.v2.model.scorecard_score_relationship_data import (
    ScorecardScoreRelationshipData,
)
from datadog_api_client_software_catalog.v2.model.scorecard_score_relationship_item import (
    ScorecardScoreRelationshipItem,
)
from datadog_api_client_software_catalog.v2.model.scorecard_score_relationships import ScorecardScoreRelationships
from datadog_api_client_software_catalog.v2.model.scorecard_scores_aggregation import ScorecardScoresAggregation
from datadog_api_client_software_catalog.v2.model.scorecard_type import ScorecardType
from datadog_api_client_software_catalog.v2.model.service_definition_create_response import (
    ServiceDefinitionCreateResponse,
)
from datadog_api_client_software_catalog.v2.model.service_definition_data import ServiceDefinitionData
from datadog_api_client_software_catalog.v2.model.service_definition_data_attributes import (
    ServiceDefinitionDataAttributes,
)
from datadog_api_client_software_catalog.v2.model.service_definition_get_response import ServiceDefinitionGetResponse
from datadog_api_client_software_catalog.v2.model.service_definition_meta import ServiceDefinitionMeta
from datadog_api_client_software_catalog.v2.model.service_definition_meta_warnings import ServiceDefinitionMetaWarnings
from datadog_api_client_software_catalog.v2.model.service_definition_schema import ServiceDefinitionSchema
from datadog_api_client_software_catalog.v2.model.service_definition_schema_versions import (
    ServiceDefinitionSchemaVersions,
)
from datadog_api_client_software_catalog.v2.model.service_definition_v1 import ServiceDefinitionV1
from datadog_api_client_software_catalog.v2.model.service_definition_v1_contact import ServiceDefinitionV1Contact
from datadog_api_client_software_catalog.v2.model.service_definition_v1_info import ServiceDefinitionV1Info
from datadog_api_client_software_catalog.v2.model.service_definition_v1_integrations import (
    ServiceDefinitionV1Integrations,
)
from datadog_api_client_software_catalog.v2.model.service_definition_v1_org import ServiceDefinitionV1Org
from datadog_api_client_software_catalog.v2.model.service_definition_v1_resource import ServiceDefinitionV1Resource
from datadog_api_client_software_catalog.v2.model.service_definition_v1_resource_type import (
    ServiceDefinitionV1ResourceType,
)
from datadog_api_client_software_catalog.v2.model.service_definition_v1_version import ServiceDefinitionV1Version
from datadog_api_client_software_catalog.v2.model.service_definition_v2 import ServiceDefinitionV2
from datadog_api_client_software_catalog.v2.model.service_definition_v2_contact import ServiceDefinitionV2Contact
from datadog_api_client_software_catalog.v2.model.service_definition_v2_doc import ServiceDefinitionV2Doc
from datadog_api_client_software_catalog.v2.model.service_definition_v2_dot1 import ServiceDefinitionV2Dot1
from datadog_api_client_software_catalog.v2.model.service_definition_v2_dot1_contact import (
    ServiceDefinitionV2Dot1Contact,
)
from datadog_api_client_software_catalog.v2.model.service_definition_v2_dot1_email import ServiceDefinitionV2Dot1Email
from datadog_api_client_software_catalog.v2.model.service_definition_v2_dot1_email_type import (
    ServiceDefinitionV2Dot1EmailType,
)
from datadog_api_client_software_catalog.v2.model.service_definition_v2_dot1_integrations import (
    ServiceDefinitionV2Dot1Integrations,
)
from datadog_api_client_software_catalog.v2.model.service_definition_v2_dot1_link import ServiceDefinitionV2Dot1Link
from datadog_api_client_software_catalog.v2.model.service_definition_v2_dot1_link_type import (
    ServiceDefinitionV2Dot1LinkType,
)
from datadog_api_client_software_catalog.v2.model.service_definition_v2_dot1_ms_teams import (
    ServiceDefinitionV2Dot1MSTeams,
)
from datadog_api_client_software_catalog.v2.model.service_definition_v2_dot1_ms_teams_type import (
    ServiceDefinitionV2Dot1MSTeamsType,
)
from datadog_api_client_software_catalog.v2.model.service_definition_v2_dot1_opsgenie import (
    ServiceDefinitionV2Dot1Opsgenie,
)
from datadog_api_client_software_catalog.v2.model.service_definition_v2_dot1_opsgenie_region import (
    ServiceDefinitionV2Dot1OpsgenieRegion,
)
from datadog_api_client_software_catalog.v2.model.service_definition_v2_dot1_pagerduty import (
    ServiceDefinitionV2Dot1Pagerduty,
)
from datadog_api_client_software_catalog.v2.model.service_definition_v2_dot1_slack import ServiceDefinitionV2Dot1Slack
from datadog_api_client_software_catalog.v2.model.service_definition_v2_dot1_slack_type import (
    ServiceDefinitionV2Dot1SlackType,
)
from datadog_api_client_software_catalog.v2.model.service_definition_v2_dot1_version import (
    ServiceDefinitionV2Dot1Version,
)
from datadog_api_client_software_catalog.v2.model.service_definition_v2_dot2 import ServiceDefinitionV2Dot2
from datadog_api_client_software_catalog.v2.model.service_definition_v2_dot2_contact import (
    ServiceDefinitionV2Dot2Contact,
)
from datadog_api_client_software_catalog.v2.model.service_definition_v2_dot2_integrations import (
    ServiceDefinitionV2Dot2Integrations,
)
from datadog_api_client_software_catalog.v2.model.service_definition_v2_dot2_link import ServiceDefinitionV2Dot2Link
from datadog_api_client_software_catalog.v2.model.service_definition_v2_dot2_opsgenie import (
    ServiceDefinitionV2Dot2Opsgenie,
)
from datadog_api_client_software_catalog.v2.model.service_definition_v2_dot2_opsgenie_region import (
    ServiceDefinitionV2Dot2OpsgenieRegion,
)
from datadog_api_client_software_catalog.v2.model.service_definition_v2_dot2_pagerduty import (
    ServiceDefinitionV2Dot2Pagerduty,
)
from datadog_api_client_software_catalog.v2.model.service_definition_v2_dot2_version import (
    ServiceDefinitionV2Dot2Version,
)
from datadog_api_client_software_catalog.v2.model.service_definition_v2_email import ServiceDefinitionV2Email
from datadog_api_client_software_catalog.v2.model.service_definition_v2_email_type import ServiceDefinitionV2EmailType
from datadog_api_client_software_catalog.v2.model.service_definition_v2_integrations import (
    ServiceDefinitionV2Integrations,
)
from datadog_api_client_software_catalog.v2.model.service_definition_v2_link import ServiceDefinitionV2Link
from datadog_api_client_software_catalog.v2.model.service_definition_v2_link_type import ServiceDefinitionV2LinkType
from datadog_api_client_software_catalog.v2.model.service_definition_v2_ms_teams import ServiceDefinitionV2MSTeams
from datadog_api_client_software_catalog.v2.model.service_definition_v2_ms_teams_type import (
    ServiceDefinitionV2MSTeamsType,
)
from datadog_api_client_software_catalog.v2.model.service_definition_v2_opsgenie import ServiceDefinitionV2Opsgenie
from datadog_api_client_software_catalog.v2.model.service_definition_v2_opsgenie_region import (
    ServiceDefinitionV2OpsgenieRegion,
)
from datadog_api_client_software_catalog.v2.model.service_definition_v2_repo import ServiceDefinitionV2Repo
from datadog_api_client_software_catalog.v2.model.service_definition_v2_slack import ServiceDefinitionV2Slack
from datadog_api_client_software_catalog.v2.model.service_definition_v2_slack_type import ServiceDefinitionV2SlackType
from datadog_api_client_software_catalog.v2.model.service_definition_v2_version import ServiceDefinitionV2Version
from datadog_api_client_software_catalog.v2.model.service_definitions_create_request import (
    ServiceDefinitionsCreateRequest,
)
from datadog_api_client_software_catalog.v2.model.service_definitions_list_response import (
    ServiceDefinitionsListResponse,
)
from datadog_api_client_software_catalog.v2.model.state import State
from datadog_api_client_software_catalog.v2.model.update_campaign_request import UpdateCampaignRequest
from datadog_api_client_software_catalog.v2.model.update_campaign_request_attributes import (
    UpdateCampaignRequestAttributes,
)
from datadog_api_client_software_catalog.v2.model.update_campaign_request_data import UpdateCampaignRequestData
from datadog_api_client_software_catalog.v2.model.update_open_api_response import UpdateOpenAPIResponse
from datadog_api_client_software_catalog.v2.model.update_open_api_response_attributes import (
    UpdateOpenAPIResponseAttributes,
)
from datadog_api_client_software_catalog.v2.model.update_open_api_response_data import UpdateOpenAPIResponseData
from datadog_api_client_software_catalog.v2.model.update_outcomes_async_attributes import UpdateOutcomesAsyncAttributes
from datadog_api_client_software_catalog.v2.model.update_outcomes_async_request import UpdateOutcomesAsyncRequest
from datadog_api_client_software_catalog.v2.model.update_outcomes_async_request_data import (
    UpdateOutcomesAsyncRequestData,
)
from datadog_api_client_software_catalog.v2.model.update_outcomes_async_request_item import (
    UpdateOutcomesAsyncRequestItem,
)
from datadog_api_client_software_catalog.v2.model.update_outcomes_async_type import UpdateOutcomesAsyncType
from datadog_api_client_software_catalog.v2.model.update_rule_request import UpdateRuleRequest
from datadog_api_client_software_catalog.v2.model.update_rule_request_data import UpdateRuleRequestData
from datadog_api_client_software_catalog.v2.model.update_rule_response import UpdateRuleResponse
from datadog_api_client_software_catalog.v2.model.update_rule_response_data import UpdateRuleResponseData
from datadog_api_client_software_catalog.v2.model.upsert_catalog_entity_request import UpsertCatalogEntityRequest
from datadog_api_client_software_catalog.v2.model.upsert_catalog_entity_response import UpsertCatalogEntityResponse
from datadog_api_client_software_catalog.v2.model.upsert_catalog_entity_response_included_item import (
    UpsertCatalogEntityResponseIncludedItem,
)
from datadog_api_client_software_catalog.v2.model.upsert_catalog_kind_request import UpsertCatalogKindRequest
from datadog_api_client_software_catalog.v2.model.upsert_catalog_kind_response import UpsertCatalogKindResponse

__all__ = [
    "APIErrorResponse",
    "CampaignResponse",
    "CampaignResponseAttributes",
    "CampaignResponseData",
    "CampaignStatus",
    "CampaignType",
    "CreateCampaignRequest",
    "CreateCampaignRequestAttributes",
    "CreateCampaignRequestData",
    "CreateOpenAPIResponse",
    "CreateOpenAPIResponseAttributes",
    "CreateOpenAPIResponseData",
    "CreateRuleRequest",
    "CreateRuleRequestData",
    "CreateRuleResponse",
    "CreateRuleResponseData",
    "EntityAttributes",
    "EntityData",
    "EntityIntegrationConfigAttributes",
    "EntityIntegrationConfigData",
    "EntityIntegrationConfigPayload",
    "EntityIntegrationConfigRequest",
    "EntityIntegrationConfigRequestAttributes",
    "EntityIntegrationConfigRequestData",
    "EntityIntegrationConfigRequestType",
    "EntityIntegrationConfigResponse",
    "EntityIntegrationConfigType",
    "EntityMeta",
    "EntityRelationships",
    "EntityResponseArray",
    "EntityResponseDataAttributes",
    "EntityResponseDataRelationships",
    "EntityResponseDataRelationshipsIncidents",
    "EntityResponseDataRelationshipsIncidentsDataItems",
    "EntityResponseDataRelationshipsIncidentsDataItemsType",
    "EntityResponseDataRelationshipsOncalls",
    "EntityResponseDataRelationshipsOncallsDataItems",
    "EntityResponseDataRelationshipsOncallsDataItemsType",
    "EntityResponseDataRelationshipsRawSchema",
    "EntityResponseDataRelationshipsRawSchemaData",
    "EntityResponseDataRelationshipsRawSchemaDataType",
    "EntityResponseDataRelationshipsRelatedEntities",
    "EntityResponseDataRelationshipsRelatedEntitiesDataItems",
    "EntityResponseDataRelationshipsRelatedEntitiesDataItemsType",
    "EntityResponseDataRelationshipsSchema",
    "EntityResponseDataRelationshipsSchemaData",
    "EntityResponseDataRelationshipsSchemaDataType",
    "EntityResponseDataType",
    "EntityResponseIncludedIncident",
    "EntityResponseIncludedIncidentType",
    "EntityResponseIncludedOncall",
    "EntityResponseIncludedOncallType",
    "EntityResponseIncludedRawSchema",
    "EntityResponseIncludedRawSchemaAttributes",
    "EntityResponseIncludedRawSchemaType",
    "EntityResponseIncludedRelatedEntity",
    "EntityResponseIncludedRelatedEntityAttributes",
    "EntityResponseIncludedRelatedEntityMeta",
    "EntityResponseIncludedRelatedEntityType",
    "EntityResponseIncludedRelatedIncidentAttributes",
    "EntityResponseIncludedRelatedOncallAttributes",
    "EntityResponseIncludedRelatedOncallEscalationItem",
    "EntityResponseIncludedSchema",
    "EntityResponseIncludedSchemaAttributes",
    "EntityResponseIncludedSchemaType",
    "EntityResponseMeta",
    "EntityToIncidents",
    "EntityToOncalls",
    "EntityToRawSchema",
    "EntityToRelatedEntities",
    "EntityToSchema",
    "EntityV3",
    "EntityV3API",
    "EntityV3APIDatadog",
    "EntityV3APIKind",
    "EntityV3APISpec",
    "EntityV3APISpecInterface",
    "EntityV3APISpecInterfaceDefinition",
    "EntityV3APISpecInterfaceFileRef",
    "EntityV3APIVersion",
    "EntityV3DatadogCodeLocationItem",
    "EntityV3DatadogEventItem",
    "EntityV3DatadogIntegrationOpsgenie",
    "EntityV3DatadogIntegrationPagerduty",
    "EntityV3DatadogLogItem",
    "EntityV3DatadogPerformance",
    "EntityV3DatadogPipelines",
    "EntityV3Datastore",
    "EntityV3DatastoreDatadog",
    "EntityV3DatastoreKind",
    "EntityV3DatastoreSpec",
    "EntityV3Integrations",
    "EntityV3Metadata",
    "EntityV3MetadataAdditionalOwnersItems",
    "EntityV3MetadataContactsItems",
    "EntityV3MetadataLinksItems",
    "EntityV3Queue",
    "EntityV3QueueDatadog",
    "EntityV3QueueKind",
    "EntityV3QueueSpec",
    "EntityV3Service",
    "EntityV3ServiceDatadog",
    "EntityV3ServiceKind",
    "EntityV3ServiceSpec",
    "EntityV3System",
    "EntityV3SystemDatadog",
    "EntityV3SystemKind",
    "EntityV3SystemSpec",
    "IncludeType",
    "JSONAPIErrorItem",
    "JSONAPIErrorItemSource",
    "JSONAPIErrorResponse",
    "KindAttributes",
    "KindData",
    "KindMetadata",
    "KindObj",
    "KindResponseMeta",
    "ListAPIsResponse",
    "ListAPIsResponseData",
    "ListAPIsResponseDataAttributes",
    "ListAPIsResponseMeta",
    "ListAPIsResponseMetaPagination",
    "ListCampaignsResponse",
    "ListEntityCatalogResponse",
    "ListEntityCatalogResponseIncludedItem",
    "ListEntityCatalogResponseLinks",
    "ListKindCatalogResponse",
    "ListRelationCatalogResponse",
    "ListRelationCatalogResponseLinks",
    "ListRulesResponse",
    "ListRulesResponseDataItem",
    "ListRulesResponseLinks",
    "ListScorecardScoresMeta",
    "ListScorecardScoresResponse",
    "ListScorecardsResponse",
    "OpenAPIEndpoint",
    "OpenAPIFile",
    "OutcomeType",
    "OutcomesBatchAttributes",
    "OutcomesBatchRequest",
    "OutcomesBatchRequestData",
    "OutcomesBatchRequestItem",
    "OutcomesBatchResponse",
    "OutcomesBatchResponseAttributes",
    "OutcomesBatchResponseMeta",
    "OutcomesBatchType",
    "OutcomesResponse",
    "OutcomesResponseDataItem",
    "OutcomesResponseIncludedItem",
    "OutcomesResponseIncludedRuleAttributes",
    "OutcomesResponseLinks",
    "PaginatedResponseMeta",
    "PreviewEntityResponseData",
    "RelationAttributes",
    "RelationEntity",
    "RelationIncludeType",
    "RelationMeta",
    "RelationRelationships",
    "RelationResponse",
    "RelationResponseMeta",
    "RelationResponseType",
    "RelationToEntity",
    "RelationType",
    "RelationshipItem",
    "RelationshipToOutcome",
    "RelationshipToOutcomeData",
    "RelationshipToRule",
    "RelationshipToRuleData",
    "RelationshipToRuleDataObject",
    "RuleAttributes",
    "RuleAttributesRequest",
    "RuleOutcomeRelationships",
    "RuleType",
    "ScorecardListResponseAttributes",
    "ScorecardListResponseData",
    "ScorecardListType",
    "ScorecardScoreAttributes",
    "ScorecardScoreData",
    "ScorecardScoreDataType",
    "ScorecardScoreRelationshipData",
    "ScorecardScoreRelationshipItem",
    "ScorecardScoreRelationships",
    "ScorecardScoresAggregation",
    "ScorecardType",
    "ServiceDefinitionCreateResponse",
    "ServiceDefinitionData",
    "ServiceDefinitionDataAttributes",
    "ServiceDefinitionGetResponse",
    "ServiceDefinitionMeta",
    "ServiceDefinitionMetaWarnings",
    "ServiceDefinitionSchema",
    "ServiceDefinitionSchemaVersions",
    "ServiceDefinitionV1",
    "ServiceDefinitionV1Contact",
    "ServiceDefinitionV1Info",
    "ServiceDefinitionV1Integrations",
    "ServiceDefinitionV1Org",
    "ServiceDefinitionV1Resource",
    "ServiceDefinitionV1ResourceType",
    "ServiceDefinitionV1Version",
    "ServiceDefinitionV2",
    "ServiceDefinitionV2Contact",
    "ServiceDefinitionV2Doc",
    "ServiceDefinitionV2Dot1",
    "ServiceDefinitionV2Dot1Contact",
    "ServiceDefinitionV2Dot1Email",
    "ServiceDefinitionV2Dot1EmailType",
    "ServiceDefinitionV2Dot1Integrations",
    "ServiceDefinitionV2Dot1Link",
    "ServiceDefinitionV2Dot1LinkType",
    "ServiceDefinitionV2Dot1MSTeams",
    "ServiceDefinitionV2Dot1MSTeamsType",
    "ServiceDefinitionV2Dot1Opsgenie",
    "ServiceDefinitionV2Dot1OpsgenieRegion",
    "ServiceDefinitionV2Dot1Pagerduty",
    "ServiceDefinitionV2Dot1Slack",
    "ServiceDefinitionV2Dot1SlackType",
    "ServiceDefinitionV2Dot1Version",
    "ServiceDefinitionV2Dot2",
    "ServiceDefinitionV2Dot2Contact",
    "ServiceDefinitionV2Dot2Integrations",
    "ServiceDefinitionV2Dot2Link",
    "ServiceDefinitionV2Dot2Opsgenie",
    "ServiceDefinitionV2Dot2OpsgenieRegion",
    "ServiceDefinitionV2Dot2Pagerduty",
    "ServiceDefinitionV2Dot2Version",
    "ServiceDefinitionV2Email",
    "ServiceDefinitionV2EmailType",
    "ServiceDefinitionV2Integrations",
    "ServiceDefinitionV2Link",
    "ServiceDefinitionV2LinkType",
    "ServiceDefinitionV2MSTeams",
    "ServiceDefinitionV2MSTeamsType",
    "ServiceDefinitionV2Opsgenie",
    "ServiceDefinitionV2OpsgenieRegion",
    "ServiceDefinitionV2Repo",
    "ServiceDefinitionV2Slack",
    "ServiceDefinitionV2SlackType",
    "ServiceDefinitionV2Version",
    "ServiceDefinitionsCreateRequest",
    "ServiceDefinitionsListResponse",
    "State",
    "UpdateCampaignRequest",
    "UpdateCampaignRequestAttributes",
    "UpdateCampaignRequestData",
    "UpdateOpenAPIResponse",
    "UpdateOpenAPIResponseAttributes",
    "UpdateOpenAPIResponseData",
    "UpdateOutcomesAsyncAttributes",
    "UpdateOutcomesAsyncRequest",
    "UpdateOutcomesAsyncRequestData",
    "UpdateOutcomesAsyncRequestItem",
    "UpdateOutcomesAsyncType",
    "UpdateRuleRequest",
    "UpdateRuleRequestData",
    "UpdateRuleResponse",
    "UpdateRuleResponseData",
    "UpsertCatalogEntityRequest",
    "UpsertCatalogEntityResponse",
    "UpsertCatalogEntityResponseIncludedItem",
    "UpsertCatalogKindRequest",
    "UpsertCatalogKindResponse",
]
