# CHANGELOG

## 2.64.0/2026-12-17

### Fixed
* Document cloud configuration read permissions on entity prerequisite endpoints [#4702](https://github.com/DataDog/datadog-api-client-python/pull/4702)
* Add from and to query parameters to AggregateCases [#4686](https://github.com/DataDog/datadog-api-client-python/pull/4686)
* Bump minimum aiosonic version to 1.2.0 [#4673](https://github.com/DataDog/datadog-api-client-python/pull/4673)
* Make name optional in APIKeyUpdateAttributes [#4663](https://github.com/DataDog/datadog-api-client-python/pull/4663)
* Use JSONAPIErrorResponse for 400 and 404 responses on key and token endpoints [#4656](https://github.com/DataDog/datadog-api-client-python/pull/4656)
* Align API key and service account token request schemas with keys-public [#4655](https://github.com/DataDog/datadog-api-client-python/pull/4655)
* Document 409 Conflict on CreateRUMApplication [#4632](https://github.com/DataDog/datadog-api-client-python/pull/4632)
* Update RUM Performance Timeseries docs [#4627](https://github.com/DataDog/datadog-api-client-python/pull/4627)
* Document more Application Security WAF behaviour as served [#4625](https://github.com/DataDog/datadog-api-client-python/pull/4625)
* Remove a stray space in the RetentionFilterWithoutAttributes description [#4607](https://github.com/DataDog/datadog-api-client-python/pull/4607)
* Document 400 on the WAF policy DELETE for Datadog-managed policies [#4606](https://github.com/DataDog/datadog-api-client-python/pull/4606)
* Remove ListMetricMetadata 5xx responses and qualify omitted metrics [#4605](https://github.com/DataDog/datadog-api-client-python/pull/4605)
* Publish dem_journey_write on RUM operation strong link writes [#4595](https://github.com/DataDog/datadog-api-client-python/pull/4595)
* Document 500 and 503 responses for ListMetricMetadata [#4591](https://github.com/DataDog/datadog-api-client-python/pull/4591)
* Fix x-permission on critical asset operations [#4589](https://github.com/DataDog/datadog-api-client-python/pull/4589)
* Fix AsyncApiClient.__aexit__ connection cleanup in Python client [#4582](https://github.com/DataDog/datadog-api-client-python/pull/4582)
* Add recurrence.end and deprecate until in Synthetics downtime response [#4550](https://github.com/DataDog/datadog-api-client-python/pull/4550)
* Fix validate response organization UUID drift [#4543](https://github.com/DataDog/datadog-api-client-python/pull/4543)
* Fix inaccurate RUM API descriptions and examples [#4533](https://github.com/DataDog/datadog-api-client-python/pull/4533)
* Document postmortem attachment cells as Notebooks API cells [#4526](https://github.com/DataDog/datadog-api-client-python/pull/4526)
* Add per-site On-Call host note to On-Call Paging API intro [#4525](https://github.com/DataDog/datadog-api-client-python/pull/4525)
* Fix Containers, Container Images and Processes response schemas to match live responses [#4522](https://github.com/DataDog/datadog-api-client-python/pull/4522)
* Add operation and execution_context RUM retention filter event types [#4519](https://github.com/DataDog/datadog-api-client-python/pull/4519)
* Document the SIEM Entities permissions of the integration config endpoints [#4505](https://github.com/DataDog/datadog-api-client-python/pull/4505)
* Use JSONAPIErrorResponse for 429 TooManyRequestsResponse schemas [#4492](https://github.com/DataDog/datadog-api-client-python/pull/4492)
* Fix OpenAPI spec drift on ListEntityRiskScores [#4476](https://github.com/DataDog/datadog-api-client-python/pull/4476)
* Fix listSecurityMonitoringRules response drift [#4471](https://github.com/DataDog/datadog-api-client-python/pull/4471)
* Fix the 403 response schema for feature flag history [#4446](https://github.com/DataDog/datadog-api-client-python/pull/4446)

### Changed
* Add expiry to AI Gateway model groups [#4694](https://github.com/DataDog/datadog-api-client-python/pull/4694)
* Document template_id on Work Management Jira and ServiceNow ticket creation [#4642](https://github.com/DataDog/datadog-api-client-python/pull/4642)
* Update Work Management project settings and automation rules for integration templates [#4641](https://github.com/DataDog/datadog-api-client-python/pull/4641)
* Document actions permission and remove blocking attribute on CSM Threats agent rules [#4628](https://github.com/DataDog/datadog-api-client-python/pull/4628)
* Document 404 response of GetRumQuotaConfig [#4626](https://github.com/DataDog/datadog-api-client-python/pull/4626)
* Document the 10,000-group limit for RUM aggregate group-by [#4617](https://github.com/DataDog/datadog-api-client-python/pull/4617)
* Allow changing an AI Gateway budget's scope [#4614](https://github.com/DataDog/datadog-api-client-python/pull/4614)
* [WIF-195] Generate the standard-library-only Go auth/oidc/token package [#4603](https://github.com/DataDog/datadog-api-client-python/pull/4603)
* Graduate Agent Observability custom evaluator config endpoints to /api/v2 [#4570](https://github.com/DataDog/datadog-api-client-python/pull/4570)
* Fix arm-api spec drift for ServerlessFunctionCode asset type and SBOM metadata bom-ref [#4567](https://github.com/DataDog/datadog-api-client-python/pull/4567)
* Type RUM application IDs as UUID [#4556](https://github.com/DataDog/datadog-api-client-python/pull/4556)
* Add time windows and projection to cost recommendations search [#4539](https://github.com/DataDog/datadog-api-client-python/pull/4539)
* Document Application Security WAF custom rules, exclusion filters and policies as served [#4486](https://github.com/DataDog/datadog-api-client-python/pull/4486)
* Mark RUM source maps endpoints as stable and opt-in into pup [#4469](https://github.com/DataDog/datadog-api-client-python/pull/4469)
* Enable RUM managed archives and retention quotas BDD scenarios [#4468](https://github.com/DataDog/datadog-api-client-python/pull/4468)
* Uppercase RUM acronym in tags, operationIds and schemas [#4381](https://github.com/DataDog/datadog-api-client-python/pull/4381)

### Added
* Add dynamic_recipients to Monitor Notification Rule [#4693](https://github.com/DataDog/datadog-api-client-python/pull/4693)
* Promote team hierarchy members endpoint to general availability [#4691](https://github.com/DataDog/datadog-api-client-python/pull/4691)
* Add xsiam destination to Observability Pipelines spec [#4690](https://github.com/DataDog/datadog-api-client-python/pull/4690)
* Add metric tag aggregation rule and estimate endpoints in preview [#4689](https://github.com/DataDog/datadog-api-client-python/pull/4689)
* Add request header selection to Observability Pipelines HTTP server and OpenTelemetry sources [#4687](https://github.com/DataDog/datadog-api-client-python/pull/4687)
* Document On-Call team routing transformations [#4685](https://github.com/DataDog/datadog-api-client-python/pull/4685)
* Add AI Guard filter type to APM retention filters [#4677](https://github.com/DataDog/datadog-api-client-python/pull/4677)
* Add Preview Fleet Automation configuration policy v2 API [#4674](https://github.com/DataDog/datadog-api-client-python/pull/4674)
* Add Integration Accounts v2 API for Azure OpenAI [#4669](https://github.com/DataDog/datadog-api-client-python/pull/4669)
* Document recommendation in the deployment gate evaluation result [#4668](https://github.com/DataDog/datadog-api-client-python/pull/4668)
* Document hosts resource in APIKeyResponseIncludedItem [#4662](https://github.com/DataDog/datadog-api-client-python/pull/4662)
* Add Telemetry Quotas API in Preview [#4654](https://github.com/DataDog/datadog-api-client-python/pull/4654)
* Add Application Security API data scanner endpoints in Preview [#4649](https://github.com/DataDog/datadog-api-client-python/pull/4649)
* Move Entity Risks /contributors endpoint into preview [#4648](https://github.com/DataDog/datadog-api-client-python/pull/4648)
* publish saved-filter archive API [#4647](https://github.com/DataDog/datadog-api-client-python/pull/4647)
* Add attributes on work item create and sync insight and custom attribute enums [#4646](https://github.com/DataDog/datadog-api-client-python/pull/4646)
* Add Integration Accounts v2 API for OpenAI Audit Logs [#4644](https://github.com/DataDog/datadog-api-client-python/pull/4644)
* Add GeoIP processing configuration endpoints [#4639](https://github.com/DataDog/datadog-api-client-python/pull/4639)
* Add the get remediation group endpoint as unstable [#4631](https://github.com/DataDog/datadog-api-client-python/pull/4631)
* Document root causes in the deployment gate evaluation result [#4630](https://github.com/DataDog/datadog-api-client-python/pull/4630)
* Make Event Pipelines API public with BDD scenarios [#4621](https://github.com/DataDog/datadog-api-client-python/pull/4621)
* Add AI Gateway budget restriction policies and private usage [#4619](https://github.com/DataDog/datadog-api-client-python/pull/4619)
* Declare work item fields, timeline content and statuses endpoint [#4611](https://github.com/DataDog/datadog-api-client-python/pull/4611)
* Add default_work_type_id to Work Management project schemas [#4610](https://github.com/DataDog/datadog-api-client-python/pull/4610)
* Add intake mapping workload capabilities and AWS intake mapping update endpoint [#4608](https://github.com/DataDog/datadog-api-client-python/pull/4608)
* Add Code Security to the Sensitive Data Scanner target group routes [#4600](https://github.com/DataDog/datadog-api-client-python/pull/4600)
* Publish the Bits Security Analyst global knowledge API [#4594](https://github.com/DataDog/datadog-api-client-python/pull/4594)
* Publish the Bits Security Analyst situational knowledge API [#4593](https://github.com/DataDog/datadog-api-client-python/pull/4593)
* Publish the Bits Security Analyst skills API [#4592](https://github.com/DataDog/datadog-api-client-python/pull/4592)
* Add retirement_date to AI Gateway model metadata [#4588](https://github.com/DataDog/datadog-api-client-python/pull/4588)
* Promote list and get On-Call teams operations to public [#4584](https://github.com/DataDog/datadog-api-client-python/pull/4584)
* Add fallback status codes to AI Gateway routing rules [#4583](https://github.com/DataDog/datadog-api-client-python/pull/4583)
* Add AWS managed policy validation endpoint [#4581](https://github.com/DataDog/datadog-api-client-python/pull/4581)
* Add metadata to LLMObsSpanEvaluationMetric [#4579](https://github.com/DataDog/datadog-api-client-python/pull/4579)
* Add intake mapping workload capabilities and AWS intake mapping update endpoint [#4578](https://github.com/DataDog/datadog-api-client-python/pull/4578)
* New endpoints for finding notification rules [#4577](https://github.com/DataDog/datadog-api-client-python/pull/4577)
* Add the cost recommendations aggregate endpoint [#4572](https://github.com/DataDog/datadog-api-client-python/pull/4572)
* Add Create a saved filter and List saved filters endpoints [#4563](https://github.com/DataDog/datadog-api-client-python/pull/4563)
* Add optional UI rendering metadata for Observability Pipelines [#4561](https://github.com/DataDog/datadog-api-client-python/pull/4561)
* Add the GPU Benchmarks API in Preview [#4555](https://github.com/DataDog/datadog-api-client-python/pull/4555)
* Add assertVideoPlaying as a new Synthetics browser step type [#4547](https://github.com/DataDog/datadog-api-client-python/pull/4547)
* Add cloud_run_job and cloud_run_worker_pool to GCP monitored resource types [#4545](https://github.com/DataDog/datadog-api-client-python/pull/4545)
* Add log coverage to Cloud SIEM batch migration resources [#4541](https://github.com/DataDog/datadog-api-client-python/pull/4541)
* Update documentation for Observability Pipelines CrowdStrike FDR visibility timeout setting [#4538](https://github.com/DataDog/datadog-api-client-python/pull/4538)
* Add new attributes to Bits Security Analyst investigations [#4536](https://github.com/DataDog/datadog-api-client-python/pull/4536)
* Generate Pup action execution policy commands [#4532](https://github.com/DataDog/datadog-api-client-python/pull/4532)
* Add periodic Kubernetes cluster autoscaling recommendations to public SDKs [#4531](https://github.com/DataDog/datadog-api-client-python/pull/4531)
* Add run_as to v2 downtime create/update and return it as user principals [#4527](https://github.com/DataDog/datadog-api-client-python/pull/4527)
* Document variants and Terraform attribution on feature flag updates [#4523](https://github.com/DataDog/datadog-api-client-python/pull/4523)
* Add Terraform ownership status to Feature Flags environment responses [#4517](https://github.com/DataDog/datadog-api-client-python/pull/4517)
* Add bundle_config.enabled to Monitor Notification Rule [#4514](https://github.com/DataDog/datadog-api-client-python/pull/4514)
* Publish stable RUM session timeseries API with Code Exec and Pup [#4507](https://github.com/DataDog/datadog-api-client-python/pull/4507)
* Promote the RUM retention filter suggestions API from private to public [#4487](https://github.com/DataDog/datadog-api-client-python/pull/4487)
* Add AI Guard to the Sensitive Data Scanner target group routes [#4470](https://github.com/DataDog/datadog-api-client-python/pull/4470)
* Document generated metrics in the Get a list of metrics response [#4456](https://github.com/DataDog/datadog-api-client-python/pull/4456)
* Add score direction to Agent Observability experiment metrics [#4435](https://github.com/DataDog/datadog-api-client-python/pull/4435)
* Add Integration Accounts v2 API for OpenAI Model Inference [#4424](https://github.com/DataDog/datadog-api-client-python/pull/4424)
* Add Integration Accounts v2 API for OpenAI Usage and Costs [#4423](https://github.com/DataDog/datadog-api-client-python/pull/4423)
* Add ListMetricMetadata endpoint GET /api/v2/metrics/metadata as a preview [#4401](https://github.com/DataDog/datadog-api-client-python/pull/4401)
* Add Bits Security Analyst investigation create endpoint [#4390](https://github.com/DataDog/datadog-api-client-python/pull/4390)
* Add bits_deployment_analysis Deployment Gates rule type [#4352](https://github.com/DataDog/datadog-api-client-python/pull/4352)
* Add project_filter_configs to v2 GCP API [#4323](https://github.com/DataDog/datadog-api-client-python/pull/4323)
* Document Feature Flag updates and approvals [#4316](https://github.com/DataDog/datadog-api-client-python/pull/4316)

### Removed
* Remove retired Usage Metering hourly and custom reports endpoints [#4659](https://github.com/DataDog/datadog-api-client-python/pull/4659)
* Remove deprecated Change Management API [#4566](https://github.com/DataDog/datadog-api-client-python/pull/4566)

### Deprecated
* Move the sunset of the legacy Workload Protection agent rule read endpoints to 2026-12-16 [#4580](https://github.com/DataDog/datadog-api-client-python/pull/4580)
* Retain deprecated per-run alerting fields and document enablement [#4549](https://github.com/DataDog/datadog-api-client-python/pull/4549)

## 2.63.0/2026-12-08

### Fixed
* Support AWS and Azure execution policy models [#4513](https://github.com/DataDog/datadog-api-client-python/pull/4513)
* Allow implicit set keys in UpdateDatastoreItem item_changes [#4509](https://github.com/DataDog/datadog-api-client-python/pull/4509)
* Correct IoC Explorer error response schemas [#4503](https://github.com/DataDog/datadog-api-client-python/pull/4503)
* Clarify scan-size estimation for Create an Archive Search [#4501](https://github.com/DataDog/datadog-api-client-python/pull/4501)
* Clarify scan-size estimation in the Archive Search overview [#4500](https://github.com/DataDog/datadog-api-client-python/pull/4500)
* Match postmortem template timestamp fields to the API response [#4499](https://github.com/DataDog/datadog-api-client-python/pull/4499)
* Fix advertised Journey API permissions [#4498](https://github.com/DataDog/datadog-api-client-python/pull/4498)
* CCM Align budget identifiers and nested anomaly validation [#4475](https://github.com/DataDog/datadog-api-client-python/pull/4475)
* Enable RUM teams ownership BDD scenarios and drop unreachable batch 409 [#4465](https://github.com/DataDog/datadog-api-client-python/pull/4465)
* Document type measure for RUM aggregate sort and same type computes [#4461](https://github.com/DataDog/datadog-api-client-python/pull/4461)
* Document permissions for Workload Protection agent rule and policy endpoints [#4439](https://github.com/DataDog/datadog-api-client-python/pull/4439)
* Document historical job definition fields returned by SIEM historical jobs API [#4437](https://github.com/DataDog/datadog-api-client-python/pull/4437)
* Add hasCase and cases to security signal triage update response [#4436](https://github.com/DataDog/datadog-api-client-python/pull/4436)
* Fix Cloud Cost Management commitments response schemas [#4434](https://github.com/DataDog/datadog-api-client-python/pull/4434)
* Improve token descriptions for Claude Compliance, ChatGPT Enterprise, and OpenAI Codex [#4431](https://github.com/DataDog/datadog-api-client-python/pull/4431)
* Document permissions on Product Analytics audience operations [#4430](https://github.com/DataDog/datadog-api-client-python/pull/4430)
* Fix Work Management API permission metadata [#4418](https://github.com/DataDog/datadog-api-client-python/pull/4418)
* Document extra fields in cost recommendations [#4417](https://github.com/DataDog/datadog-api-client-python/pull/4417)
* Add RUM API permissions for operation strong links and sdk remote config [#4407](https://github.com/DataDog/datadog-api-client-python/pull/4407)
* Document RUM retention filter metadata and undo created filters in BDD tests [#4405](https://github.com/DataDog/datadog-api-client-python/pull/4405)
* Mark metric volume attributes as nullable in ListVolumesByMetricName [#4399](https://github.com/DataDog/datadog-api-client-python/pull/4399)
* Fix CSM Threats agent rule error response schemas [#4398](https://github.com/DataDog/datadog-api-client-python/pull/4398)
* Document QueryAggregatedLongTasks input bounds and response types [#4396](https://github.com/DataDog/datadog-api-client-python/pull/4396)
* Document QueryAggregatedWaterfall input bounds and response caps [#4395](https://github.com/DataDog/datadog-api-client-python/pull/4395)
* Document rum-query insight criteria bounds [#4384](https://github.com/DataDog/datadog-api-client-python/pull/4384)
* Fix 400 and 404 error schemas for Integration Accounts v2 APIs [#4378](https://github.com/DataDog/datadog-api-client-python/pull/4378)
* Document Custom Costs ai_provider, preview reason and error format [#4373](https://github.com/DataDog/datadog-api-client-python/pull/4373)
* Allow null fields in the GetMetricMetadata response [#4369](https://github.com/DataDog/datadog-api-client-python/pull/4369)
* Document the required Seats API user access scope [#4367](https://github.com/DataDog/datadog-api-client-python/pull/4367)
* Align Tag Rules API documentation with backend behavior [#4348](https://github.com/DataDog/datadog-api-client-python/pull/4348)
* Use a valid PNG in status page image examples [#4342](https://github.com/DataDog/datadog-api-client-python/pull/4342)
* Add missing fields to OCI tenancy config response schema [#4319](https://github.com/DataDog/datadog-api-client-python/pull/4319)
* Document 409 Conflict response on Logs Pipelines write endpoints [#4317](https://github.com/DataDog/datadog-api-client-python/pull/4317)
* Document cost onboarding fields and fix timestamp and query schemas [#4307](https://github.com/DataDog/datadog-api-client-python/pull/4307)
* Correct Observability Pipelines schema drift [#4280](https://github.com/DataDog/datadog-api-client-python/pull/4280)
* Fix On-Call notification channel response metadata [#4277](https://github.com/DataDog/datadog-api-client-python/pull/4277)
* Fix GetBudget error response schema to JSONAPI errors [#4269](https://github.com/DataDog/datadog-api-client-python/pull/4269)
* Fix rum-audience-management spec drift against service behavior [#4267](https://github.com/DataDog/datadog-api-client-python/pull/4267)
* Fix GetCommitments CommitmentList response schema [#4263](https://github.com/DataDog/datadog-api-client-python/pull/4263)
* Fix LLM Obs custom evaluator provider names and add deterministic provider [#4257](https://github.com/DataDog/datadog-api-client-python/pull/4257)
* Fix request examples and document request validation for cost recommendations search [#4256](https://github.com/DataDog/datadog-api-client-python/pull/4256)
* Document RUM-based metrics API behavior and constraints [#4248](https://github.com/DataDog/datadog-api-client-python/pull/4248)
* Fix Feature Flags variant request and response schemas [#4246](https://github.com/DataDog/datadog-api-client-python/pull/4246)
* Document errors and page size limits for cost recommendations search [#4239](https://github.com/DataDog/datadog-api-client-python/pull/4239)
* Document RUM applications, events and aggregate endpoints [#4233](https://github.com/DataDog/datadog-api-client-python/pull/4233)
* Use WIF URLs for cloud authentication mappings [#4229](https://github.com/DataDog/datadog-api-client-python/pull/4229)
* Do not default metric aggregation in API clients [#4224](https://github.com/DataDog/datadog-api-client-python/pull/4224)
* Align RUM operations spec with responses [#4223](https://github.com/DataDog/datadog-api-client-python/pull/4223)
* Fix GetTraceByID include_fields example to use resource instead of resource_name [#4217](https://github.com/DataDog/datadog-api-client-python/pull/4217)
* Fix static analysis analyze request and custom rule response spec drift [#4214](https://github.com/DataDog/datadog-api-client-python/pull/4214)
* Align RUM applications and events spec with responses [#4208](https://github.com/DataDog/datadog-api-client-python/pull/4208)
* Document sourcemaps symbol_type and debug_id lookup [#4207](https://github.com/DataDog/datadog-api-client-python/pull/4207)
* Add missing Org Connection connection types to API specs  [#4204](https://github.com/DataDog/datadog-api-client-python/pull/4204)
* Document role template permission relationship in List Role Templates API  [#4202](https://github.com/DataDog/datadog-api-client-python/pull/4202)
* Document Processes API time window, retention, and filter semantics [#4188](https://github.com/DataDog/datadog-api-client-python/pull/4188)
* Fix NDM listdevices response spec drift [#4181](https://github.com/DataDog/datadog-api-client-python/pull/4181)
* Correct logs search maximum page size to 5000 [#4175](https://github.com/DataDog/datadog-api-client-python/pull/4175)
* Document missing response fields for the v1 Query timeseries points endpoint [#4174](https://github.com/DataDog/datadog-api-client-python/pull/4174)
* Document requestId in v1 logs search responses [#4166](https://github.com/DataDog/datadog-api-client-python/pull/4166)
* Validate all source map response kinds with exclusive variants [#4159](https://github.com/DataDog/datadog-api-client-python/pull/4159)
* Accept WASM and Portable PDB source map kinds [#4158](https://github.com/DataDog/datadog-api-client-python/pull/4158)
* Remove discriminator and anyOf usage [#4151](https://github.com/DataDog/datadog-api-client-python/pull/4151)
* Fix documented permissions for AWS CCM config mutations [#4148](https://github.com/DataDog/datadog-api-client-python/pull/4148)

### Added
* Add results_url to the Archive Search response [#4506](https://github.com/DataDog/datadog-api-client-python/pull/4506)
* Document the lifecycle include of the error tracking issue API [#4495](https://github.com/DataDog/datadog-api-client-python/pull/4495)
* Document the cloud VM grouping definition in the search remediation groups endpoint [#4493](https://github.com/DataDog/datadog-api-client-python/pull/4493)
* Document Deployment Gates rule evidence fields and ignore internal request fields [#4483](https://github.com/DataDog/datadog-api-client-python/pull/4483)
* Add Code Security IaC custom rules Public API [#4482](https://github.com/DataDog/datadog-api-client-python/pull/4482)
* Add preview Custom OIDC intake mapping APIs [#4480](https://github.com/DataDog/datadog-api-client-python/pull/4480)
* Add `cud_metadata_config` to Google Cloud Usage Cost config create and update requests [#4477](https://github.com/DataDog/datadog-api-client-python/pull/4477)
* Document insights on Case Management work item create and read [#4472](https://github.com/DataDog/datadog-api-client-python/pull/4472)
* Add AI Gateway model update and delete endpoints that take the canonical ID as a query parameter [#4455](https://github.com/DataDog/datadog-api-client-python/pull/4455)
* Add subject authorization settings to Feature Flag environments [#4454](https://github.com/DataDog/datadog-api-client-python/pull/4454)
* Remove the cloud VM grouping definition and document owners in the search remediation groups docs [#4445](https://github.com/DataDog/datadog-api-client-python/pull/4445)
* Add AI Gateway model pricing endpoints that take the canonical ID as a query parameter [#4444](https://github.com/DataDog/datadog-api-client-python/pull/4444)
* Mark Deployment Gates API endpoints as stable [#4442](https://github.com/DataDog/datadog-api-client-python/pull/4442)
* Add pagination to the Agent Health issues API and promote it to general availability [#4440](https://github.com/DataDog/datadog-api-client-python/pull/4440)
* Add Integration Accounts v2 API for GitHub Costs [#4432](https://github.com/DataDog/datadog-api-client-python/pull/4432)
* Document rate-limit headers on the shared 429 responses [#4429](https://github.com/DataDog/datadog-api-client-python/pull/4429)
* Add the search remediation groups endpoint as unstable [#4422](https://github.com/DataDog/datadog-api-client-python/pull/4422)
* Document denied_environments in the saved-filter 403 [#4415](https://github.com/DataDog/datadog-api-client-python/pull/4415)
* Add Model Lab project owner endpoints [#4413](https://github.com/DataDog/datadog-api-client-python/pull/4413)
* Add VRL sample and DD logs route name [#4412](https://github.com/DataDog/datadog-api-client-python/pull/4412)
* Add CrowdStrike FDR source to Observability Pipelines [#4411](https://github.com/DataDog/datadog-api-client-python/pull/4411)
* Add platform_settings.snowflake.warehouse to data quality monitor options [#4410](https://github.com/DataDog/datadog-api-client-python/pull/4410)
* Add Integration Accounts v2 API for Anthropic Usage and Costs [#4408](https://github.com/DataDog/datadog-api-client-python/pull/4408)
* Add optional color palette to scatterplot widget definition [#4406](https://github.com/DataDog/datadog-api-client-python/pull/4406)
* Publish HCP Terraform persona mapping API [#4403](https://github.com/DataDog/datadog-api-client-python/pull/4403)
* Add run_as to v2 downtime create/update and return it as user principals [#4402](https://github.com/DataDog/datadog-api-client-python/pull/4402)
* Add name to Observability Pipelines parse_grok include-based rules [#4400](https://github.com/DataDog/datadog-api-client-python/pull/4400)
* Document bucketing_mode on feature flag responses [#4397](https://github.com/DataDog/datadog-api-client-python/pull/4397)
* Add the bandit writes, lifecycle and policy history to the Experiments API [#4394](https://github.com/DataDog/datadog-api-client-python/pull/4394)
* Document rate-limit headers on the shared 429 responses [#4393](https://github.com/DataDog/datadog-api-client-python/pull/4393)
* Expose EVSI forecast context in experiment results [#4383](https://github.com/DataDog/datadog-api-client-python/pull/4383)
* Add Integration Accounts v2 API for Claude Compliance [#4380](https://github.com/DataDog/datadog-api-client-python/pull/4380)
* Add user outreach policy endpoints to the Bits Security Analyst API [#4379](https://github.com/DataDog/datadog-api-client-python/pull/4379)
* Add AWS IAM Identity Center entity context sync configurations [#4376](https://github.com/DataDog/datadog-api-client-python/pull/4376)
* Add Integration Accounts v2 API for CoreWeave [#4375](https://github.com/DataDog/datadog-api-client-python/pull/4375)
* Align the Agent Health issues list response schema with the implementation [#4371](https://github.com/DataDog/datadog-api-client-python/pull/4371)
* Add AI Gateway capture override permissions and hidden preview metadata [#4368](https://github.com/DataDog/datadog-api-client-python/pull/4368)
* Document mute fields in List indicators of compromise response [#4361](https://github.com/DataDog/datadog-api-client-python/pull/4361)
* Document AI Gateway policy visibility and safe membership updates [#4360](https://github.com/DataDog/datadog-api-client-python/pull/4360)
* Document AI Gateway budget, provider, and model catalog fields [#4359](https://github.com/DataDog/datadog-api-client-python/pull/4359)
* Add aastra job status and job duration fields to data-jobs monitor queries [#4356](https://github.com/DataDog/datadog-api-client-python/pull/4356)
* Document the SnoozeIssue preview endpoint for Error Tracking [#4354](https://github.com/DataDog/datadog-api-client-python/pull/4354)
* Add the bandit reads to the Experiments API [#4350](https://github.com/DataDog/datadog-api-client-python/pull/4350)
* Add per-flag coverage to Code Coverage summary responses [#4349](https://github.com/DataDog/datadog-api-client-python/pull/4349)
* Add Sensitive Data Scanner group endpoints for LLM Observability [#4346](https://github.com/DataDog/datadog-api-client-python/pull/4346)
* Document the GetIssueImpact preview endpoint for Error Tracking [#4345](https://github.com/DataDog/datadog-api-client-python/pull/4345)
* Add missing AI Gateway model operations [#4344](https://github.com/DataDog/datadog-api-client-python/pull/4344)
* Document oversized metric tag configuration errors [#4341](https://github.com/DataDog/datadog-api-client-python/pull/4341)
* Add dashboard archived_at timestamp to schema [#4340](https://github.com/DataDog/datadog-api-client-python/pull/4340)
* Register data product ownership routes privately [#4335](https://github.com/DataDog/datadog-api-client-python/pull/4335)
* Document min_cluster_size on LLM Observability topic discovery configs [#4334](https://github.com/DataDog/datadog-api-client-python/pull/4334)
* Add workload_hardening to security monitoring rule types [#4332](https://github.com/DataDog/datadog-api-client-python/pull/4332)
* Add POST /api/v2/on-call/pages/page_id/comments endpoint [#4329](https://github.com/DataDog/datadog-api-client-python/pull/4329)
* Accept native histogram types in metric tag configurations [#4328](https://github.com/DataDog/datadog-api-client-python/pull/4328)
* Expose Error Tracking usage in the billable summary [#4327](https://github.com/DataDog/datadog-api-client-python/pull/4327)
* Add experiment holdouts to the Experiments API [#4325](https://github.com/DataDog/datadog-api-client-python/pull/4325)
* Add the LLM Observability data source to monitor formula queries [#4324](https://github.com/DataDog/datadog-api-client-python/pull/4324)
* Add Integration Accounts v2 API for OpenAI Codex [#4322](https://github.com/DataDog/datadog-api-client-python/pull/4322)
* Add Integration Accounts v2 API for ChatGPT Enterprise [#4321](https://github.com/DataDog/datadog-api-client-python/pull/4321)
* Add Integration Accounts v2 API for Nebius Cloud [#4313](https://github.com/DataDog/datadog-api-client-python/pull/4313)
* Add endpoint to delete a Product Analytics user profile [#4312](https://github.com/DataDog/datadog-api-client-python/pull/4312)
* Document create-only usage quotas [#4308](https://github.com/DataDog/datadog-api-client-python/pull/4308)
* Add AI Gateway route permissions and safe editing [#4304](https://github.com/DataDog/datadog-api-client-python/pull/4304)
* Add Update Custom Costs file endpoint [#4302](https://github.com/DataDog/datadog-api-client-python/pull/4302)
* Add Agent Health issues list and get endpoints [#4301](https://github.com/DataDog/datadog-api-client-python/pull/4301)
* Document extra_tags in the AI Guard evaluate response [#4299](https://github.com/DataDog/datadog-api-client-python/pull/4299)
* Document anomaly_detection and end_to_end_acknowledgements in Observability Pipelines config [#4296](https://github.com/DataDog/datadog-api-client-python/pull/4296)
* Generate pup commands for security findings triage endpoints [#4295](https://github.com/DataDog/datadog-api-client-python/pull/4295)
* Add GitHub Action Connection support [#4294](https://github.com/DataDog/datadog-api-client-python/pull/4294)
* Publish usage quota lookup and include_descendants access control [#4293](https://github.com/DataDog/datadog-api-client-python/pull/4293)
* Add aastra job status and job duration fields to data-jobs monitor queries [#4291](https://github.com/DataDog/datadog-api-client-python/pull/4291)
* Point metrics API docs to the bulk list endpoint and fix parameter docs [#4290](https://github.com/DataDog/datadog-api-client-python/pull/4290)
* Align status page attributes with API responses [#4285](https://github.com/DataDog/datadog-api-client-python/pull/4285)
* Add preview Custom OIDC provider and persona mapping APIs [#4284](https://github.com/DataDog/datadog-api-client-python/pull/4284)
* Status Pages - Private pages API spec [#4283](https://github.com/DataDog/datadog-api-client-python/pull/4283)
* Publish Managed Archives API documentation [#4282](https://github.com/DataDog/datadog-api-client-python/pull/4282)
* Add AWS Secrets Manager support to Action Platform connections [#4281](https://github.com/DataDog/datadog-api-client-python/pull/4281)
* Add buffer options to Observability Pipelines datadog_metrics destination [#4279](https://github.com/DataDog/datadog-api-client-python/pull/4279)
* Add Bits AI Security Analyst investigations endpoints [#4278](https://github.com/DataDog/datadog-api-client-python/pull/4278)
* Make the AI Gateway configuration API public in Preview [#4274](https://github.com/DataDog/datadog-api-client-python/pull/4274)
* Add Heatgrid label formatting to dashboard OpenAPI spec [#4272](https://github.com/DataDog/datadog-api-client-python/pull/4272)
* Document Gateway provider permissions and saved restricted selections [#4268](https://github.com/DataDog/datadog-api-client-python/pull/4268)
* Add metric formula and function variable type for monitors [#4265](https://github.com/DataDog/datadog-api-client-python/pull/4265)
* Add rule_options to Monitor Notification Rule [#4262](https://github.com/DataDog/datadog-api-client-python/pull/4262)
* Add ai_provider to Custom Costs files [#4261](https://github.com/DataDog/datadog-api-client-python/pull/4261)
* Add customizable_content to On-Call Slack routing rule action [#4253](https://github.com/DataDog/datadog-api-client-python/pull/4253)
* Add AWS cloud authentication intake mapping endpoints [#4252](https://github.com/DataDog/datadog-api-client-python/pull/4252)
* Add resource_type_tag_filters to AWS metrics config [#4251](https://github.com/DataDog/datadog-api-client-python/pull/4251)
* Add Feature Flags change history list and CSV export endpoints [#4245](https://github.com/DataDog/datadog-api-client-python/pull/4245)
* Clarify monthly usage attribution month restriction [#4244](https://github.com/DataDog/datadog-api-client-python/pull/4244)
* Make rule version history endpoints GA [#4241](https://github.com/DataDog/datadog-api-client-python/pull/4241)
* Add Slack support to Execution Policy API [#4238](https://github.com/DataDog/datadog-api-client-python/pull/4238)
* Add Cloud SIEM rule proposal endpoints as unstable [#4235](https://github.com/DataDog/datadog-api-client-python/pull/4235)
* Add monitor notification rules write permission definition [#4232](https://github.com/DataDog/datadog-api-client-python/pull/4232)
* Add Custom Topology Map Widget [#4231](https://github.com/DataDog/datadog-api-client-python/pull/4231)
* Add visualization_layout to status page attributes [#4230](https://github.com/DataDog/datadog-api-client-python/pull/4230)
* Add recovery deadline and deletion slots to data deletion requests [#4228](https://github.com/DataDog/datadog-api-client-python/pull/4228)
* Add tag indexing rule exemption update endpoint [#4227](https://github.com/DataDog/datadog-api-client-python/pull/4227)
* Add Journey Paths widget definition [#4226](https://github.com/DataDog/datadog-api-client-python/pull/4226)
* Add POST /api/v2/on-call/pages/page_id/reroute endpoint [#4222](https://github.com/DataDog/datadog-api-client-python/pull/4222)
* Add rss_enabled to status page attributes [#4219](https://github.com/DataDog/datadog-api-client-python/pull/4219)
* Document AI Guard evaluation API [#4218](https://github.com/DataDog/datadog-api-client-python/pull/4218)
* Add users and role assignments includes to ListIncidentResponders [#4216](https://github.com/DataDog/datadog-api-client-python/pull/4216)
* Document tags field on update feature flag endpoint [#4213](https://github.com/DataDog/datadog-api-client-python/pull/4213)
* Publish temporary AI-credit grant request APIs in preview [#4212](https://github.com/DataDog/datadog-api-client-python/pull/4212)
* Add failure reason to historical job responses [#4211](https://github.com/DataDog/datadog-api-client-python/pull/4211)
* Add tag indexing rule exemptions list endpoint [#4210](https://github.com/DataDog/datadog-api-client-python/pull/4210)
* Add List, Cancel and Rehydrate Archive Search endpoints to the public API [#4209](https://github.com/DataDog/datadog-api-client-python/pull/4209)
* Add create_default_retention_filters to RUM application creation and document its 201 response [#4205](https://github.com/DataDog/datadog-api-client-python/pull/4205)
* Document team count in Update a Role API responses [#4201](https://github.com/DataDog/datadog-api-client-python/pull/4201)
* Add on-call GET pages endpoints [#4199](https://github.com/DataDog/datadog-api-client-python/pull/4199)
* Add ingestion_mode to ADX destination [#4198](https://github.com/DataDog/datadog-api-client-python/pull/4198)
* Expose recommended Sensitive Data Scanner suppressions [#4197](https://github.com/DataDog/datadog-api-client-python/pull/4197)
* Add samples to the Get error tracking issue endpoint [#4192](https://github.com/DataDog/datadog-api-client-python/pull/4192)
* Update team hierarchy members endpoint to preview [#4186](https://github.com/DataDog/datadog-api-client-python/pull/4186)
* Add list escalation policies endpoint [#4185](https://github.com/DataDog/datadog-api-client-python/pull/4185)
* Add spike protection processor to Observability Pipelines [#4180](https://github.com/DataDog/datadog-api-client-python/pull/4180)
* Add collect_service_quotas to AWS metrics config [#4178](https://github.com/DataDog/datadog-api-client-python/pull/4178)
* Add missing Teams response fields and pagination metadata [#4172](https://github.com/DataDog/datadog-api-client-python/pull/4172)
* publish PATCH saved filter API [#4165](https://github.com/DataDog/datadog-api-client-python/pull/4165)
* Add ServiceNow to Teams sync and team connections [#4164](https://github.com/DataDog/datadog-api-client-python/pull/4164)
* Add missing Amazon OpenSearch destination fields [#4163](https://github.com/DataDog/datadog-api-client-python/pull/4163)
* document agent health host issues endpoint [#4162](https://github.com/DataDog/datadog-api-client-python/pull/4162)
* Add executable and identifying_tags to process summary attributes [#4161](https://github.com/DataDog/datadog-api-client-python/pull/4161)
* Add Integration Accounts v2 API for Temporal Cloud OpenMetrics [#4160](https://github.com/DataDog/datadog-api-client-python/pull/4160)
* Promote usage quota pending limits to public unstable [#4154](https://github.com/DataDog/datadog-api-client-python/pull/4154)
* Publish derived metrics API documentation [#4153](https://github.com/DataDog/datadog-api-client-python/pull/4153)
* Add Cloud SIEM batch migration endpoints as unstable [#4149](https://github.com/DataDog/datadog-api-client-python/pull/4149)
* Scope Scorecards Outcomes Test And Document Pagination [#4147](https://github.com/DataDog/datadog-api-client-python/pull/4147)
* Document ListLLMObsPatternsTemplates endpoint [#4146](https://github.com/DataDog/datadog-api-client-python/pull/4146)
* Add team hierarchy members endpoint [#4145](https://github.com/DataDog/datadog-api-client-python/pull/4145)
* Add impact fields to tag indexing rule exemptions [#4144](https://github.com/DataDog/datadog-api-client-python/pull/4144)
* publish GetSavedFilter [#4143](https://github.com/DataDog/datadog-api-client-python/pull/4143)
* Add experiment protocol lifecycle operations [#4138](https://github.com/DataDog/datadog-api-client-python/pull/4138)
* Allow network device flows in dashboard formula queries [#4137](https://github.com/DataDog/datadog-api-client-python/pull/4137)
* Add Feature Flag list filters and pagination details [#4136](https://github.com/DataDog/datadog-api-client-python/pull/4136)
* Add generated metric aggregation option to Observability Pipelines [#4130](https://github.com/DataDog/datadog-api-client-python/pull/4130)
* Document debug ID lookup for JavaScript source maps [#4129](https://github.com/DataDog/datadog-api-client-python/pull/4129)
* Add azure_data_explorer destination to Observability Pipelines spec [#4124](https://github.com/DataDog/datadog-api-client-python/pull/4124)
* Add SQL rule fields to security monitoring rule queries [#4115](https://github.com/DataDog/datadog-api-client-python/pull/4115)
* Add on-call endpoints for overrides to the spec [#4109](https://github.com/DataDog/datadog-api-client-python/pull/4109)
* Add Org Groups endpoints to add and remove org group memberships [#4107](https://github.com/DataDog/datadog-api-client-python/pull/4107)

### Changed
* Make RUM Teams Ownership endpoints stable and opt into pup [#4462](https://github.com/DataDog/datadog-api-client-python/pull/4462)
* Clarify that Fleet Automation deployment file_path is relative to the Agent config directory [#4443](https://github.com/DataDog/datadog-api-client-python/pull/4443)
* Document missing AI Gateway control plane fields [#4441](https://github.com/DataDog/datadog-api-client-python/pull/4441)
* Document all-environment deployment gate API contract [#4433](https://github.com/DataDog/datadog-api-client-python/pull/4433)
* Improve Synthetics Code Execution discovery and search documentation  [#4420](https://github.com/DataDog/datadog-api-client-python/pull/4420)
* Declare historical metrics config write scope and release historical metrics endpoints [#4409](https://github.com/DataDog/datadog-api-client-python/pull/4409)
* Document external annotation attribution [#4366](https://github.com/DataDog/datadog-api-client-python/pull/4366)
* Document classified tier rules for AI Gateway routing rules [#4347](https://github.com/DataDog/datadog-api-client-python/pull/4347)
* Expose monthly resource usage in the public API [#4326](https://github.com/DataDog/datadog-api-client-python/pull/4326)
* Document estimate error responses and tag configuration 404 messages [#4318](https://github.com/DataDog/datadog-api-client-python/pull/4318)
* Document the metric name filter length limit on the list metrics endpoint [#4310](https://github.com/DataDog/datadog-api-client-python/pull/4310)
* Document tag indexing rule limits [#4292](https://github.com/DataDog/datadog-api-client-python/pull/4292)
* Remove preview notes from tag indexing rules endpoints [#4258](https://github.com/DataDog/datadog-api-client-python/pull/4258)
* Document empty meta in Sensitive Data Scanner responses [#4237](https://github.com/DataDog/datadog-api-client-python/pull/4237)
* Move CSM Ownership endpoints to /api/v2/security/ownership [#4236](https://github.com/DataDog/datadog-api-client-python/pull/4236)
* Rename Case Management notebook models [#4215](https://github.com/DataDog/datadog-api-client-python/pull/4215)
* Default logs archive compression to ZSTD [#4195](https://github.com/DataDog/datadog-api-client-python/pull/4195)
* Correct parameter limits and metric types for Get a list of metrics [#4187](https://github.com/DataDog/datadog-api-client-python/pull/4187)
* Add traces pipeline type to Observability Pipelines [#4173](https://github.com/DataDog/datadog-api-client-python/pull/4173)
* Rename DORA Metrics API section to Delivery Performance [#4131](https://github.com/DataDog/datadog-api-client-python/pull/4131)

### Deprecated
* Deprecate legacy Workload Protection agent rule read endpoints [#4438](https://github.com/DataDog/datadog-api-client-python/pull/4438)
* Deprecate np_rule_id on work item views [#4382](https://github.com/DataDog/datadog-api-client-python/pull/4382)
* Deprecate v1 key management endpoints [#4370](https://github.com/DataDog/datadog-api-client-python/pull/4370)
* Move metric bulk-tags endpoints sunset date to 2026-11-01 [#4242](https://github.com/DataDog/datadog-api-client-python/pull/4242)
* Deprecate V1 Post an event and drop the V2 category caveat [#4191](https://github.com/DataDog/datadog-api-client-python/pull/4191)
* Add deprecation notice for estimated usage types in Usage Metering API endpoints [#4176](https://github.com/DataDog/datadog-api-client-python/pull/4176)

### Removed
* Remove key and description from Feature Flags environment responses [#4374](https://github.com/DataDog/datadog-api-client-python/pull/4374)
* Make legacy Workload Protection agent rule write operations private [#4333](https://github.com/DataDog/datadog-api-client-python/pull/4333)
* Remove deprecated control_id from GovernanceControlDetectionAttributes [#4309](https://github.com/DataDog/datadog-api-client-python/pull/4309)
* Make legacy Workload Protection policy download private [#4288](https://github.com/DataDog/datadog-api-client-python/pull/4288)
* Remove deprecated metric bulk-tags endpoints from public docs and SDKs [#4250](https://github.com/DataDog/datadog-api-client-python/pull/4250)
* Convert the legacy SPA endpoints to private operations [#4156](https://github.com/DataDog/datadog-api-client-python/pull/4156)
* Mark Network Health Insights API as private [#4112](https://github.com/DataDog/datadog-api-client-python/pull/4112)
* Remove Salesforce Incidents API spec, tests, and private endpoints [#4017](https://github.com/DataDog/datadog-api-client-python/pull/4017)

## 2.62.0/2026-10-13

### Added
* Clarify JavaScript source map listing and pagination [#4127](https://github.com/DataDog/datadog-api-client-python/pull/4127)
* Document public Deployment Gate and rule evaluation endpoints [#4126](https://github.com/DataDog/datadog-api-client-python/pull/4126)
* Add Heatgrid dashboard widget support [#4123](https://github.com/DataDog/datadog-api-client-python/pull/4123)
* Mark Bits Investigation endpoints as stable [#4122](https://github.com/DataDog/datadog-api-client-python/pull/4122)
* Add endpoint to override the severity of security findings [#4119](https://github.com/DataDog/datadog-api-client-python/pull/4119)
* Include the matched shard in the SPA v2 response [#4118](https://github.com/DataDog/datadog-api-client-python/pull/4118)
* Add reroute_to_team action to On-Call team routing rules [#4117](https://github.com/DataDog/datadog-api-client-python/pull/4117)
* Add aggregate event-time configuration to Observability Pipelines [#4111](https://github.com/DataDog/datadog-api-client-python/pull/4111)
* Publish Cloud Cost Management cloud account listing [#4110](https://github.com/DataDog/datadog-api-client-python/pull/4110)
* Add AI Impact user activity endpoint [#4102](https://github.com/DataDog/datadog-api-client-python/pull/4102)
* Rename Patch a deployment event to Mark a deployment as failed by ID [#4101](https://github.com/DataDog/datadog-api-client-python/pull/4101)
* Promote Mark a deployment as failed by version endpoint to GA [#4100](https://github.com/DataDog/datadog-api-client-python/pull/4100)
* Document Supply Chain Firewall reports API [#4099](https://github.com/DataDog/datadog-api-client-python/pull/4099)
* Add compatibleVersion to security monitoring rule responses [#4097](https://github.com/DataDog/datadog-api-client-python/pull/4097)
* Add CI job logs intake API [#4095](https://github.com/DataDog/datadog-api-client-python/pull/4095)
* Add Archive Search endpoints to the public API [#4093](https://github.com/DataDog/datadog-api-client-python/pull/4093)
* Add SPA recommendations v2 endpoint [#4092](https://github.com/DataDog/datadog-api-client-python/pull/4092)
* Add dashboard experience type to API responses [#4091](https://github.com/DataDog/datadog-api-client-python/pull/4091)
* Extend Cloud Auth Config endpoints to support new GitHub provider [#4090](https://github.com/DataDog/datadog-api-client-python/pull/4090)
* Add case_stream to dashboard list stream sources [#4085](https://github.com/DataDog/datadog-api-client-python/pull/4085)
* Add metrics enrichment table processor to Observability Pipelines [#4084](https://github.com/DataDog/datadog-api-client-python/pull/4084)
* Add bits_ai_auto_investigate to synthetics test options [#4081](https://github.com/DataDog/datadog-api-client-python/pull/4081)
* Document `source` field in DataDeletionResponseItemAttributes [#4080](https://github.com/DataDog/datadog-api-client-python/pull/4080)
* Document Flink as a Confluent Cloud resource type [#4076](https://github.com/DataDog/datadog-api-client-python/pull/4076)
* Document recently updated entities endpoint and entity_type parameter [#4075](https://github.com/DataDog/datadog-api-client-python/pull/4075)
* Publish stable Experiments v2 APIs [#4072](https://github.com/DataDog/datadog-api-client-python/pull/4072)
* Document leak information on personal and service access tokens [#4069](https://github.com/DataDog/datadog-api-client-python/pull/4069)
* Increase Reference Tables Upsert/DeleteRows payload limit to 1 MiB [#4060](https://github.com/DataDog/datadog-api-client-python/pull/4060)
* add recipient_email and servicenow to team notification rule [#4057](https://github.com/DataDog/datadog-api-client-python/pull/4057)
* Document the meta object returned by Reference Tables Get rows by id [#4039](https://github.com/DataDog/datadog-api-client-python/pull/4039)
* Add support for general investigations to Bits Investigations trigger API [#4033](https://github.com/DataDog/datadog-api-client-python/pull/4033)
* Document managed prompt message placeholders [#4006](https://github.com/DataDog/datadog-api-client-python/pull/4006)

### Changed
* Document AI Impact user activity endpoint under DORA Metrics [#4121](https://github.com/DataDog/datadog-api-client-python/pull/4121)
* Document dashboard quality scores in usage APIs [#4108](https://github.com/DataDog/datadog-api-client-python/pull/4108)
* Update signalsDetected description to reflect risk-contributing signals [#4026](https://github.com/DataDog/datadog-api-client-python/pull/4026)

### Fixed
* Allow null default_value in governance control parameter definitions [#4120](https://github.com/DataDog/datadog-api-client-python/pull/4120)
* Remove bearer token auth from the CreateEvent intake endpoint [#4116](https://github.com/DataDog/datadog-api-client-python/pull/4116)
* Clarify the Archive Search tag description [#4103](https://github.com/DataDog/datadog-api-client-python/pull/4103)
* Fix Workload Protection policy creation success response to 201 Created [#4096](https://github.com/DataDog/datadog-api-client-python/pull/4096)
* Document DDSQL query permissions and OAuth scope [#4074](https://github.com/DataDog/datadog-api-client-python/pull/4074)
* Specify UUID format for Databricks Private Action Runner connection fields [#4062](https://github.com/DataDog/datadog-api-client-python/pull/4062)
* CCM Recommendations API - Re-add filter request attribute and fix sort examples [#4046](https://github.com/DataDog/datadog-api-client-python/pull/4046)
* Automation pipelines require ID in updates and use different request/response schemas [#3980](https://github.com/DataDog/datadog-api-client-python/pull/3980)
* RUM Rename feature to journey strong link to link in comments and desc [#3948](https://github.com/DataDog/datadog-api-client-python/pull/3948)
* Document missing limitations and 409 response for org disable endpoint [#3797](https://github.com/DataDog/datadog-api-client-python/pull/3797)

### Deprecated
* Deprecate Salesforce Incidents API endpoints [#4113](https://github.com/DataDog/datadog-api-client-python/pull/4113)

### Removed
* Retire the RUM aggregated signals and problems endpoint [#4077](https://github.com/DataDog/datadog-api-client-python/pull/4077)

## 2.61.0/2026-09-24

### Added
* Document Deployment Gate evaluation APIs [#4049](https://github.com/DataDog/datadog-api-client-python/pull/4049)
* Update GCP V2 API spec to support is_org_folder_resource_collection_enabled  [#4041](https://github.com/DataDog/datadog-api-client-python/pull/4041)
* allow billing read for ListQuotas GET endpoint [#4034](https://github.com/DataDog/datadog-api-client-python/pull/4034)
* Document run_as attribute and with_run_as param for downtime v2 API [#4027](https://github.com/DataDog/datadog-api-client-python/pull/4027)
* Add draft monitor permissions definition [#4021](https://github.com/DataDog/datadog-api-client-python/pull/4021)
* Add sensitivePrivileges field to Workflow Automation spec [#4020](https://github.com/DataDog/datadog-api-client-python/pull/4020)
* Document NDM device tag sources [#4013](https://github.com/DataDog/datadog-api-client-python/pull/4013)
* Document GetBudget response metadata [#4010](https://github.com/DataDog/datadog-api-client-python/pull/4010)
* LLMObs Document version-pinned prompt composition [#4005](https://github.com/DataDog/datadog-api-client-python/pull/4005)
* Add versioned prompt configuration [#4004](https://github.com/DataDog/datadog-api-client-python/pull/4004)
* Document OAuth v2 OIDC discovery endpoint [#4003](https://github.com/DataDog/datadog-api-client-python/pull/4003)
* Add prometheus remote write source and sink to obs-pipelines public api spec [#3999](https://github.com/DataDog/datadog-api-client-python/pull/3999)
* Allow up to three timeseries anomaly investigation results [#3998](https://github.com/DataDog/datadog-api-client-python/pull/3998)
* Security findings default and regular inbox rules API spec [#3996](https://github.com/DataDog/datadog-api-client-python/pull/3996)
* Add Integration Accounts v2 API for Snowflake [#3995](https://github.com/DataDog/datadog-api-client-python/pull/3995)
* Add downtime duration policy to Monitor Config Policy API spec [#3993](https://github.com/DataDog/datadog-api-client-python/pull/3993)
* Add overflow and metrics destinations, deprecate generate_datadog_metrics, add custom auth for http_client [#3992](https://github.com/DataDog/datadog-api-client-python/pull/3992)
* promote GET `/api/v2/on-call/schedules` to a public ListOnCallSchedules operation [#3991](https://github.com/DataDog/datadog-api-client-python/pull/3991)
* Add documentation for name filter query parameter in ListStatusPages [#3990](https://github.com/DataDog/datadog-api-client-python/pull/3990)
* Add embedded app widgets to the Dashboard API [#3986](https://github.com/DataDog/datadog-api-client-python/pull/3986)
* Support frontend annotation display blocks [#3985](https://github.com/DataDog/datadog-api-client-python/pull/3985)
* Accept the linear ticket creation target in security pipelines automation [#3984](https://github.com/DataDog/datadog-api-client-python/pull/3984)
* Add timeseries anomaly investigations API [#3976](https://github.com/DataDog/datadog-api-client-python/pull/3976)
* Add monitor IDs to deployment rules [#3974](https://github.com/DataDog/datadog-api-client-python/pull/3974)
* Change usage quotas public APIs to only required billing_edit [#3973](https://github.com/DataDog/datadog-api-client-python/pull/3973)
* Add `sensitive_data` and `serverless_function_code_vulnerability` to security finding notification API spec [#3972](https://github.com/DataDog/datadog-api-client-python/pull/3972)
* Add Integration Accounts v2 API for Databricks [#3968](https://github.com/DataDog/datadog-api-client-python/pull/3968)
* Add source to target and model configuration options to data quality monitors [#3965](https://github.com/DataDog/datadog-api-client-python/pull/3965)
* Publish product catalog SKUs and pricing API in preview [#3964](https://github.com/DataDog/datadog-api-client-python/pull/3964)
* Add unit cost ROI endpoints to Cloud Cost Management [#3963](https://github.com/DataDog/datadog-api-client-python/pull/3963)
* Update Observability Pipelines Splunk TCP source in OpenAPI spec [#3962](https://github.com/DataDog/datadog-api-client-python/pull/3962)
* Add annotated interaction details endpoint [#3954](https://github.com/DataDog/datadog-api-client-python/pull/3954)
* [DEM-68] - Publish DEM Journey APIs [#3952](https://github.com/DataDog/datadog-api-client-python/pull/3952)
* Add canceled_description to maintenance response attributes [#3950](https://github.com/DataDog/datadog-api-client-python/pull/3950)
* Add Feature Flag creation options [#3944](https://github.com/DataDog/datadog-api-client-python/pull/3944)
* Add workflow run as configuration [#3928](https://github.com/DataDog/datadog-api-client-python/pull/3928)
* Document NDM device tag sources [#3909](https://github.com/DataDog/datadog-api-client-python/pull/3909)
* Promote Code Coverage v2 endpoints to stable [#3880](https://github.com/DataDog/datadog-api-client-python/pull/3880)
* Document include_scopes query param on GET /api/v2/permissions [#3845](https://github.com/DataDog/datadog-api-client-python/pull/3845)

### Removed
* Remove deprecated queried_tags_window_seconds and related_asset_tags fields [#4045](https://github.com/DataDog/datadog-api-client-python/pull/4045)
* Deprecate POST incidents /cases/page endpoint [#4035](https://github.com/DataDog/datadog-api-client-python/pull/4035)
* Remove actor_handle and actor_type from the CSM ownership feedback request [#3969](https://github.com/DataDog/datadog-api-client-python/pull/3969)

### Fixed
* Fix static analysis OpenAPI drift [#4044](https://github.com/DataDog/datadog-api-client-python/pull/4044)
* Allow SDS configuration metadata extensions [#4040](https://github.com/DataDog/datadog-api-client-python/pull/4040)
* Fix cost recommendations JSON API request schema [#4028](https://github.com/DataDog/datadog-api-client-python/pull/4028)
* Add Private Action Runner flag to API key schemas [#4025](https://github.com/DataDog/datadog-api-client-python/pull/4025)
* Document monitor scope for investigations [#4000](https://github.com/DataDog/datadog-api-client-python/pull/4000)
* Fix static-analysis-api spec drift [#3988](https://github.com/DataDog/datadog-api-client-python/pull/3988)

### Changed
* Normalize Twilio and Elastic Cloud integration account specs [#4018](https://github.com/DataDog/datadog-api-client-python/pull/4018)
* Use JSONAPI error schema for cost tag endpoints [#4015](https://github.com/DataDog/datadog-api-client-python/pull/4015)
* Fix GetBudget costs_unit.id type to integer [#4012](https://github.com/DataDog/datadog-api-client-python/pull/4012)
* Add role policy type to org group policies [#3966](https://github.com/DataDog/datadog-api-client-python/pull/3966)

### Deprecated
* Deprecate OCI config listing endpoint [#3945](https://github.com/DataDog/datadog-api-client-python/pull/3945)

## 2.60.0/2026-09-02

### Security
* Require Python 3.10 [#3956](https://github.com/DataDog/datadog-api-client-python/pull/3956)

### Added
* Add opentelemetry metrics destination to observability pipelines public api spec [#3936](https://github.com/DataDog/datadog-api-client-python/pull/3936)
* Add incident and Slack reaction triggers to Workflow Automation [#3935](https://github.com/DataDog/datadog-api-client-python/pull/3935)
* Publish unstable STIX ingestion API [#3934](https://github.com/DataDog/datadog-api-client-python/pull/3934)
* [AGV-1595] Add is_iac support to send X-Datadog-Managed-By header [#3925](https://github.com/DataDog/datadog-api-client-python/pull/3925)
* Add warmup, fail_on_no_groups_found, and fail_on_no_data to Deployment Gates monitor rule options [#3924](https://github.com/DataDog/datadog-api-client-python/pull/3924)
* Add server.response.body.raw WAF address [#3910](https://github.com/DataDog/datadog-api-client-python/pull/3910)
* Fix estimate endpoint query params to match live schema [#3905](https://github.com/DataDog/datadog-api-client-python/pull/3905)
* Add zstd/compression to archive destinations [#3903](https://github.com/DataDog/datadog-api-client-python/pull/3903)
* Sync LLM Obs annotation access docs [#3898](https://github.com/DataDog/datadog-api-client-python/pull/3898)
* RUM - Make exclusion filter operations public [#3896](https://github.com/DataDog/datadog-api-client-python/pull/3896)
* Add OpenAPI docs for usage quotas admin [#3895](https://github.com/DataDog/datadog-api-client-python/pull/3895)
* API spec for severity modifiers automation pipelines [#3886](https://github.com/DataDog/datadog-api-client-python/pull/3886)
* Add bundle_config to Monitor Notification Rule [#3885](https://github.com/DataDog/datadog-api-client-python/pull/3885)
* Document RUM retention quota config API [#3884](https://github.com/DataDog/datadog-api-client-python/pull/3884)
* Add Integration Accounts v2 API for Twilio and Elastic Cloud [#3879](https://github.com/DataDog/datadog-api-client-python/pull/3879)
* Add endpoint_target field to Splunk HEC destination [#3878](https://github.com/DataDog/datadog-api-client-python/pull/3878)
* Add public Execution Policies endpoints [#3875](https://github.com/DataDog/datadog-api-client-python/pull/3875)
* Add OpenAPI spec for RUM Teams Ownership public API [#3870](https://github.com/DataDog/datadog-api-client-python/pull/3870)
* Add tags to Action Connection API spec [#3869](https://github.com/DataDog/datadog-api-client-python/pull/3869)
* Add Work Management note to Case Management API tag description [#3867](https://github.com/DataDog/datadog-api-client-python/pull/3867)
* Add OAuth support for v2 Logs queries [#3866](https://github.com/DataDog/datadog-api-client-python/pull/3866)
* Declare OAuth support for Events Search [#3864](https://github.com/DataDog/datadog-api-client-python/pull/3864)
* Add is_deleted query parameter to ListSLOs [#3836](https://github.com/DataDog/datadog-api-client-python/pull/3836)

### Changed
* Promote usage quotas admin endpoints to public unstable [#3929](https://github.com/DataDog/datadog-api-client-python/pull/3929)
* AI Gateway - Fully type private beta control plane API [#3919](https://github.com/DataDog/datadog-api-client-python/pull/3919)
* Fix SCA OpenAPI drift [#3915](https://github.com/DataDog/datadog-api-client-python/pull/3915)
* Mark Data Deletion API as GA and update documentation [#3901](https://github.com/DataDog/datadog-api-client-python/pull/3901)
* Update CODEOWNERS to IDP pack [#3883](https://github.com/DataDog/datadog-api-client-python/pull/3883)
* Remove status_pages_settings_write as an accepted permission from Status Pages publishing APIs [#3877](https://github.com/DataDog/datadog-api-client-python/pull/3877)
* Rename Tag Policies to Tag Rules and move to /api/v2/governance/tag_rules [#3850](https://github.com/DataDog/datadog-api-client-python/pull/3850)

### Fixed
* Fix CreateTeamConnections example missing required type fields [#3918](https://github.com/DataDog/datadog-api-client-python/pull/3918)
* Fix ARM API security spec drift [#3908](https://github.com/DataDog/datadog-api-client-python/pull/3908)

### Removed
* Rename spec to RUM Retention Quotas and remove unsupported mode [#3904](https://github.com/DataDog/datadog-api-client-python/pull/3904)
* Make LLM Observability data deletion endpoint private [#3874](https://github.com/DataDog/datadog-api-client-python/pull/3874)

### Deprecated
* Mark unused AWS logs v1 endpoints as deprecated [#3703](https://github.com/DataDog/datadog-api-client-python/pull/3703)

## 2.59.0/2026-08-12

### Changed
* 200 col lim explicit in api docs [#3863](https://github.com/DataDog/datadog-api-client-python/pull/3863)
* Add GET/PATCH /api/v2/ci/github/accounts to CI Visibility spec [#3852](https://github.com/DataDog/datadog-api-client-python/pull/3852)
* Mark supported_values as nullable and remove unused detection_frequency in Governance Console API [#3849](https://github.com/DataDog/datadog-api-client-python/pull/3849)

### Added
* Add llm-observability alert monitor type [#3862](https://github.com/DataDog/datadog-api-client-python/pull/3862)
* Add allowed_resources to Deployment Gates FDD rule options [#3861](https://github.com/DataDog/datadog-api-client-python/pull/3861)
* Document meta.idempotency_key in CreateDegradation and UpdateDegradation [#3855](https://github.com/DataDog/datadog-api-client-python/pull/3855)
*  Add spec for maintenance update edit endpoint [#3846](https://github.com/DataDog/datadog-api-client-python/pull/3846)
* Document PATCH /api/v2/dora/deployments [#3842](https://github.com/DataDog/datadog-api-client-python/pull/3842)

### Removed
* Update Status Pages UpdateStatusPage documentation to reflect enabled attribute deprecation [#3859](https://github.com/DataDog/datadog-api-client-python/pull/3859)
* Make RUM rate limit config API private pending rename [#3853](https://github.com/DataDog/datadog-api-client-python/pull/3853)

### Fixed
* Remove redundant otel fields from Fleet Automation v2 agent detail endpoint [#3851](https://github.com/DataDog/datadog-api-client-python/pull/3851)

## 2.58.0/2026-08-06

### Fixed
* Fleet Automation v2 remove deprecated or redundant agent detail fields [#3839](https://github.com/DataDog/datadog-api-client-python/pull/3839)
* Uppercase automation rule trigger and action type enum values [#3833](https://github.com/DataDog/datadog-api-client-python/pull/3833)
* Fix broken JSON API shape for security monitoring rules bulk delete [#3808](https://github.com/DataDog/datadog-api-client-python/pull/3808)
* Document CNM API authorization requirements [#3805](https://github.com/DataDog/datadog-api-client-python/pull/3805)
* Fix incident user-defined role policy not required on create [#3791](https://github.com/DataDog/datadog-api-client-python/pull/3791)
* Document 409 and 412 error codes for UpsertRows/DeleteRows [#3775](https://github.com/DataDog/datadog-api-client-python/pull/3775)
* FormulaAndFunctionQueryDefinition group_by is list of objects, not dicts [#3768](https://github.com/DataDog/datadog-api-client-python/pull/3768)
* Add `template_variables` to Notebooks v1 API spec [#3745](https://github.com/DataDog/datadog-api-client-python/pull/3745)

### Added
* data quality monitor sensitivity definition [#3835](https://github.com/DataDog/datadog-api-client-python/pull/3835)
* Add SSE-KMS encryption fields to ObservabilityPipelineAmazonS3Destination for datadog_archives [#3824](https://github.com/DataDog/datadog-api-client-python/pull/3824)
* Adds documentation for historical metrics endpoints [#3822](https://github.com/DataDog/datadog-api-client-python/pull/3822)
* Remove unit conversion notes from usage metering descriptions [#3817](https://github.com/DataDog/datadog-api-client-python/pull/3817)
* Add impact_score and impact_level to Flaky Test Management API spec [#3813](https://github.com/DataDog/datadog-api-client-python/pull/3813)
* Add list custom LLM Obs evaluator configs endpoint [#3811](https://github.com/DataDog/datadog-api-client-python/pull/3811)
* Promote RUM Operations endpoints from private to public [#3804](https://github.com/DataDog/datadog-api-client-python/pull/3804)
* Add TLS support and server_name SNI option to Observability Pipelines client components [#3803](https://github.com/DataDog/datadog-api-client-python/pull/3803)
* Add workflow schedule overlap behavior [#3802](https://github.com/DataDog/datadog-api-client-python/pull/3802)
* Add notice templates to the Status Pages API spec [#3801](https://github.com/DataDog/datadog-api-client-python/pull/3801)
* Add `key-value` type in Logs Array processor [#3800](https://github.com/DataDog/datadog-api-client-python/pull/3800)
* Expand incidents postmortem-templates spec to full CRUD contract [#3793](https://github.com/DataDog/datadog-api-client-python/pull/3793)
* Remove unstable tags from Case Management APIs [#3792](https://github.com/DataDog/datadog-api-client-python/pull/3792)
* Add CSM Ownership settings endpoints [#3789](https://github.com/DataDog/datadog-api-client-python/pull/3789)
* Add DD_ENV filter to Feature Flags environments API [#3788](https://github.com/DataDog/datadog-api-client-python/pull/3788)
* Add Exclude-mode tag usage fields to tag indexing rules [#3783](https://github.com/DataDog/datadog-api-client-python/pull/3783)
* Add feature-flag type to restriction policies [#3782](https://github.com/DataDog/datadog-api-client-python/pull/3782)
* Add public API spec for LLM Observability prompt registry CRUD endpoints [#3781](https://github.com/DataDog/datadog-api-client-python/pull/3781)
* Add public DDSQL tabular query endpoints [#3780](https://github.com/DataDog/datadog-api-client-python/pull/3780)
* Add function and cloud_function fields to Azure and GCP scan options [#3778](https://github.com/DataDog/datadog-api-client-python/pull/3778)
* Add WAF custom rule file addresses [#3777](https://github.com/DataDog/datadog-api-client-python/pull/3777)
* Make incident user-defined-roles API public but keep it unstable [#3774](https://github.com/DataDog/datadog-api-client-python/pull/3774)
* Add OpenAPI spec for GET /api/v2/org_group_policy_suggestions [#3773](https://github.com/DataDog/datadog-api-client-python/pull/3773)
* Add cloud-agnostic account filters endpoints to Cloud Cost Management [#3772](https://github.com/DataDog/datadog-api-client-python/pull/3772)
* Add GET endpoint for custom forecast [#3767](https://github.com/DataDog/datadog-api-client-python/pull/3767)
* Add OpenAPI specs for ListDatasetReportSchedules and PrintReport [#3765](https://github.com/DataDog/datadog-api-client-python/pull/3765)
* Add editable field to critical assets attributes [#3764](https://github.com/DataDog/datadog-api-client-python/pull/3764)
* Add GET /api/v2/on-call/schedules/schedule_id/responders spec [#3762](https://github.com/DataDog/datadog-api-client-python/pull/3762)
* Add OpenAPI spec for hostmap widgwet DDSQL request shape, deprecate legacy metric shape [#3754](https://github.com/DataDog/datadog-api-client-python/pull/3754)
* Document secmon-public-api Entra ID integration endpoints [#3752](https://github.com/DataDog/datadog-api-client-python/pull/3752)
* Add AWS integration metric name filters and preview endpoints [#3749](https://github.com/DataDog/datadog-api-client-python/pull/3749)
* Add public unstable spec for Security Findings Linear endpoints [#3744](https://github.com/DataDog/datadog-api-client-python/pull/3744)
* Add workload activity rule type to notification rules [#3743](https://github.com/DataDog/datadog-api-client-python/pull/3743)
* Add configuration attribute to incident type schema [#3742](https://github.com/DataDog/datadog-api-client-python/pull/3742)
* Add OpenAPI spec for POST /api/v2/snapshot [#3741](https://github.com/DataDog/datadog-api-client-python/pull/3741)
* Add SSE-KMS encryption fields to ObservabilityPipelineAmazonS3GenericDestination [#3740](https://github.com/DataDog/datadog-api-client-python/pull/3740)
* Add included rows to batchrowsquery and pagination meta to listrows for reference tables responses [#3737](https://github.com/DataDog/datadog-api-client-python/pull/3737)
* security-monitoring - add description field to critical assets API spec [#3736](https://github.com/DataDog/datadog-api-client-python/pull/3736)
* Mark ServiceNow triage endpoints as stable [#3734](https://github.com/DataDog/datadog-api-client-python/pull/3734)
* Add OpenAPI spec `version` attribute for Logs Transactions V2 Preview [#3732](https://github.com/DataDog/datadog-api-client-python/pull/3732)
* Page related updates to synthetics  [#3731](https://github.com/DataDog/datadog-api-client-python/pull/3731)
* Add Obs Pipeline Grok processor updates to OpenAPI Spec [#3729](https://github.com/DataDog/datadog-api-client-python/pull/3729)
* Add public v2 OpenAPI operations for governance console [#3722](https://github.com/DataDog/datadog-api-client-python/pull/3722)
* Add UK1 [#3716](https://github.com/DataDog/datadog-api-client-python/pull/3716)
* Add OpenAPI spec for identity providers and Authorized client apis [#3679](https://github.com/DataDog/datadog-api-client-python/pull/3679)
* Add DashboardDefaultTimeframe schema and default_timeframe to Dashboard [#3633](https://github.com/DataDog/datadog-api-client-python/pull/3633)
* Add OpenAPI spec for api v2 rum config [#3632](https://github.com/DataDog/datadog-api-client-python/pull/3632)
* Add OpenAPI specifications for incidents-rapid-api endpoints [#3608](https://github.com/DataDog/datadog-api-client-python/pull/3608)

### Changed
* Fleet Automation promote ready v2 endpoints to public [#3828](https://github.com/DataDog/datadog-api-client-python/pull/3828)
* Migrate tag-policies routes to snake_case [#3812](https://github.com/DataDog/datadog-api-client-python/pull/3812)
* Deprecate report-related endpoints from SLO documentation [#3809](https://github.com/DataDog/datadog-api-client-python/pull/3809)
* Update documentation according to new content pack states endpoint response shape [#3790](https://github.com/DataDog/datadog-api-client-python/pull/3790)
* Mark Linear security findings endpoints as stable [#3785](https://github.com/DataDog/datadog-api-client-python/pull/3785)
* Mark custom forecast endpoints as generally available [#3784](https://github.com/DataDog/datadog-api-client-python/pull/3784)
* Change TopologyMapWidgetDefinition to oneOf with TopologyMapServiceMapDefinitionServiceMap [#3755](https://github.com/DataDog/datadog-api-client-python/pull/3755)
* Update ListAssetsSBOMs spec - require asset_type on first page, add ServerlessFunction asset type [#3747](https://github.com/DataDog/datadog-api-client-python/pull/3747)
* Fix DORA deployment and incident read responses to use date-time timestamps [#3746](https://github.com/DataDog/datadog-api-client-python/pull/3746)
* Allow using access key to specify AWS s3 integration in create / update logs archives [#3686](https://github.com/DataDog/datadog-api-client-python/pull/3686)
* Add saved filters endpoints to the Feature Flags API [#3667](https://github.com/DataDog/datadog-api-client-python/pull/3667)

### Removed
* Remove prerequisite, table_id, and attached_to fields from incident user-defined field API [#3751](https://github.com/DataDog/datadog-api-client-python/pull/3751)

## 2.57.0/2026-06-30

### Added
* Add the uk1 data center. [#3730](https://github.com/DataDog/datadog-api-client-python/pull/3730)
* [obs-pipelines] Add TLS support to cloud_prem destination [#3724](https://github.com/DataDog/datadog-api-client-python/pull/3724)
* Add OpenAPI spec for k9-integration-api security findings and vulnerabilities [#3721](https://github.com/DataDog/datadog-api-client-python/pull/3721)
* Document metrics volume includes [#3719](https://github.com/DataDog/datadog-api-client-python/pull/3719)
* Add buffer configuration to ClickHouse destination [#3718](https://github.com/DataDog/datadog-api-client-python/pull/3718)
* Add public API endpoints for feature flag variant create, update, and delete [#3715](https://github.com/DataDog/datadog-api-client-python/pull/3715)
* Add public v2 OpenAPI operations for governance controls [#3713](https://github.com/DataDog/datadog-api-client-python/pull/3713)
* Add ObservabilityPipelineClickhouseDestination to OpenAPI spec [#3712](https://github.com/DataDog/datadog-api-client-python/pull/3712)
* Add ObservabilityPipelineWebsocketSource to schema [#3710](https://github.com/DataDog/datadog-api-client-python/pull/3710)
* Add security_filters and rules resource types to terraform export endpoints [#3708](https://github.com/DataDog/datadog-api-client-python/pull/3708)
* Add OpenAPI for Cloud Cost Management custom forecast endpoints [#3707](https://github.com/DataDog/datadog-api-client-python/pull/3707)
* Add Edit and Delete Notice Update and Slack icon support in API spec [#3702](https://github.com/DataDog/datadog-api-client-python/pull/3702)
* Add OpenAPI spec for RUM Remote Config endpoints [#3699](https://github.com/DataDog/datadog-api-client-python/pull/3699)
* Add OpenAPI spec for code-coverage PR summary and files endpoints [#3698](https://github.com/DataDog/datadog-api-client-python/pull/3698)
* Add public API for security findings automation rules [#3695](https://github.com/DataDog/datadog-api-client-python/pull/3695)
* Add OpenAPI spec for governance insights [#3690](https://github.com/DataDog/datadog-api-client-python/pull/3690)
* Add OpenAPI specs for reporting schedule endpoints [#3684](https://github.com/DataDog/datadog-api-client-python/pull/3684)
* Add LogsArrayMapProcessor to OpenAPI v1 spec [#3654](https://github.com/DataDog/datadog-api-client-python/pull/3654)
* Update GetBudget API spec with cost query parameters and custom forecast fields [#3653](https://github.com/DataDog/datadog-api-client-python/pull/3653)

### Changed
* Update worked_by param to accept handle instead of UUID [#3728](https://github.com/DataDog/datadog-api-client-python/pull/3728)
* Add support for running CI jobs [#3714](https://github.com/DataDog/datadog-api-client-python/pull/3714)
* feat(test-optimization): update service settings API with override and inherit fields [#3697](https://github.com/DataDog/datadog-api-client-python/pull/3697)
* Mark tag indexing rule endpoints as Preview in API spec [#3696](https://github.com/DataDog/datadog-api-client-python/pull/3696)

### Deprecated
* Remove Compliance Findings rule-based view endpoint from OpenAPI v2 [#3725](https://github.com/DataDog/datadog-api-client-python/pull/3725)

### Fixed
* Fix test by adding on_missing_data options to the req payload [#3723](https://github.com/DataDog/datadog-api-client-python/pull/3723)

## 2.56.0/2026-06-17

### Added
* Add captureNetworkPayloads for Synthetics Browser tests [#3694](https://github.com/DataDog/datadog-api-client-python/pull/3694)
* Set x-keep-typed-in-additional-properties on UsageSummary schemas [#3693](https://github.com/DataDog/datadog-api-client-python/pull/3693)
* add OpenAPI spec for Tag Policies API [#3689](https://github.com/DataDog/datadog-api-client-python/pull/3689)
* Mark ServiceNow triage endpoints as stable [#3687](https://github.com/DataDog/datadog-api-client-python/pull/3687)
* Add restore rule version endpoint in detection rules [#3680](https://github.com/DataDog/datadog-api-client-python/pull/3680)
* Document LLM Observability Patterns API [#3678](https://github.com/DataDog/datadog-api-client-python/pull/3678)
* Add OpenAPI spec for max session duration endpoint [#3676](https://github.com/DataDog/datadog-api-client-python/pull/3676)
* Additional Forms v2 API endpoints [#3675](https://github.com/DataDog/datadog-api-client-python/pull/3675)
* Add observability pipelines Generate metrics processor [#3672](https://github.com/DataDog/datadog-api-client-python/pull/3672)
* Add GET /api/v2/integration/slack/user-bindings to Slack integration spec [#3670](https://github.com/DataDog/datadog-api-client-python/pull/3670)
* Add OpenAPI spec for CSM settings endpoints [#3669](https://github.com/DataDog/datadog-api-client-python/pull/3669)
* Add OpenAPI spec for CSM ownership-api endpoints [#3668](https://github.com/DataDog/datadog-api-client-python/pull/3668)
* Add configuration field to deployment gates evaluation API [#3664](https://github.com/DataDog/datadog-api-client-python/pull/3664)
* Add triage endpoint and fields to IoC Explorer API docs [#3663](https://github.com/DataDog/datadog-api-client-python/pull/3663)
* Add GetSingleEntityContext endpoint to security monitoring spec [#3661](https://github.com/DataDog/datadog-api-client-python/pull/3661)
* Add int64 format and extract inline schemas [#3659](https://github.com/DataDog/datadog-api-client-python/pull/3659)
* Add metric filter query parameter to Cloud Cost Management tag metadata tag sources endpoint [#3655](https://github.com/DataDog/datadog-api-client-python/pull/3655)
* Document SendSecurityMonitoringNotificationPreview endpoint [#3652](https://github.com/DataDog/datadog-api-client-python/pull/3652)
* Add filter[owned_by] parameter to GET /api/v2/application_keys [#3651](https://github.com/DataDog/datadog-api-client-python/pull/3651)
* Add OpenAPI spec for App Builder Forms v2 API  [#3647](https://github.com/DataDog/datadog-api-client-python/pull/3647)
* Add JWT authentication type for Synthetics HTTP API tests [#3646](https://github.com/DataDog/datadog-api-client-python/pull/3646)
* Add shared dashboard list OpenAPI spec [#3643](https://github.com/DataDog/datadog-api-client-python/pull/3643)
* Expose usage summary keys for June SKUs [#3642](https://github.com/DataDog/datadog-api-client-python/pull/3642)
* Add slo_query to SLO Correction API for global correction support [#3641](https://github.com/DataDog/datadog-api-client-python/pull/3641)
* Add OpenAPI spec for SAML configuration endpoints [#3640](https://github.com/DataDog/datadog-api-client-python/pull/3640)
* Add OpenAPI spec for /api/v2/network-health-insights [#3638](https://github.com/DataDog/datadog-api-client-python/pull/3638)
* [error-tracking] Add Linear issue to API endpoints response schemas [#3637](https://github.com/DataDog/datadog-api-client-python/pull/3637)
* Add OpenAPI spec for ASM services v2 endpoint [#3636](https://github.com/DataDog/datadog-api-client-python/pull/3636)
* Add OpenAPI spec for OAuth2 well-known sites endpoint [#3631](https://github.com/DataDog/datadog-api-client-python/pull/3631)
* Add available_fields endpoint to usage summary [#3630](https://github.com/DataDog/datadog-api-client-python/pull/3630)
* add issue_stream to public spec  [#3628](https://github.com/DataDog/datadog-api-client-python/pull/3628)
* Add public OpenAPI spec for report schedule create and update [#3627](https://github.com/DataDog/datadog-api-client-python/pull/3627)
* Add ListWorkflows endpoint to Workflow Automation [#3626](https://github.com/DataDog/datadog-api-client-python/pull/3626)
* Add edited_before and viewed_before filters to ListDashboardsUsage [#3622](https://github.com/DataDog/datadog-api-client-python/pull/3622)
* Add tag indexing rule APIs to v2 metrics spec [#3621](https://github.com/DataDog/datadog-api-client-python/pull/3621)
* Add OpenAPI spec for global orgs endpoint [#3619](https://github.com/DataDog/datadog-api-client-python/pull/3619)
* doc ml obs Expose LLM Observability annotation endpoints [#3618](https://github.com/DataDog/datadog-api-client-python/pull/3618)
* Add OpenAPI spec for sourcemap-admin public endpoints [#3616](https://github.com/DataDog/datadog-api-client-python/pull/3616)
* RUM - Add OpenAPI spec for hardcoded retention filters [#3615](https://github.com/DataDog/datadog-api-client-python/pull/3615)
* Add missing query parameter to CNM aggregated connections and DNS endpoints [#3614](https://github.com/DataDog/datadog-api-client-python/pull/3614)
* Add RUM rate limit configuration v2 endpoints [#3613](https://github.com/DataDog/datadog-api-client-python/pull/3613)
* Update ListVolumesByMetricName description for Metric Name Pricing [#3612](https://github.com/DataDog/datadog-api-client-python/pull/3612)
* Add status-page resource to restriction policy API docs [#3610](https://github.com/DataDog/datadog-api-client-python/pull/3610)
* Add public OpenAPI ops for Salesforce-incidents orgs and templates [#3609](https://github.com/DataDog/datadog-api-client-python/pull/3609)
* Add partitioning_attributes and lookup_attributes to Log Archives spec [#3607](https://github.com/DataDog/datadog-api-client-python/pull/3607)
* Add OpenAPI spec for security monitoring bulk convert rules endpoint [#3606](https://github.com/DataDog/datadog-api-client-python/pull/3606)
* Add public OpenAPI ops for Webhooks OAuth2 client credentials [#3605](https://github.com/DataDog/datadog-api-client-python/pull/3605)
* Add public OpenAPI ops for Statuspage account and URL settings [#3604](https://github.com/DataDog/datadog-api-client-python/pull/3604)
* Add OpenAPI spec for stegadography get-widgets endpoint [#3603](https://github.com/DataDog/datadog-api-client-python/pull/3603)
* Add new Host Map widget infrastructure request type [#3602](https://github.com/DataDog/datadog-api-client-python/pull/3602)
* Add public OpenAPI ops for Opsgenie accounts CRUD [#3601](https://github.com/DataDog/datadog-api-client-python/pull/3601)
*  Allow llm-observability data source in formula event queries [#3599](https://github.com/DataDog/datadog-api-client-python/pull/3599)
* Add OpenAPI spec for APM spans-public-api trace endpoints [#3597](https://github.com/DataDog/datadog-api-client-python/pull/3597)
* Add DeleteSyncConfig OpenAPI endpoint for Storage Management [#3595](https://github.com/DataDog/datadog-api-client-python/pull/3595)
* Add OpenAPI spec for OAuth2 client endpoints [#3594](https://github.com/DataDog/datadog-api-client-python/pull/3594)
* Add OpenAPI specs for SCA licenses and dependency scan endpoints [#3593](https://github.com/DataDog/datadog-api-client-python/pull/3593)
* Allow apm metrics data source for distribution histogram request [#3590](https://github.com/DataDog/datadog-api-client-python/pull/3590)
* Add is_backfilled to our Status Pages degradations and maintenances API responses.  [#3586](https://github.com/DataDog/datadog-api-client-python/pull/3586)
* Add OpenAPI for LLM Observability dataset export batch_update clone restore and records upload SSE [#3583](https://github.com/DataDog/datadog-api-client-python/pull/3583)
* Add OpenAPI specs for secmon-public-api datasets endpoints [#3582](https://github.com/DataDog/datadog-api-client-python/pull/3582)
* Add OpenAPI specs for static-analysis-api missing endpoints [#3580](https://github.com/DataDog/datadog-api-client-python/pull/3580)
* RUM - add API endpoints for permanent retention filters [#3579](https://github.com/DataDog/datadog-api-client-python/pull/3579)
* Add siem_12mo_retention and siem_6mo_retention to usage API [#3576](https://github.com/DataDog/datadog-api-client-python/pull/3576)
* Add serverless_apps_dsm_fargate_tasks fields to usage metering API [#3575](https://github.com/DataDog/datadog-api-client-python/pull/3575)
* Add Cloud Cost Management tag_metadata months endpoint [#3574](https://github.com/DataDog/datadog-api-client-python/pull/3574)
* Add observability pipelines splunk HEC metrics destination [#3573](https://github.com/DataDog/datadog-api-client-python/pull/3573)
* Add comparison to QueryValueWidgetRequest for surfacing the change indicator feature  [#3572](https://github.com/DataDog/datadog-api-client-python/pull/3572)
* Support for In-App WAF policies operations [#3571](https://github.com/DataDog/datadog-api-client-python/pull/3571)
* Add OpenAPI for LLM Observability dataset draft state and versions [#3569](https://github.com/DataDog/datadog-api-client-python/pull/3569)
* Document LLM Observability org config endpoints [#3567](https://github.com/DataDog/datadog-api-client-python/pull/3567)
* Add OpenAPI spec for IDP entity integration configs [#3565](https://github.com/DataDog/datadog-api-client-python/pull/3565)
* Add OpenAPI specs for app-builder blueprints, tags, and private query endpoints [#3564](https://github.com/DataDog/datadog-api-client-python/pull/3564)
* Add buffer support to remaining Observability Pipelines destinations [#3563](https://github.com/DataDog/datadog-api-client-python/pull/3563)
* Add critical_query / critical_recovery_query to MonitorThresholds [#3562](https://github.com/DataDog/datadog-api-client-python/pull/3562)
* Sync 'status_pages.yaml' files with backend [#3561](https://github.com/DataDog/datadog-api-client-python/pull/3561)
* Add OpenAPI spec for v2 customer org disable endpoint [#3560](https://github.com/DataDog/datadog-api-client-python/pull/3560)
* Add Annotations API v2 spec [#3559](https://github.com/DataDog/datadog-api-client-python/pull/3559)
* Document LLM Observability LLM provider integration endpoints [#3557](https://github.com/DataDog/datadog-api-client-python/pull/3557)
* Add ValidateAWSCCMConfig operation to AWS integration v2 spec [#3556](https://github.com/DataDog/datadog-api-client-python/pull/3556)
* Add baselineUserLocationsDuration to Impossible Travel rule options [#3555](https://github.com/DataDog/datadog-api-client-python/pull/3555)
* Add OpenAPI spec for RUM insight aggregation endpoints [#3553](https://github.com/DataDog/datadog-api-client-python/pull/3553)
* Add OpenAPI definitions for path-param tag_description endpoints [#3552](https://github.com/DataDog/datadog-api-client-python/pull/3552)
* Monitors Augmented Query Add Group By Source [#3551](https://github.com/DataDog/datadog-api-client-python/pull/3551)
* Add mcp step subtype to synthetics multi-step api tests [#3550](https://github.com/DataDog/datadog-api-client-python/pull/3550)
* Document Cloud SIEM Growth and Content owned endpoints [#3548](https://github.com/DataDog/datadog-api-client-python/pull/3548)
* Add API fields for jobs_monitoring_orchestrators [#3546](https://github.com/DataDog/datadog-api-client-python/pull/3546)
* Add OpenAPI specs for 36 undocumented case-rapid-api v2 endpoints [#3545](https://github.com/DataDog/datadog-api-client-python/pull/3545)
* Document LLM Observability Experiments search endpoints [#3544](https://github.com/DataDog/datadog-api-client-python/pull/3544)
* Add new metrics processors in Observability Pipelines [#3542](https://github.com/DataDog/datadog-api-client-python/pull/3542)
* Add OpenAPI spec for Model Lab API v2 endpoints [#3541](https://github.com/DataDog/datadog-api-client-python/pull/3541)
* Update observability pipelines databricks_zerobus destination endpoint fields to be secret [#3540](https://github.com/DataDog/datadog-api-client-python/pull/3540)
* Add csm_host_pro hosts agentless scanners to usage metering API [#3539](https://github.com/DataDog/datadog-api-client-python/pull/3539)
* Add Dashboards Usage v2 endpoints [#3538](https://github.com/DataDog/datadog-api-client-python/pull/3538)
* observability pipelines add tls.verify_certificate field to multiple push sources [#3537](https://github.com/DataDog/datadog-api-client-python/pull/3537)
* Update Synthetics downtime spec: gate write ops on default-settings and add monthly weekday positions [#3536](https://github.com/DataDog/datadog-api-client-python/pull/3536)
* Add TCP congestion signals to CNM aggregated connections spec [#3534](https://github.com/DataDog/datadog-api-client-python/pull/3534)
* Add ListReferenceTableRows endpoint to Reference Tables [#3533](https://github.com/DataDog/datadog-api-client-python/pull/3533)
* Cloud Cost Recommendations Search API [#3528](https://github.com/DataDog/datadog-api-client-python/pull/3528)
* Add Cloud Cost Management tag_metadata endpoints [#3527](https://github.com/DataDog/datadog-api-client-python/pull/3527)
* feat - Add data-jobs alert monitor type support [#3524](https://github.com/DataDog/datadog-api-client-python/pull/3524)
* Add display_block interaction type to LLM Obs annotation queues [#3522](https://github.com/DataDog/datadog-api-client-python/pull/3522)
* Add exclude-attribute processor to logs pipelines [#3510](https://github.com/DataDog/datadog-api-client-python/pull/3510)
* Add missing scorecards OpenAPI specs [#3509](https://github.com/DataDog/datadog-api-client-python/pull/3509)
* Adding valid tokens to Splunk and HTTP server source [#3505](https://github.com/DataDog/datadog-api-client-python/pull/3505)
* Add escalation policy routing action with support hours and acknowledgment timeout to On-Call routing rules [#3487](https://github.com/DataDog/datadog-api-client-python/pull/3487)
* Add created_at/modified_at to LLM Obs annotation queue interaction responses [#3433](https://github.com/DataDog/datadog-api-client-python/pull/3433)

### Removed
* Remove deprecated incident services APIs (/api/v2/services) [#3683](https://github.com/DataDog/datadog-api-client-python/pull/3683)
* Make fleet-automation clusters and instrumented_pods specs private [#3673](https://github.com/DataDog/datadog-api-client-python/pull/3673)

### Changed
* Add DELETE user-binding endpoint to Microsoft Teams Integration spec [#3677](https://github.com/DataDog/datadog-api-client-python/pull/3677)
* [Fixed] Preserve integer precision in additionalProperties past 2^53 [#3650](https://github.com/DataDog/datadog-api-client-python/pull/3650)
* Add Google Chat organizations, delegated-user, and target-audience OpenAPI operations [#3648](https://github.com/DataDog/datadog-api-client-python/pull/3648)
* Update param spec for GET experiments in LLM Observability [#3624](https://github.com/DataDog/datadog-api-client-python/pull/3624)
* Add risk-scores entityID spec [#3617](https://github.com/DataDog/datadog-api-client-python/pull/3617)
* Update PAT and SAT api spec [#3598](https://github.com/DataDog/datadog-api-client-python/pull/3598)
* Rename Tiers for Org Group Policies and Remove Include Memberships Support [#3568](https://github.com/DataDog/datadog-api-client-python/pull/3568)
* Document LLM Observability span search and data deletion endpoints [#3554](https://github.com/DataDog/datadog-api-client-python/pull/3554)

### Deprecated
* Deprecate bulk tag config API endpoints [#3671](https://github.com/DataDog/datadog-api-client-python/pull/3671)
* Move MuteFindings operation to private spec [#3662](https://github.com/DataDog/datadog-api-client-python/pull/3662)

### Fixed
* Fix RUM casing in descriptions and summaries [#3629](https://github.com/DataDog/datadog-api-client-python/pull/3629)
* Reconcile SIEM historical detections OpenAPI with current schema [#3585](https://github.com/DataDog/datadog-api-client-python/pull/3585)
* security-monitoring - Change histsignals/search method from GET to POST [#3581](https://github.com/DataDog/datadog-api-client-python/pull/3581)

## 2.55.0/2026-05-15

### Added
* Add Compliance Findings rule-based view endpoint to OpenAPI v2 [#3523](https://github.com/DataDog/datadog-api-client-python/pull/3523)
* Add window[seconds] query parameter for look back [#3521](https://github.com/DataDog/datadog-api-client-python/pull/3521)
* Add OpenAPI spec for cost-planning-api commitment program endpoints [#3518](https://github.com/DataDog/datadog-api-client-python/pull/3518)
* Add regression fields to Error Tracking API responses [#3517](https://github.com/DataDog/datadog-api-client-python/pull/3517)
* Add OpenAPI for Cloud Cost Management anomalies endpoints [#3514](https://github.com/DataDog/datadog-api-client-python/pull/3514)
* Allow errors data source in formula event queries for dashboards [#3508](https://github.com/DataDog/datadog-api-client-python/pull/3508)
* Document Cloud Cost Management v2 tags and tag_keys endpoints [#3507](https://github.com/DataDog/datadog-api-client-python/pull/3507)
* Add OpenAPI definition for CCM ListCostTagDescriptions [#3504](https://github.com/DataDog/datadog-api-client-python/pull/3504)
* Add OpenAPI spec for current user endpoints [#3500](https://github.com/DataDog/datadog-api-client-python/pull/3500)
* Add state filter for Search Error Tracking Issues API [#3494](https://github.com/DataDog/datadog-api-client-python/pull/3494)
* Add OpenAPI spec for email transport webhook intake [#3493](https://github.com/DataDog/datadog-api-client-python/pull/3493)
* Add integration_type for Microsoft Teams to IncidentIntegrationMetadataAttributes [#3492](https://github.com/DataDog/datadog-api-client-python/pull/3492)
* Add infra_storage_mgmt_objects_count_avg fields to usage summary API [#3490](https://github.com/DataDog/datadog-api-client-python/pull/3490)
* Add cross_org_uuids to v2 query endpoints [#3488](https://github.com/DataDog/datadog-api-client-python/pull/3488)
* Add GKE Autopilot usage types to API documentation [#3484](https://github.com/DataDog/datadog-api-client-python/pull/3484)
* Add session interaction type to LLM Observability API spec [#3483](https://github.com/DataDog/datadog-api-client-python/pull/3483)
* Add OpenAPI spec for authn-validation /api/v2/validate endpoint [#3482](https://github.com/DataDog/datadog-api-client-python/pull/3482)
* Add OpenAPI definitions for CCM status endpoints [#3481](https://github.com/DataDog/datadog-api-client-python/pull/3481)
* Add style and sort to TreeMapWidgetRequest and sort to SunburstWidgetRequest for Dashboards [#3469](https://github.com/DataDog/datadog-api-client-python/pull/3469)
* Add `compression_method` field to Log Archives [#3468](https://github.com/DataDog/datadog-api-client-python/pull/3468)
* Cloud inventory api sync config endpoint documentation [#3467](https://github.com/DataDog/datadog-api-client-python/pull/3467)
* Add Point Plot widget to dashboard API spec [#3465](https://github.com/DataDog/datadog-api-client-python/pull/3465)
* Add backfilled degradation and maintenance endpoints to Status Pages [#3464](https://github.com/DataDog/datadog-api-client-python/pull/3464)
* Add Cloud Cost Management ListCostOCIConfigs endpoint [#3463](https://github.com/DataDog/datadog-api-client-python/pull/3463)
* Add Observability pipelines databricks_zerobus destination [#3456](https://github.com/DataDog/datadog-api-client-python/pull/3456)
* RUM - Add Source Map Intake API endpoint specification [#3455](https://github.com/DataDog/datadog-api-client-python/pull/3455)
* Document bulk delete security monitoring rules endpoint [#3450](https://github.com/DataDog/datadog-api-client-python/pull/3450)
* Add compliance_host to Agentless Scanning scan options [#3449](https://github.com/DataDog/datadog-api-client-python/pull/3449)
* Add MuteSecurityFindings endpoint spec [#3443](https://github.com/DataDog/datadog-api-client-python/pull/3443)
* Add OpenAPI documentation for Synthetics downtime endpoints [#3442](https://github.com/DataDog/datadog-api-client-python/pull/3442)
* Add feature_flags_config_requests to usage summary API [#3415](https://github.com/DataDog/datadog-api-client-python/pull/3415)
* Add specs for ListOrgsV2 and DeleteUserInvitations [#3396](https://github.com/DataDog/datadog-api-client-python/pull/3396)
* Add infra_host_basic and eph_infra_host_basic to usage metering API [#3365](https://github.com/DataDog/datadog-api-client-python/pull/3365)

### Changed
* Mark email transport webhook endpoint as private [#3512](https://github.com/DataDog/datadog-api-client-python/pull/3512)
* Continue cursor pagination until results are empty [#3474](https://github.com/DataDog/datadog-api-client-python/pull/3474)
* Mark Test Optimization endpoints as stable [#3461](https://github.com/DataDog/datadog-api-client-python/pull/3461)
* Document Annotations label schema API for AI Observability [#3458](https://github.com/DataDog/datadog-api-client-python/pull/3458)
* Security Monitoring - expand learningDuration and forgetAfter to support up to 30 days [#3421](https://github.com/DataDog/datadog-api-client-python/pull/3421)

### Removed
* Remove deprecated incident teams endpoints [#3498](https://github.com/DataDog/datadog-api-client-python/pull/3498)
* Remove deprecated allocation key fields from feature flags API [#3436](https://github.com/DataDog/datadog-api-client-python/pull/3436)

### Fixed
* Widgets API - add complete create/update example for cloud_cost_summary [#3479](https://github.com/DataDog/datadog-api-client-python/pull/3479)
* Fix Org Groups pagination response shape (meta.page + links) [#3470](https://github.com/DataDog/datadog-api-client-python/pull/3470)
* Clarify metrics API query strings [#3459](https://github.com/DataDog/datadog-api-client-python/pull/3459)

### Deprecated
* Update Status Pages API documentation to reflect deprecation of creating a published status page [#3446](https://github.com/DataDog/datadog-api-client-python/pull/3446)

## 2.54.0/2026-04-24

### Changed
* Add GET OrgGroupPolicy and OrgGroupPolicyOverride, Add policy_type/enforcement_tier fields, Remove enforced_at field [#3445](https://github.com/DataDog/datadog-api-client-python/pull/3445)
* Rename pat_uuid to pat_id and remove alias field from PAT spec [#3441](https://github.com/DataDog/datadog-api-client-python/pull/3441)
* Add GET OrgGroupPolicy and OrgGroupPolicyOverride, Add policy_type/enforcement_tier fields, Remove enforced_at field [#3427](https://github.com/DataDog/datadog-api-client-python/pull/3427)
* Rename pat_uuid to pat_id and remove alias field from PAT spec [#3424](https://github.com/DataDog/datadog-api-client-python/pull/3424)
* Security Monitoring - Revert rename of historical job API endpoints to threat hunting [#3411](https://github.com/DataDog/datadog-api-client-python/pull/3411)
* Update SearchFlakyTests endpoint documentation [#3386](https://github.com/DataDog/datadog-api-client-python/pull/3386)
* Add sample_attribute to log exclusion filter [#3330](https://github.com/DataDog/datadog-api-client-python/pull/3330)
* Add tags and description fields to the logs nested pipeline type LogsPipelineProcessor [#3319](https://github.com/DataDog/datadog-api-client-python/pull/3319)
* Update documentation for api/v2/metrics endpoint [#3310](https://github.com/DataDog/datadog-api-client-python/pull/3310)
* Use repository_id in DORA deployment GET docs [#3252](https://github.com/DataDog/datadog-api-client-python/pull/3252)
* Observability Pipelines - Updating descriptions and making the tags field optional not required [#3221](https://github.com/DataDog/datadog-api-client-python/pull/3221)
* Fix Restriction Policies API documentation - add missing resource types [#3180](https://github.com/DataDog/datadog-api-client-python/pull/3180)

### Removed
* Remove unsupported operators from CCM Custom Allocation Rules feature [#3438](https://github.com/DataDog/datadog-api-client-python/pull/3438)

### Added
* Add us2.ddog-gov.com. [#3435](https://github.com/DataDog/datadog-api-client-python/pull/3435)
* Add OpenAPI spec for v2 Synthetics test result endpoints [#3431](https://github.com/DataDog/datadog-api-client-python/pull/3431)
* Document signals triage update endpoints [#3430](https://github.com/DataDog/datadog-api-client-python/pull/3430)
* Security notifications - Add SAST and secret rule types [#3425](https://github.com/DataDog/datadog-api-client-python/pull/3425)
* Add OpenAPI documentation for list and get indicators of compromise endpoints [#3422](https://github.com/DataDog/datadog-api-client-python/pull/3422)
* Cloud SIEM - Document content packs SIEM endpoints [#3420](https://github.com/DataDog/datadog-api-client-python/pull/3420)
* Add domain prefix filter query parameter to list status pages API [#3416](https://github.com/DataDog/datadog-api-client-python/pull/3416)
* Add OpenAPI documentation for LLM Observability eval config CRUD endpoints [#3414](https://github.com/DataDog/datadog-api-client-python/pull/3414)
* Add OpenAPI spec for Bits AI SRE investigations [#3410](https://github.com/DataDog/datadog-api-client-python/pull/3410)
* Add API spec for security monitoring terraform export endpoints [#3409](https://github.com/DataDog/datadog-api-client-python/pull/3409)
* Add team and assignee filters for Search Error Tracking Issues API [#3408](https://github.com/DataDog/datadog-api-client-python/pull/3408)
* Add missing params to ListCustomCostsFiles [#3406](https://github.com/DataDog/datadog-api-client-python/pull/3406)
* Add Product Analytics widget definitions [#3405](https://github.com/DataDog/datadog-api-client-python/pull/3405)
* Add OpenAPI spec for Dashboard Secure Embed endpoints [#3404](https://github.com/DataDog/datadog-api-client-python/pull/3404)
* Add fleet tracers, clusters, and instrumented pods endpoints [#3403](https://github.com/DataDog/datadog-api-client-python/pull/3403)
* Add public POST/PATCH endpoints for Flaky Tests Management policies [#3402](https://github.com/DataDog/datadog-api-client-python/pull/3402)
* Add CCM spend usage type breakdown fields [#3401](https://github.com/DataDog/datadog-api-client-python/pull/3401)
* Adding all Observability Pipeline new hec_token related features into the api [#3399](https://github.com/DataDog/datadog-api-client-python/pull/3399)
* Adding compression optional field to Amazon S3 source [#3395](https://github.com/DataDog/datadog-api-client-python/pull/3395)
* Add Annotations endpoints [#3393](https://github.com/DataDog/datadog-api-client-python/pull/3393)
* Add Org Groups API specification [#3392](https://github.com/DataDog/datadog-api-client-python/pull/3392)
* Add unstable PUT /api/v2/anonymize_users endpoint [#3391](https://github.com/DataDog/datadog-api-client-python/pull/3391)
* Add Obs Pipelines Elasticsearch metrics destination and new fields [#3385](https://github.com/DataDog/datadog-api-client-python/pull/3385)
* Add OpenAPI spec for Bits AI SRE investigations [#3384](https://github.com/DataDog/datadog-api-client-python/pull/3384)
* Add PAT/SAT management API endpoints [#3382](https://github.com/DataDog/datadog-api-client-python/pull/3382)
* Add query type schemas for timeseries-query data sources [#3379](https://github.com/DataDog/datadog-api-client-python/pull/3379)
* Add OpenAPI documentation for signal investigation queries and suggested actions endpoints [#3377](https://github.com/DataDog/datadog-api-client-python/pull/3377)
* add api spec for feature flags allocations and exposure schedules endpoints [#3371](https://github.com/DataDog/datadog-api-client-python/pull/3371)
* Add Publish and Unpublish API documentation for Status Pages [#3369](https://github.com/DataDog/datadog-api-client-python/pull/3369)
* feat: add drag and drop as new synthetics browser step type  [#3366](https://github.com/DataDog/datadog-api-client-python/pull/3366)
* Add Synthetics test file upload and download endpoints [#3363](https://github.com/DataDog/datadog-api-client-python/pull/3363)
* Allow monitor notification rule on restriction policy [#3361](https://github.com/DataDog/datadog-api-client-python/pull/3361)
* document v2 stable mcnulty-web-py3 endpoints [#3360](https://github.com/DataDog/datadog-api-client-python/pull/3360)
* document synthetics API to retrieve fast test result [#3356](https://github.com/DataDog/datadog-api-client-python/pull/3356)
* Add support for configuring Splunk sourcetype in Custom Destinations [#3350](https://github.com/DataDog/datadog-api-client-python/pull/3350)
* Add description field to widget definition schemas [#3339](https://github.com/DataDog/datadog-api-client-python/pull/3339)
* Add Widgets API v2 OpenAPI spec [#3338](https://github.com/DataDog/datadog-api-client-python/pull/3338)
* Add bulk triage endpoints for security monitoring signals [#3337](https://github.com/DataDog/datadog-api-client-python/pull/3337)
* Add cost_aggregation parameter to GetEstimatedCostByOrg [#3331](https://github.com/DataDog/datadog-api-client-python/pull/3331)
* Add new endpoints for Test Optimization settings for service [#3326](https://github.com/DataDog/datadog-api-client-python/pull/3326)
* dashboards - Add DashboardTab schema and tabs property to Dashboard spec [#3324](https://github.com/DataDog/datadog-api-client-python/pull/3324)
* Add WildcardWidgetDefinition to Dashboard spec [#3321](https://github.com/DataDog/datadog-api-client-python/pull/3321)
* Add feature flags public api endpoints to api spec [#3317](https://github.com/DataDog/datadog-api-client-python/pull/3317)
* Use openapi-transformer split mechanism for full spec generation [#3316](https://github.com/DataDog/datadog-api-client-python/pull/3316)
* Add v2 deployment gates evaluation endpoints [#3315](https://github.com/DataDog/datadog-api-client-python/pull/3315)
* Make datadog agent source address configurable in Observability Pipelines [#3311](https://github.com/DataDog/datadog-api-client-python/pull/3311)
* Add OpenAPI documentation for keep_unmatched field in ocsf mapper processor  [#3307](https://github.com/DataDog/datadog-api-client-python/pull/3307)
* Add Batch Rows Query Endpoint to Reference Tables API spec [#3304](https://github.com/DataDog/datadog-api-client-python/pull/3304)
* Add apm_metrics query support to dashboard OpenAPI spec [#3301](https://github.com/DataDog/datadog-api-client-python/pull/3301)
* Add Observability Pipelines Amazon S3 Generic destination [#3296](https://github.com/DataDog/datadog-api-client-python/pull/3296)
* [OPA-4681] Update Public API for Splunk HEC destination indexed_fields [#3292](https://github.com/DataDog/datadog-api-client-python/pull/3292)
* RUM - simplify cross-product sampling descriptions on rum-retention-filters API docs [#3254](https://github.com/DataDog/datadog-api-client-python/pull/3254)
* Add `name_aliases` field to `PermissionAttributes` for `ListPermissions` endpoint [#3253](https://github.com/DataDog/datadog-api-client-python/pull/3253)
* Add audit track to list of available org connections [#3250](https://github.com/DataDog/datadog-api-client-python/pull/3250)
* Add partial hierarchy selection to team sync endpoints [#3245](https://github.com/DataDog/datadog-api-client-python/pull/3245)
* Add support for composite queries on monitor variables [#3242](https://github.com/DataDog/datadog-api-client-python/pull/3242)
* Adds OpenTelemetry source support for metrics pipelines [#3238](https://github.com/DataDog/datadog-api-client-python/pull/3238)
* Add Network Path fields to usage summary API [#3232](https://github.com/DataDog/datadog-api-client-python/pull/3232)
* Add bad events support in metric SLOs [#3218](https://github.com/DataDog/datadog-api-client-python/pull/3218)
* dashboards - Add DashboardTab schema and tabs property to Dashboard spec [#3190](https://github.com/DataDog/datadog-api-client-python/pull/3190)
* Add OpenAPI documentation for scorecards endpoints [#3162](https://github.com/DataDog/datadog-api-client-python/pull/3162)
* Add Sankey widget definition to Dashboards api specs [#3057](https://github.com/DataDog/datadog-api-client-python/pull/3057)

### Fixed
* Add security_signals to SecurityMonitoringStandardDataSource [#3394](https://github.com/DataDog/datadog-api-client-python/pull/3394)
* Improve type validation without cache [#3362](https://github.com/DataDog/datadog-api-client-python/pull/3362)
* Fix consistency issues in security monitoring signal triage routes [#3353](https://github.com/DataDog/datadog-api-client-python/pull/3353)
* Add pageStart extension to case management pagination [#3343](https://github.com/DataDog/datadog-api-client-python/pull/3343)
* Fix consistency issues in security monitoring signal triage routes [#3336](https://github.com/DataDog/datadog-api-client-python/pull/3336)

### Deprecated
* Deprecate ListVulnerabilities endpoint [#3333](https://github.com/DataDog/datadog-api-client-python/pull/3333)
* Deprecate appsecspans datasource in SecurityMonitoringStandardDataSource [#3305](https://github.com/DataDog/datadog-api-client-python/pull/3305)

## 2.53.0/2026-04-01

### Added
* Add Synthetics test file upload and download endpoints [#3363](https://github.com/DataDog/datadog-api-client-python/pull/3363)
* document v2 stable mcnulty-web-py3 endpoints [#3360](https://github.com/DataDog/datadog-api-client-python/pull/3360)
* document synthetics API to retrieve fast test result [#3356](https://github.com/DataDog/datadog-api-client-python/pull/3356)
* Add description field to widget definition schemas [#3339](https://github.com/DataDog/datadog-api-client-python/pull/3339)
* Add Widgets API v2 OpenAPI spec [#3338](https://github.com/DataDog/datadog-api-client-python/pull/3338)
* Add bulk triage endpoints for security monitoring signals [#3337](https://github.com/DataDog/datadog-api-client-python/pull/3337)
* Add cost_aggregation parameter to GetEstimatedCostByOrg [#3331](https://github.com/DataDog/datadog-api-client-python/pull/3331)
* Add new endpoints for Test Optimization settings for service [#3326](https://github.com/DataDog/datadog-api-client-python/pull/3326)
* dashboards - Add DashboardTab schema and tabs property to Dashboard spec [#3324](https://github.com/DataDog/datadog-api-client-python/pull/3324)
* Add WildcardWidgetDefinition to Dashboard spec [#3321](https://github.com/DataDog/datadog-api-client-python/pull/3321)
* Add feature flags public api endpoints to api spec [#3317](https://github.com/DataDog/datadog-api-client-python/pull/3317)
* Use openapi-transformer split mechanism for full spec generation [#3316](https://github.com/DataDog/datadog-api-client-python/pull/3316)
* Add v2 deployment gates evaluation endpoints [#3315](https://github.com/DataDog/datadog-api-client-python/pull/3315)
* Make datadog agent source address configurable in Observability Pipelines [#3311](https://github.com/DataDog/datadog-api-client-python/pull/3311)
* Add OpenAPI documentation for keep_unmatched field in ocsf mapper processor  [#3307](https://github.com/DataDog/datadog-api-client-python/pull/3307)
* Add Batch Rows Query Endpoint to Reference Tables API spec [#3304](https://github.com/DataDog/datadog-api-client-python/pull/3304)
* Add apm_metrics query support to dashboard OpenAPI spec [#3301](https://github.com/DataDog/datadog-api-client-python/pull/3301)
* Add Observability Pipelines Amazon S3 Generic destination [#3296](https://github.com/DataDog/datadog-api-client-python/pull/3296)
* [OPA-4681] Update Public API for Splunk HEC destination indexed_fields [#3292](https://github.com/DataDog/datadog-api-client-python/pull/3292)
* RUM - simplify cross-product sampling descriptions on rum-retention-filters API docs [#3254](https://github.com/DataDog/datadog-api-client-python/pull/3254)
* Add `name_aliases` field to `PermissionAttributes` for `ListPermissions` endpoint [#3253](https://github.com/DataDog/datadog-api-client-python/pull/3253)
* Add audit track to list of available org connections [#3250](https://github.com/DataDog/datadog-api-client-python/pull/3250)
* Add partial hierarchy selection to team sync endpoints [#3245](https://github.com/DataDog/datadog-api-client-python/pull/3245)
* Billing_plan field deprecation - correction start date [#3244](https://github.com/DataDog/datadog-api-client-python/pull/3244)
* Add support for composite queries on monitor variables [#3242](https://github.com/DataDog/datadog-api-client-python/pull/3242)
* Add ci_code_coverage_committers to usage API [#3241](https://github.com/DataDog/datadog-api-client-python/pull/3241)
* Expose usage-attribution-types publicly and update attribution descriptions [#3239](https://github.com/DataDog/datadog-api-client-python/pull/3239)
* Adds OpenTelemetry source support for metrics pipelines [#3238](https://github.com/DataDog/datadog-api-client-python/pull/3238)
* Add Edge Devices Monitoring fields to usage summary API [#3234](https://github.com/DataDog/datadog-api-client-python/pull/3234)
* Add new param to api/v2/metrics [#3233](https://github.com/DataDog/datadog-api-client-python/pull/3233)
* Add Network Path fields to usage summary API [#3232](https://github.com/DataDog/datadog-api-client-python/pull/3232)
* Add FormulaAndFunctionEventQueryGroupByFields schema to support flat group_by form [#3230](https://github.com/DataDog/datadog-api-client-python/pull/3230)
* billing_plan field deprecation in billable-summary endpoint [#3226](https://github.com/DataDog/datadog-api-client-python/pull/3226)
* Add OpenAPI spec for LLM Observability Experiments API [#3225](https://github.com/DataDog/datadog-api-client-python/pull/3225)
* Add OCI support to Cloud Security Management Enterprise usage fields [#3220](https://github.com/DataDog/datadog-api-client-python/pull/3220)
* Add bad events support in metric SLOs [#3218](https://github.com/DataDog/datadog-api-client-python/pull/3218)
* Add missing persona_mapping endpoints [#3212](https://github.com/DataDog/datadog-api-client-python/pull/3212)
* Adding Observability Pipelines Secret Management feature support [#3210](https://github.com/DataDog/datadog-api-client-python/pull/3210)
* Workflow Automation - Add Form Trigger [#3209](https://github.com/DataDog/datadog-api-client-python/pull/3209)
* Add Maintenances and minor updates to Status Pages API [#3207](https://github.com/DataDog/datadog-api-client-python/pull/3207)
* Introduce api/v2/integration API endpoint [#3200](https://github.com/DataDog/datadog-api-client-python/pull/3200)
* Add OpenAPI spec for Change Management endpoints [#3198](https://github.com/DataDog/datadog-api-client-python/pull/3198)
* Add sort parameter to detection rules list endpoint [#3194](https://github.com/DataDog/datadog-api-client-python/pull/3194)
* Add documentation for POST api/v2/incidents/import [#3193](https://github.com/DataDog/datadog-api-client-python/pull/3193)
* dashboards - Add DashboardTab schema and tabs property to Dashboard spec [#3190](https://github.com/DataDog/datadog-api-client-python/pull/3190)
* Add public documentation on NDM interface tags endpoint [#3189](https://github.com/DataDog/datadog-api-client-python/pull/3189)
* Post an event v2 API - add a new enum value to links.category field and add pattern validation on changed_resource.name field [#3185](https://github.com/DataDog/datadog-api-client-python/pull/3185)
* Add receives_permissions_from field to Roles API [#3179](https://github.com/DataDog/datadog-api-client-python/pull/3179)
* Add new endpoints for Code Coverage summary information [#3178](https://github.com/DataDog/datadog-api-client-python/pull/3178)
* Adding custom mapper support to Observability Pipelines OCSF Mapper [#3175](https://github.com/DataDog/datadog-api-client-python/pull/3175)
* Add seats API v2 endpoints with error responses and required fields [#3172](https://github.com/DataDog/datadog-api-client-python/pull/3172)
* Timeseries Request Style supports value labels field [#3161](https://github.com/DataDog/datadog-api-client-python/pull/3161)
* Added support for Google Chat Organization Handles Public API [#3150](https://github.com/DataDog/datadog-api-client-python/pull/3150)
* Add Network Path test endpoints to v2 spec [#3144](https://github.com/DataDog/datadog-api-client-python/pull/3144)
* Add OpenAPI documentation for cloud-auth-config service [#3115](https://github.com/DataDog/datadog-api-client-python/pull/3115)
* Add suppression sort by create date [#3100](https://github.com/DataDog/datadog-api-client-python/pull/3100)
* Add specs for new ccm_config endpoints [#3079](https://github.com/DataDog/datadog-api-client-python/pull/3079)
* Add Sankey widget definition to Dashboards api specs [#3057](https://github.com/DataDog/datadog-api-client-python/pull/3057)

### Fixed
* Improve type validation without cache [#3362](https://github.com/DataDog/datadog-api-client-python/pull/3362)
* Fix consistency issues in security monitoring signal triage routes [#3353](https://github.com/DataDog/datadog-api-client-python/pull/3353)
* Add pageStart extension to case management pagination [#3343](https://github.com/DataDog/datadog-api-client-python/pull/3343)
* Fix consistency issues in security monitoring signal triage routes [#3336](https://github.com/DataDog/datadog-api-client-python/pull/3336)
* Fix WidgetNewFixedSpan - timestamps are milliseconds not seconds [#3203](https://github.com/DataDog/datadog-api-client-python/pull/3203)
* Increase validation limit on integration type [#3195](https://github.com/DataDog/datadog-api-client-python/pull/3195)
* Add mandatory filter env parameter to APM services endpoint [#3184](https://github.com/DataDog/datadog-api-client-python/pull/3184)

### Deprecated
* Deprecate ListVulnerabilities endpoint [#3333](https://github.com/DataDog/datadog-api-client-python/pull/3333)
* Deprecate appsecspans datasource in SecurityMonitoringStandardDataSource [#3305](https://github.com/DataDog/datadog-api-client-python/pull/3305)
* Mark legacy non-FnF query fields and WidgetEvent as deprecated in dashboard spec + update Distribuition docs [#3228](https://github.com/DataDog/datadog-api-client-python/pull/3228)

### Changed
* Add sample_attribute to log exclusion filter [#3330](https://github.com/DataDog/datadog-api-client-python/pull/3330)
* Add tags and description fields to the logs nested pipeline type LogsPipelineProcessor [#3319](https://github.com/DataDog/datadog-api-client-python/pull/3319)
* Update documentation for api/v2/metrics endpoint [#3310](https://github.com/DataDog/datadog-api-client-python/pull/3310)
* Use repository_id in DORA deployment GET docs [#3252](https://github.com/DataDog/datadog-api-client-python/pull/3252)
* Observability Pipelines - Updating descriptions and making the tags field optional not required [#3221](https://github.com/DataDog/datadog-api-client-python/pull/3221)
* Fix Restriction Policies API documentation - add missing resource types [#3180](https://github.com/DataDog/datadog-api-client-python/pull/3180)

## 2.52.0/2026-03-06

### Added
* Billing_plan field deprecation - correction start date [#3244](https://github.com/DataDog/datadog-api-client-python/pull/3244)
* Add ci_code_coverage_committers to usage API [#3241](https://github.com/DataDog/datadog-api-client-python/pull/3241)
* Expose usage-attribution-types publicly and update attribution descriptions [#3239](https://github.com/DataDog/datadog-api-client-python/pull/3239)
* Add new param to api/v2/metrics [#3233](https://github.com/DataDog/datadog-api-client-python/pull/3233)
* Add FormulaAndFunctionEventQueryGroupByFields schema to support flat group_by form [#3230](https://github.com/DataDog/datadog-api-client-python/pull/3230)
* billing_plan field deprecation in billable-summary endpoint [#3226](https://github.com/DataDog/datadog-api-client-python/pull/3226)
* Add OpenAPI spec for LLM Observability Experiments API [#3225](https://github.com/DataDog/datadog-api-client-python/pull/3225)
* Add missing persona_mapping endpoints [#3212](https://github.com/DataDog/datadog-api-client-python/pull/3212)
* Adding Observability Pipelines Secret Management feature support [#3210](https://github.com/DataDog/datadog-api-client-python/pull/3210)
* Workflow Automation - Add Form Trigger [#3209](https://github.com/DataDog/datadog-api-client-python/pull/3209)
* Add Maintenances and minor updates to Status Pages API [#3207](https://github.com/DataDog/datadog-api-client-python/pull/3207)
* Introduce api/v2/integration API endpoint [#3200](https://github.com/DataDog/datadog-api-client-python/pull/3200)
* Add OpenAPI spec for Change Management endpoints [#3198](https://github.com/DataDog/datadog-api-client-python/pull/3198)
* Add sort parameter to detection rules list endpoint [#3194](https://github.com/DataDog/datadog-api-client-python/pull/3194)
* Add documentation for POST api/v2/incidents/import [#3193](https://github.com/DataDog/datadog-api-client-python/pull/3193)
* Add public documentation on NDM interface tags endpoint [#3189](https://github.com/DataDog/datadog-api-client-python/pull/3189)
* Post an event v2 API - add a new enum value to links.category field and add pattern validation on changed_resource.name field [#3185](https://github.com/DataDog/datadog-api-client-python/pull/3185)
* Add receives_permissions_from field to Roles API [#3179](https://github.com/DataDog/datadog-api-client-python/pull/3179)
* Add new endpoints for Code Coverage summary information [#3178](https://github.com/DataDog/datadog-api-client-python/pull/3178)
* [Workflow Automation] Add allowedValues to InputSchemaParameters [#3177](https://github.com/DataDog/datadog-api-client-python/pull/3177)
* Cloud SIEM - Add instantaneousBaseline to anomaly detection options [#3176](https://github.com/DataDog/datadog-api-client-python/pull/3176)
* Adding custom mapper support to Observability Pipelines OCSF Mapper [#3175](https://github.com/DataDog/datadog-api-client-python/pull/3175)
* Adding when full option to the Memory Buffer options as well [#3174](https://github.com/DataDog/datadog-api-client-python/pull/3174)
* Add OpenAPI documentation for cache property in dedupe processor in observability pipelines  [#3173](https://github.com/DataDog/datadog-api-client-python/pull/3173)
* Add seats API v2 endpoints with error responses and required fields [#3172](https://github.com/DataDog/datadog-api-client-python/pull/3172)
* Adding Buffer options to Observability Pipeline Destinations [#3159](https://github.com/DataDog/datadog-api-client-python/pull/3159)
* Add Descriptions for OCI Integrations Endpoint OpenAPI Spec [#3152](https://github.com/DataDog/datadog-api-client-python/pull/3152)
* Sync rum-replay endpoints with backend for public documentation [#3151](https://github.com/DataDog/datadog-api-client-python/pull/3151)
* Added support for Google Chat Organization Handles Public API [#3150](https://github.com/DataDog/datadog-api-client-python/pull/3150)
* Add OpenAPI documentation for security monitoring content packs endpoints [#3146](https://github.com/DataDog/datadog-api-client-python/pull/3146)
* Add Network Path test endpoints to v2 spec [#3144](https://github.com/DataDog/datadog-api-client-python/pull/3144)
* Create OpenAPI for incidents config postmortem templates [#3143](https://github.com/DataDog/datadog-api-client-python/pull/3143)
* Add case-management-project resource type for restriction policies [#3139](https://github.com/DataDog/datadog-api-client-python/pull/3139)
* Add OpenAPI documentation for case-rapid-api relationship endpoints [#3135](https://github.com/DataDog/datadog-api-client-python/pull/3135)
* Add new products to usage API docs for ccm_spend_monitored_pro and ccm_spend_monitored_ent [#3133](https://github.com/DataDog/datadog-api-client-python/pull/3133)
* Expose use_legacy_search_syntax flag in the Observability Pipelines API [#3130](https://github.com/DataDog/datadog-api-client-python/pull/3130)
* Add Project and NotificationRule API specs for Case Management [#3128](https://github.com/DataDog/datadog-api-client-python/pull/3128)
* Added spec for flex_logs_starter [#3127](https://github.com/DataDog/datadog-api-client-python/pull/3127)
* Update api spec with additional monitor notification presets [#3126](https://github.com/DataDog/datadog-api-client-python/pull/3126)
* Add public patch DORA deployment endpoint [#3123](https://github.com/DataDog/datadog-api-client-python/pull/3123)
* Add On-Call Trigger to Workflow Automation Public API [#3121](https://github.com/DataDog/datadog-api-client-python/pull/3121)
* Add UpdateFlakyTestState endpoint to Flaky Test Management API [#3118](https://github.com/DataDog/datadog-api-client-python/pull/3118)
* Update api spec with additional monitor notification presets [#3116](https://github.com/DataDog/datadog-api-client-python/pull/3116)
* Add OpenAPI documentation for cloud-auth-config service [#3115](https://github.com/DataDog/datadog-api-client-python/pull/3115)
* Add order_by field to timeseries widget request schema [#3113](https://github.com/DataDog/datadog-api-client-python/pull/3113)
* Add budget validation endpoints [#3112](https://github.com/DataDog/datadog-api-client-python/pull/3112)
* Remove x-unstable property from security findings Jira issues endpoints [#3111](https://github.com/DataDog/datadog-api-client-python/pull/3111)
* Add tags support to Logs Indexes API [#3110](https://github.com/DataDog/datadog-api-client-python/pull/3110)
* Add OpenAPI specification for ServiceNow integration [#3109](https://github.com/DataDog/datadog-api-client-python/pull/3109)
* Add support for routes in datadog logs destination [#3106](https://github.com/DataDog/datadog-api-client-python/pull/3106)
* Create OpenAPI for HAMR endpoints [#3104](https://github.com/DataDog/datadog-api-client-python/pull/3104)
* Create OpenAPI for incidents config global endpoints [#3103](https://github.com/DataDog/datadog-api-client-python/pull/3103)
* Add Synthetics suites CRUD endpoints [#3102](https://github.com/DataDog/datadog-api-client-python/pull/3102)
* Add suppression sort by create date [#3100](https://github.com/DataDog/datadog-api-client-python/pull/3100)
* security_monitoring - Document rules bulk export [#3097](https://github.com/DataDog/datadog-api-client-python/pull/3097)
* Adding datastream to Open Search destination and adding Auth Strategy for Observability Pipeline API [#3096](https://github.com/DataDog/datadog-api-client-python/pull/3096)
* Add OpenAPI for entity risk score api  [#3095](https://github.com/DataDog/datadog-api-client-python/pull/3095)
* Create OpenAPI for SLO status endpoint [#3093](https://github.com/DataDog/datadog-api-client-python/pull/3093)
* Add Network Path Monitors to API Docs [#3086](https://github.com/DataDog/datadog-api-client-python/pull/3086)
* Update metrics all-tags endpoint documentation [#3083](https://github.com/DataDog/datadog-api-client-python/pull/3083)
* Add Status Pages API specs [#3073](https://github.com/DataDog/datadog-api-client-python/pull/3073)
* Add `custom/rulesets` endpoints [#3067](https://github.com/DataDog/datadog-api-client-python/pull/3067)
* Add suppressions to SensitiveDataScannerRule resource [#3050](https://github.com/DataDog/datadog-api-client-python/pull/3050)
* Support decimal sample_rate for RUM retention filters [#3005](https://github.com/DataDog/datadog-api-client-python/pull/3005)

### Deprecated
* Mark legacy non-FnF query fields and WidgetEvent as deprecated in dashboard spec + update Distribuition docs [#3228](https://github.com/DataDog/datadog-api-client-python/pull/3228)
* Mark restricted_roles as deprecated [#3091](https://github.com/DataDog/datadog-api-client-python/pull/3091)

### Fixed
* Fix WidgetNewFixedSpan - timestamps are milliseconds not seconds [#3203](https://github.com/DataDog/datadog-api-client-python/pull/3203)
* Increase validation limit on integration type [#3195](https://github.com/DataDog/datadog-api-client-python/pull/3195)
* Add mandatory filter env parameter to APM services endpoint [#3184](https://github.com/DataDog/datadog-api-client-python/pull/3184)
* Resolve issue where the go client cannot resolve between memoryBuffer and memoryBufferSize options [#3181](https://github.com/DataDog/datadog-api-client-python/pull/3181)
* Fixing typo in comment on delegate auth expiration [#3164](https://github.com/DataDog/datadog-api-client-python/pull/3164)
* [CWS-5817] Add workload_activity rule type to OpenAPI spec [#3138](https://github.com/DataDog/datadog-api-client-python/pull/3138)
* Modify api spec description of create postmortem attachment [#3137](https://github.com/DataDog/datadog-api-client-python/pull/3137)
* Update some SDS status codes [#3089](https://github.com/DataDog/datadog-api-client-python/pull/3089)
* Update api/v2/incidents/id/attachment endpoints documentation [#3059](https://github.com/DataDog/datadog-api-client-python/pull/3059)

### Changed
* [SDTEST-3293] Add history field to flaky test management API [#3160](https://github.com/DataDog/datadog-api-client-python/pull/3160)
* Make id required in patch status pages request schemas, id and attributes required in post/patch status pages request schemas [#3131](https://github.com/DataDog/datadog-api-client-python/pull/3131)
* Fix GetBudget endpoint to return BudgetWithEntries instead of BudgetValidationRequest [#3119](https://github.com/DataDog/datadog-api-client-python/pull/3119)
* Update permissions in docs api for apm retention filters [#3114](https://github.com/DataDog/datadog-api-client-python/pull/3114)
* Vulnerabilities-SBOM endpoints GA - Remove `x-unstable` [#3098](https://github.com/DataDog/datadog-api-client-python/pull/3098)
* Changed Metric SLO to support SLI specification [#2964](https://github.com/DataDog/datadog-api-client-python/pull/2964)

## 2.51.0/2026-02-17

### Fixed
* Add mandatory filter env parameter to APM services endpoint [#3184](https://github.com/DataDog/datadog-api-client-python/pull/3184)
* Resolve issue where the go client cannot resolve between memoryBuffer and memoryBufferSize options [#3181](https://github.com/DataDog/datadog-api-client-python/pull/3181)
* Fixing typo in comment on delegate auth expiration [#3164](https://github.com/DataDog/datadog-api-client-python/pull/3164)
* [CWS-5817] Add workload_activity rule type to OpenAPI spec [#3138](https://github.com/DataDog/datadog-api-client-python/pull/3138)
* Modify api spec description of create postmortem attachment [#3137](https://github.com/DataDog/datadog-api-client-python/pull/3137)
* Update some SDS status codes [#3089](https://github.com/DataDog/datadog-api-client-python/pull/3089)
* Update api/v2/incidents/id/attachment endpoints documentation [#3059](https://github.com/DataDog/datadog-api-client-python/pull/3059)
* remove duplicate sync_enabled field for PATCH Reference Tables request schema [#2963](https://github.com/DataDog/datadog-api-client-python/pull/2963)

### Added
* Add new endpoints for Code Coverage summary information [#3178](https://github.com/DataDog/datadog-api-client-python/pull/3178)
* [Workflow Automation] Add allowedValues to InputSchemaParameters [#3177](https://github.com/DataDog/datadog-api-client-python/pull/3177)
* Cloud SIEM - Add instantaneousBaseline to anomaly detection options [#3176](https://github.com/DataDog/datadog-api-client-python/pull/3176)
* Adding when full option to the Memory Buffer options as well [#3174](https://github.com/DataDog/datadog-api-client-python/pull/3174)
* Add OpenAPI documentation for cache property in dedupe processor in observability pipelines  [#3173](https://github.com/DataDog/datadog-api-client-python/pull/3173)
* Adding Buffer options to Observability Pipeline Destinations [#3159](https://github.com/DataDog/datadog-api-client-python/pull/3159)
* Add Descriptions for OCI Integrations Endpoint OpenAPI Spec [#3152](https://github.com/DataDog/datadog-api-client-python/pull/3152)
* Sync rum-replay endpoints with backend for public documentation [#3151](https://github.com/DataDog/datadog-api-client-python/pull/3151)
* Add OpenAPI documentation for security monitoring content packs endpoints [#3146](https://github.com/DataDog/datadog-api-client-python/pull/3146)
* Create OpenAPI for incidents config postmortem templates [#3143](https://github.com/DataDog/datadog-api-client-python/pull/3143)
* Add case-management-project resource type for restriction policies [#3139](https://github.com/DataDog/datadog-api-client-python/pull/3139)
* Add OpenAPI documentation for case-rapid-api relationship endpoints [#3135](https://github.com/DataDog/datadog-api-client-python/pull/3135)
* Add new products to usage API docs for ccm_spend_monitored_pro and ccm_spend_monitored_ent [#3133](https://github.com/DataDog/datadog-api-client-python/pull/3133)
* Expose use_legacy_search_syntax flag in the Observability Pipelines API [#3130](https://github.com/DataDog/datadog-api-client-python/pull/3130)
* Add Project and NotificationRule API specs for Case Management [#3128](https://github.com/DataDog/datadog-api-client-python/pull/3128)
* Added spec for flex_logs_starter [#3127](https://github.com/DataDog/datadog-api-client-python/pull/3127)
* Update api spec with additional monitor notification presets [#3126](https://github.com/DataDog/datadog-api-client-python/pull/3126)
* Add public patch DORA deployment endpoint [#3123](https://github.com/DataDog/datadog-api-client-python/pull/3123)
* Add On-Call Trigger to Workflow Automation Public API [#3121](https://github.com/DataDog/datadog-api-client-python/pull/3121)
* Add UpdateFlakyTestState endpoint to Flaky Test Management API [#3118](https://github.com/DataDog/datadog-api-client-python/pull/3118)
* Update api spec with additional monitor notification presets [#3116](https://github.com/DataDog/datadog-api-client-python/pull/3116)
* Add order_by field to timeseries widget request schema [#3113](https://github.com/DataDog/datadog-api-client-python/pull/3113)
* Add budget validation endpoints [#3112](https://github.com/DataDog/datadog-api-client-python/pull/3112)
* Remove x-unstable property from security findings Jira issues endpoints [#3111](https://github.com/DataDog/datadog-api-client-python/pull/3111)
* Add tags support to Logs Indexes API [#3110](https://github.com/DataDog/datadog-api-client-python/pull/3110)
* Add OpenAPI specification for ServiceNow integration [#3109](https://github.com/DataDog/datadog-api-client-python/pull/3109)
* Add support for routes in datadog logs destination [#3106](https://github.com/DataDog/datadog-api-client-python/pull/3106)
* Create OpenAPI for HAMR endpoints [#3104](https://github.com/DataDog/datadog-api-client-python/pull/3104)
* Create OpenAPI for incidents config global endpoints [#3103](https://github.com/DataDog/datadog-api-client-python/pull/3103)
* Add Synthetics suites CRUD endpoints [#3102](https://github.com/DataDog/datadog-api-client-python/pull/3102)
* security_monitoring - Document rules bulk export [#3097](https://github.com/DataDog/datadog-api-client-python/pull/3097)
* Adding datastream to Open Search destination and adding Auth Strategy for Observability Pipeline API [#3096](https://github.com/DataDog/datadog-api-client-python/pull/3096)
* Add OpenAPI for entity risk score api  [#3095](https://github.com/DataDog/datadog-api-client-python/pull/3095)
* Add OpenAPI specification for collab-general service [#3094](https://github.com/DataDog/datadog-api-client-python/pull/3094)
* Create OpenAPI for SLO status endpoint [#3093](https://github.com/DataDog/datadog-api-client-python/pull/3093)
* Add missing incident attachments documentation [#3088](https://github.com/DataDog/datadog-api-client-python/pull/3088)
* Add Network Path Monitors to API Docs [#3086](https://github.com/DataDog/datadog-api-client-python/pull/3086)
* Update metrics all-tags endpoint documentation [#3083](https://github.com/DataDog/datadog-api-client-python/pull/3083)
* Add subtest for synthetics multistep tests [#3078](https://github.com/DataDog/datadog-api-client-python/pull/3078)
* feat - Add data-quality alert monitor type support [#3076](https://github.com/DataDog/datadog-api-client-python/pull/3076)
* Add Status Pages API specs [#3073](https://github.com/DataDog/datadog-api-client-python/pull/3073)
* Add a new end point that allows the SPA recommendation to be called without the shard parameter [#3069](https://github.com/DataDog/datadog-api-client-python/pull/3069)
* Add `custom/rulesets` endpoints [#3067](https://github.com/DataDog/datadog-api-client-python/pull/3067)
* Add Critical Assets specs to security_monitoring feature [#3065](https://github.com/DataDog/datadog-api-client-python/pull/3065)
* Add new Observability Pipelines components [#3060](https://github.com/DataDog/datadog-api-client-python/pull/3060)
* Add Synthetics suites CRUD endpoints [#3055](https://github.com/DataDog/datadog-api-client-python/pull/3055)
* Specify accepted types for UpsertRows values [#3053](https://github.com/DataDog/datadog-api-client-python/pull/3053)
* Add new bits_ai usage attribution type to Usage Attribution Public API Documentation [#3052](https://github.com/DataDog/datadog-api-client-python/pull/3052)
* Add suppressions to SensitiveDataScannerRule resource [#3050](https://github.com/DataDog/datadog-api-client-python/pull/3050)
* Add Product Analytics Server-Side Events API endpoint [#3047](https://github.com/DataDog/datadog-api-client-python/pull/3047)
* Update /api/v2/cases endpoint to add custom attributes support [#3045](https://github.com/DataDog/datadog-api-client-python/pull/3045)
* Add subtest for synthetics multistep tests [#3042](https://github.com/DataDog/datadog-api-client-python/pull/3042)
* Add `query` param in rules list endpoint [#3034](https://github.com/DataDog/datadog-api-client-python/pull/3034)
* Add Security Findings Public API beta endpoints [#3020](https://github.com/DataDog/datadog-api-client-python/pull/3020)
* Added spec for flex_stored_logs [#3010](https://github.com/DataDog/datadog-api-client-python/pull/3010)
* Support decimal sample_rate for RUM retention filters [#3005](https://github.com/DataDog/datadog-api-client-python/pull/3005)
* Add bar chart widget to Dashboards API [#2992](https://github.com/DataDog/datadog-api-client-python/pull/2992)
* Update distribution and heatmap's `markers` ,`num_buckets` properties and allowed request/query [#2991](https://github.com/DataDog/datadog-api-client-python/pull/2991)
* Add region_filter_configs and is_global_location_enabled to v2 GCP API [#2983](https://github.com/DataDog/datadog-api-client-python/pull/2983)
* Add documentation for synthetics global variable jsonpatch endpoint [#2968](https://github.com/DataDog/datadog-api-client-python/pull/2968)

### Changed
* [SDTEST-3293] Add history field to flaky test management API [#3160](https://github.com/DataDog/datadog-api-client-python/pull/3160)
* Make id required in patch status pages request schemas, id and attributes required in post/patch status pages request schemas [#3131](https://github.com/DataDog/datadog-api-client-python/pull/3131)
* Fix GetBudget endpoint to return BudgetWithEntries instead of BudgetValidationRequest [#3119](https://github.com/DataDog/datadog-api-client-python/pull/3119)
* Update permissions in docs api for apm retention filters [#3114](https://github.com/DataDog/datadog-api-client-python/pull/3114)
* Vulnerabilities-SBOM endpoints GA - Remove `x-unstable` [#3098](https://github.com/DataDog/datadog-api-client-python/pull/3098)
* Add pagination and sorting parameters on suppression list [#3080](https://github.com/DataDog/datadog-api-client-python/pull/3080)
* Remove steps from certain expected synthetics api response [#3051](https://github.com/DataDog/datadog-api-client-python/pull/3051)
* Changed Metric SLO to support SLI specification [#2964](https://github.com/DataDog/datadog-api-client-python/pull/2964)

### Deprecated
* Mark restricted_roles as deprecated [#3091](https://github.com/DataDog/datadog-api-client-python/pull/3091)
* Update docs for Security Finding API endpoints [#3074](https://github.com/DataDog/datadog-api-client-python/pull/3074)

### Removed
* Revert - Update specs for AWS account updates and creation for CCM configs [#3063](https://github.com/DataDog/datadog-api-client-python/pull/3063)

## 2.50.0/2026-01-15

### Added
* Add subtest for synthetics multistep tests [#3078](https://github.com/DataDog/datadog-api-client-python/pull/3078)
* feat - Add data-quality alert monitor type support [#3076](https://github.com/DataDog/datadog-api-client-python/pull/3076)
* Add a new end point that allows the SPA recommendation to be called without the shard parameter [#3069](https://github.com/DataDog/datadog-api-client-python/pull/3069)
* Add Critical Assets specs to security_monitoring feature [#3065](https://github.com/DataDog/datadog-api-client-python/pull/3065)
* Add new Observability Pipelines components [#3060](https://github.com/DataDog/datadog-api-client-python/pull/3060)
* Specify accepted types for UpsertRows values [#3053](https://github.com/DataDog/datadog-api-client-python/pull/3053)
* Add new bits_ai usage attribution type to Usage Attribution Public API Documentation [#3052](https://github.com/DataDog/datadog-api-client-python/pull/3052)
* Add Product Analytics Server-Side Events API endpoint [#3047](https://github.com/DataDog/datadog-api-client-python/pull/3047)
* Update /api/v2/cases endpoint to add custom attributes support [#3045](https://github.com/DataDog/datadog-api-client-python/pull/3045)
* Add subtest for synthetics multistep tests [#3042](https://github.com/DataDog/datadog-api-client-python/pull/3042)
* Documentation for team notifications API [#3041](https://github.com/DataDog/datadog-api-client-python/pull/3041)
* Add `query` param in rules list endpoint [#3034](https://github.com/DataDog/datadog-api-client-python/pull/3034)
* [RQ-7160] Add llm_spans and deprecate llm_observability [#3026](https://github.com/DataDog/datadog-api-client-python/pull/3026)
* Add display_name to Observability Pipeline processors [#3024](https://github.com/DataDog/datadog-api-client-python/pull/3024)
* Add a new includeDiscovered query parameter to Software Catalog APIs [#3021](https://github.com/DataDog/datadog-api-client-python/pull/3021)
* Add Security Findings Public API beta endpoints [#3020](https://github.com/DataDog/datadog-api-client-python/pull/3020)
* Add routes for managing On-Call user notification rules [#3019](https://github.com/DataDog/datadog-api-client-python/pull/3019)
* Add anomaly detection options to security monitoring rules [#3017](https://github.com/DataDog/datadog-api-client-python/pull/3017)
* Remove preview/unstable tags from GitHub team sync and connections endpoints [#3015](https://github.com/DataDog/datadog-api-client-python/pull/3015)
* Added spec for flex_stored_logs [#3010](https://github.com/DataDog/datadog-api-client-python/pull/3010)
* Update security finding triage specs [#3009](https://github.com/DataDog/datadog-api-client-python/pull/3009)
* Add routes for managing On-Call user notification channels [#3004](https://github.com/DataDog/datadog-api-client-python/pull/3004)
* Add host field to Post an event V2 API [#3002](https://github.com/DataDog/datadog-api-client-python/pull/3002)
* Add `GET /api/v2/apm/services` endpoint to public documentation [#2999](https://github.com/DataDog/datadog-api-client-python/pull/2999)
* Dashboards - Add semantic_mode support to FormulaAndFunctionMetricQueryDefinition [#2993](https://github.com/DataDog/datadog-api-client-python/pull/2993)
* Add bar chart widget to Dashboards API [#2992](https://github.com/DataDog/datadog-api-client-python/pull/2992)
* Update distribution and heatmap's `markers` ,`num_buckets` properties and allowed request/query [#2991](https://github.com/DataDog/datadog-api-client-python/pull/2991)
* Cloud SIEM - Add instantaneousBaseline feature parameter. [#2990](https://github.com/DataDog/datadog-api-client-python/pull/2990)
* Add new fields to usage metering api spec [#2988](https://github.com/DataDog/datadog-api-client-python/pull/2988)
* Add region_filter_configs and is_global_location_enabled to v2 GCP API [#2983](https://github.com/DataDog/datadog-api-client-python/pull/2983)
* update geomap widget definition about `conditional_format` and `text_formats` and view focus [#2981](https://github.com/DataDog/datadog-api-client-python/pull/2981)
* On-Call Add positioned schedule policy target [#2976](https://github.com/DataDog/datadog-api-client-python/pull/2976)
* Add documentation for synthetics global variable jsonpatch endpoint [#2968](https://github.com/DataDog/datadog-api-client-python/pull/2968)
* Add new endpoint for listing rules for a gate [#2966](https://github.com/DataDog/datadog-api-client-python/pull/2966)
* Add Row Update Endpoints to Reference Tables API spec [#2956](https://github.com/DataDog/datadog-api-client-python/pull/2956)
* Add Support for Monitor Assets [#2935](https://github.com/DataDog/datadog-api-client-python/pull/2935)

### Deprecated
* Update docs for Security Finding API endpoints [#3074](https://github.com/DataDog/datadog-api-client-python/pull/3074)

### Removed
* Revert - Update specs for AWS account updates and creation for CCM configs [#3063](https://github.com/DataDog/datadog-api-client-python/pull/3063)
* Tag security findings Jira endpoints as unstable [#2997](https://github.com/DataDog/datadog-api-client-python/pull/2997)

### Changed
* Remove steps from certain expected synthetics api response [#3051](https://github.com/DataDog/datadog-api-client-python/pull/3051)
* Mark Incident Impact Endpoints stable [#3016](https://github.com/DataDog/datadog-api-client-python/pull/3016)
* Vulnerability Management - Update ListVulnerabilities endpoint query params and response schema [#3008](https://github.com/DataDog/datadog-api-client-python/pull/3008)
* Update specs for AWS account updates and creation for CCM configs [#3001](https://github.com/DataDog/datadog-api-client-python/pull/3001)
* Add documentation for GET, POST, PATCH, and DELETE api/v2/incidents/incident_id/attachments endpoints [#2995](https://github.com/DataDog/datadog-api-client-python/pull/2995)
* add suppression version history [#2975](https://github.com/DataDog/datadog-api-client-python/pull/2975)
* Add Security Finding Ticketing endpoints [#2970](https://github.com/DataDog/datadog-api-client-python/pull/2970)
* Add processors groups to Observability Pipelines [#2929](https://github.com/DataDog/datadog-api-client-python/pull/2929)

### Fixed
* Add field attribute to the Workload Protection hash action [#2972](https://github.com/DataDog/datadog-api-client-python/pull/2972)
* remove duplicate sync_enabled field for PATCH Reference Tables request schema [#2963](https://github.com/DataDog/datadog-api-client-python/pull/2963)

## 2.49.0/2026-01-08

### Added
* Add new bits_ai usage attribution type to Usage Attribution Public API Documentation [#3052](https://github.com/DataDog/datadog-api-client-python/pull/3052)
* Add Product Analytics Server-Side Events API endpoint [#3047](https://github.com/DataDog/datadog-api-client-python/pull/3047)
* Update /api/v2/cases endpoint to add custom attributes support [#3045](https://github.com/DataDog/datadog-api-client-python/pull/3045)
* Documentation for team notifications API [#3041](https://github.com/DataDog/datadog-api-client-python/pull/3041)
* [RQ-7160] Add llm_spans and deprecate llm_observability [#3026](https://github.com/DataDog/datadog-api-client-python/pull/3026)
* Add display_name to Observability Pipeline processors [#3024](https://github.com/DataDog/datadog-api-client-python/pull/3024)
* Add a new includeDiscovered query parameter to Software Catalog APIs [#3021](https://github.com/DataDog/datadog-api-client-python/pull/3021)
* Add routes for managing On-Call user notification rules [#3019](https://github.com/DataDog/datadog-api-client-python/pull/3019)
* Add anomaly detection options to security monitoring rules [#3017](https://github.com/DataDog/datadog-api-client-python/pull/3017)
* Remove preview/unstable tags from GitHub team sync and connections endpoints [#3015](https://github.com/DataDog/datadog-api-client-python/pull/3015)
* Added spec for flex_stored_logs [#3010](https://github.com/DataDog/datadog-api-client-python/pull/3010)
* Update security finding triage specs [#3009](https://github.com/DataDog/datadog-api-client-python/pull/3009)
* Add routes for managing On-Call user notification channels [#3004](https://github.com/DataDog/datadog-api-client-python/pull/3004)
* Add host field to Post an event V2 API [#3002](https://github.com/DataDog/datadog-api-client-python/pull/3002)
* Add `GET /api/v2/apm/services` endpoint to public documentation [#2999](https://github.com/DataDog/datadog-api-client-python/pull/2999)
* Dashboards - Add semantic_mode support to FormulaAndFunctionMetricQueryDefinition [#2993](https://github.com/DataDog/datadog-api-client-python/pull/2993)
* Cloud SIEM - Add instantaneousBaseline feature parameter. [#2990](https://github.com/DataDog/datadog-api-client-python/pull/2990)
* Add new fields to usage metering api spec [#2988](https://github.com/DataDog/datadog-api-client-python/pull/2988)
* update geomap widget definition about `conditional_format` and `text_formats` and view focus [#2981](https://github.com/DataDog/datadog-api-client-python/pull/2981)
* On-Call Add positioned schedule policy target [#2976](https://github.com/DataDog/datadog-api-client-python/pull/2976)
* Add documentation for synthetics global variable jsonpatch endpoint [#2968](https://github.com/DataDog/datadog-api-client-python/pull/2968)
* Introduced new APIs to manage team hierarchy links [#2967](https://github.com/DataDog/datadog-api-client-python/pull/2967)
* Add new endpoint for listing rules for a gate [#2966](https://github.com/DataDog/datadog-api-client-python/pull/2966)
* Add Row Update Endpoints to Reference Tables API spec [#2956](https://github.com/DataDog/datadog-api-client-python/pull/2956)
* Add Support for Monitor Assets [#2935](https://github.com/DataDog/datadog-api-client-python/pull/2935)

### Changed
* Remove steps from certain expected synthetics api response [#3051](https://github.com/DataDog/datadog-api-client-python/pull/3051)
* Mark Incident Impact Endpoints stable [#3016](https://github.com/DataDog/datadog-api-client-python/pull/3016)
* Vulnerability Management - Update ListVulnerabilities endpoint query params and response schema [#3008](https://github.com/DataDog/datadog-api-client-python/pull/3008)
* Update specs for AWS account updates and creation for CCM configs [#3001](https://github.com/DataDog/datadog-api-client-python/pull/3001)
* Add documentation for GET, POST, PATCH, and DELETE api/v2/incidents/incident_id/attachments endpoints [#2995](https://github.com/DataDog/datadog-api-client-python/pull/2995)
* add suppression version history [#2975](https://github.com/DataDog/datadog-api-client-python/pull/2975)
* Add Security Finding Ticketing endpoints [#2970](https://github.com/DataDog/datadog-api-client-python/pull/2970)
* Add processors groups to Observability Pipelines [#2929](https://github.com/DataDog/datadog-api-client-python/pull/2929)

### Removed
* Tag security findings Jira endpoints as unstable [#2997](https://github.com/DataDog/datadog-api-client-python/pull/2997)

### Fixed
* Add field attribute to the Workload Protection hash action [#2972](https://github.com/DataDog/datadog-api-client-python/pull/2972)

## 2.48.0/2025-12-17

### Changed
* Mark Incident Impact Endpoints stable [#3016](https://github.com/DataDog/datadog-api-client-python/pull/3016)
* Vulnerability Management - Update ListVulnerabilities endpoint query params and response schema [#3008](https://github.com/DataDog/datadog-api-client-python/pull/3008)
* Update specs for AWS account updates and creation for CCM configs [#3001](https://github.com/DataDog/datadog-api-client-python/pull/3001)
* add suppression version history [#2975](https://github.com/DataDog/datadog-api-client-python/pull/2975)
* Add Security Finding Ticketing endpoints [#2970](https://github.com/DataDog/datadog-api-client-python/pull/2970)
* Flatten file_metadata response schema to avoid OneOf unmarshaling issues [#2955](https://github.com/DataDog/datadog-api-client-python/pull/2955)
* Add processors groups to Observability Pipelines [#2929](https://github.com/DataDog/datadog-api-client-python/pull/2929)

### Added
* Update security finding triage specs [#3009](https://github.com/DataDog/datadog-api-client-python/pull/3009)
* Add routes for managing On-Call user notification channels [#3004](https://github.com/DataDog/datadog-api-client-python/pull/3004)
* Add host field to Post an event V2 API [#3002](https://github.com/DataDog/datadog-api-client-python/pull/3002)
* Add `GET /api/v2/apm/services` endpoint to public documentation [#2999](https://github.com/DataDog/datadog-api-client-python/pull/2999)
* Dashboards - Add semantic_mode support to FormulaAndFunctionMetricQueryDefinition [#2993](https://github.com/DataDog/datadog-api-client-python/pull/2993)
* Cloud SIEM - Add instantaneousBaseline feature parameter. [#2990](https://github.com/DataDog/datadog-api-client-python/pull/2990)
* Add new fields to usage metering api spec [#2988](https://github.com/DataDog/datadog-api-client-python/pull/2988)
* update geomap widget definition about `conditional_format` and `text_formats` and view focus [#2981](https://github.com/DataDog/datadog-api-client-python/pull/2981)
* On-Call Add positioned schedule policy target [#2976](https://github.com/DataDog/datadog-api-client-python/pull/2976)
* Introduced new APIs to manage team hierarchy links [#2967](https://github.com/DataDog/datadog-api-client-python/pull/2967)
* Add new endpoint for listing rules for a gate [#2966](https://github.com/DataDog/datadog-api-client-python/pull/2966)
* Add Row Update Endpoints to Reference Tables API spec [#2956](https://github.com/DataDog/datadog-api-client-python/pull/2956)
* Add incident management seats  to spec [#2953](https://github.com/DataDog/datadog-api-client-python/pull/2953)
* Support provisioning teams from external sources [#2952](https://github.com/DataDog/datadog-api-client-python/pull/2952)
* security_monitoring - Add signalOutput field to ThreatHuntingJobResponseAttributes schema [#2950](https://github.com/DataDog/datadog-api-client-python/pull/2950)
* Add filter.scope to Monitor Notification Rules [#2947](https://github.com/DataDog/datadog-api-client-python/pull/2947)
* Allow providing a custom retry policy. [#2946](https://github.com/DataDog/datadog-api-client-python/pull/2946)
* Add suppression tags [#2939](https://github.com/DataDog/datadog-api-client-python/pull/2939)
* Add Team Connection API Documentation [#2936](https://github.com/DataDog/datadog-api-client-python/pull/2936)
* Add Support for Monitor Assets [#2935](https://github.com/DataDog/datadog-api-client-python/pull/2935)
* Add new summary keys for new standalone billing dimensions [#2934](https://github.com/DataDog/datadog-api-client-python/pull/2934)
* Add Bits AI Investigations and On-Call to  API specs [#2930](https://github.com/DataDog/datadog-api-client-python/pull/2930)
* Add `PreviewCatalogEntities` [#2926](https://github.com/DataDog/datadog-api-client-python/pull/2926)
* Sync 'audience_management.yaml' files with backend [#2921](https://github.com/DataDog/datadog-api-client-python/pull/2921)
* Add api specs for deployment gates [#2893](https://github.com/DataDog/datadog-api-client-python/pull/2893)
* Add last_login_time to Users v2 API [#2881](https://github.com/DataDog/datadog-api-client-python/pull/2881)
* [DELA-208] Adding delegated token authentication in python client [#2860](https://github.com/DataDog/datadog-api-client-python/pull/2860)

### Removed
* Tag security findings Jira endpoints as unstable [#2997](https://github.com/DataDog/datadog-api-client-python/pull/2997)

### Fixed
* Add field attribute to the Workload Protection hash action [#2972](https://github.com/DataDog/datadog-api-client-python/pull/2972)
* obs_pipelines: make google auth optional [#2961](https://github.com/DataDog/datadog-api-client-python/pull/2961)
* Add 408s to retries to Python API Client [#2945](https://github.com/DataDog/datadog-api-client-python/pull/2945)

### Deprecated
* [api-spec] Mark PATCH /api/v2/incidents/incident_id/attachments endpoint as deprecated [#2937](https://github.com/DataDog/datadog-api-client-python/pull/2937)
* [METEXP-2068] Deprecate api/v1/search Endpoint [#2931](https://github.com/DataDog/datadog-api-client-python/pull/2931)

## 2.47.0/2025-12-08

### Added
* On-Call Add positioned schedule policy target [#2976](https://github.com/DataDog/datadog-api-client-python/pull/2976)
* Introduced new APIs to manage team hierarchy links [#2967](https://github.com/DataDog/datadog-api-client-python/pull/2967)
* Add Row Update Endpoints to Reference Tables API spec [#2956](https://github.com/DataDog/datadog-api-client-python/pull/2956)
* Add incident management seats  to spec [#2953](https://github.com/DataDog/datadog-api-client-python/pull/2953)
* Support provisioning teams from external sources [#2952](https://github.com/DataDog/datadog-api-client-python/pull/2952)
* security_monitoring - Add signalOutput field to ThreatHuntingJobResponseAttributes schema [#2950](https://github.com/DataDog/datadog-api-client-python/pull/2950)
* Add filter.scope to Monitor Notification Rules [#2947](https://github.com/DataDog/datadog-api-client-python/pull/2947)
* Allow providing a custom retry policy. [#2946](https://github.com/DataDog/datadog-api-client-python/pull/2946)
* Add suppression tags [#2939](https://github.com/DataDog/datadog-api-client-python/pull/2939)
* Add Team Connection API Documentation [#2936](https://github.com/DataDog/datadog-api-client-python/pull/2936)

### Changed
* Add Security Finding Ticketing endpoints [#2970](https://github.com/DataDog/datadog-api-client-python/pull/2970)
* Flatten file_metadata response schema to avoid OneOf unmarshaling issues [#2955](https://github.com/DataDog/datadog-api-client-python/pull/2955)

### Fixed
* obs_pipelines: make google auth optional [#2961](https://github.com/DataDog/datadog-api-client-python/pull/2961)
* Add 408s to retries to Python API Client [#2945](https://github.com/DataDog/datadog-api-client-python/pull/2945)

### Deprecated
* [api-spec] Mark PATCH /api/v2/incidents/incident_id/attachments endpoint as deprecated [#2937](https://github.com/DataDog/datadog-api-client-python/pull/2937)

## 2.46.0/2025-11-14

### Added
* Allow providing a custom retry policy. [#2946](https://github.com/DataDog/datadog-api-client-python/pull/2946)
* Add suppression tags [#2939](https://github.com/DataDog/datadog-api-client-python/pull/2939)
* Add Team Connection API Documentation [#2936](https://github.com/DataDog/datadog-api-client-python/pull/2936)
* Add new summary keys for new standalone billing dimensions [#2934](https://github.com/DataDog/datadog-api-client-python/pull/2934)
* Add Bits AI Investigations and On-Call to  API specs [#2930](https://github.com/DataDog/datadog-api-client-python/pull/2930)
* Add `PreviewCatalogEntities` [#2926](https://github.com/DataDog/datadog-api-client-python/pull/2926)
* Dashboards - Add on_call_events datasources [#2923](https://github.com/DataDog/datadog-api-client-python/pull/2923)
* Sync 'audience_management.yaml' files with backend [#2921](https://github.com/DataDog/datadog-api-client-python/pull/2921)
* 📝 [LOGSAC-1298] Add logs-pipeline type to restriction policy OpenAPI spec [#2916](https://github.com/DataDog/datadog-api-client-python/pull/2916)
* Security Monitoring - Update Signal Archive Reasons [#2914](https://github.com/DataDog/datadog-api-client-python/pull/2914)
* Add endpoints for Software Composition Analysis [#2911](https://github.com/DataDog/datadog-api-client-python/pull/2911)
* Add New Serverless Summary Entries to Api Spec [#2900](https://github.com/DataDog/datadog-api-client-python/pull/2900)

### Fixed
* Add 408s to retries to Python API Client [#2945](https://github.com/DataDog/datadog-api-client-python/pull/2945)

### Deprecated
* [api-spec] Mark PATCH /api/v2/incidents/incident_id/attachments endpoint as deprecated [#2937](https://github.com/DataDog/datadog-api-client-python/pull/2937)
* [METEXP-2068] Deprecate api/v1/search Endpoint [#2931](https://github.com/DataDog/datadog-api-client-python/pull/2931)

### Security
* [SINT-4258] Use PyPI OIDC when releasing [#2925](https://github.com/DataDog/datadog-api-client-python/pull/2925)

### Changed
* Rename historical job API endpoints to threat hunting [#2912](https://github.com/DataDog/datadog-api-client-python/pull/2912)

## 2.45.0/2025-10-27

### Added
* Add endpoints for Software Composition Analysis [#2911](https://github.com/DataDog/datadog-api-client-python/pull/2911)
* Add support for `Schema Processor` in `Logs Pipelines` [#2892](https://github.com/DataDog/datadog-api-client-python/pull/2892)
* Add new DeleteAssignee endpoint to Error Tracking APIs [#2886](https://github.com/DataDog/datadog-api-client-python/pull/2886)
* document agentless GCP scan options CRUD endpoints [#2883](https://github.com/DataDog/datadog-api-client-python/pull/2883)
* Document `/api/v2/roles/templates`  [#2871](https://github.com/DataDog/datadog-api-client-python/pull/2871)
* Add Reference Tables API spec [#2868](https://github.com/DataDog/datadog-api-client-python/pull/2868)
* Add blockedRequestPatterns to synthetics browser test options [#2864](https://github.com/DataDog/datadog-api-client-python/pull/2864)
* Add `BulkDeleteDatastoreItems` to Datastore API spec [#2863](https://github.com/DataDog/datadog-api-client-python/pull/2863)
* Add some missing Workload Protection agent rule fields [#2862](https://github.com/DataDog/datadog-api-client-python/pull/2862)
* Add AzureScanOptions to agentless scanning API [#2859](https://github.com/DataDog/datadog-api-client-python/pull/2859)

### Fixed
* Fix formatter to handle dict keys with special characters [#2891](https://github.com/DataDog/datadog-api-client-python/pull/2891)
* Update the summary name for get a tag pipeline ruleset. [#2887](https://github.com/DataDog/datadog-api-client-python/pull/2887)

### Changed
* Include mention to new scanned-assets-metadata endpoint on container images v1 endpoint [#2890](https://github.com/DataDog/datadog-api-client-python/pull/2890)
* Include mention to new scanned-assets-metadata endpoint on hosts v1 endpoint [#2889](https://github.com/DataDog/datadog-api-client-python/pull/2889)
* security_monitoring - Add indexes to deprecate index in ruleQuery [#2884](https://github.com/DataDog/datadog-api-client-python/pull/2884)
* Add support for vulnerability management - Add ListScannedAssetsMetadata new endpoint and update existing ones [#2882](https://github.com/DataDog/datadog-api-client-python/pull/2882)
* Update description, operationId and examples for tag pipeline and custom allocation rules [#2877](https://github.com/DataDog/datadog-api-client-python/pull/2877)

## 2.44.0/2025-09-30

### Added
* Add API Key ID to rum application response [#2857](https://github.com/DataDog/datadog-api-client-python/pull/2857)
* Add suppression list query string parameter [#2856](https://github.com/DataDog/datadog-api-client-python/pull/2856)
* Add datastore trigger to workflows public API  [#2853](https://github.com/DataDog/datadog-api-client-python/pull/2853)
* Add Google PubSub destination to the Observability Pipelines API [#2844](https://github.com/DataDog/datadog-api-client-python/pull/2844)
* Add API spec for AWS Integrations standard and resource collection IAM permissions [#2842](https://github.com/DataDog/datadog-api-client-python/pull/2842)
* Publish new incident impact APIs [#2837](https://github.com/DataDog/datadog-api-client-python/pull/2837)
* Add product analytics to FormulaAndFunctionEventsDataSource [#2836](https://github.com/DataDog/datadog-api-client-python/pull/2836)
* Add sequence detection to security monitoring rules [#2833](https://github.com/DataDog/datadog-api-client-python/pull/2833)
* Add Query Parameters to ListOrgConnections Endpoint [#2830](https://github.com/DataDog/datadog-api-client-python/pull/2830)
* Add Incident Notification Rules Public Spec [#2825](https://github.com/DataDog/datadog-api-client-python/pull/2825)
* Update v1 and v2 GCP API specs to support `monitored_resource_configs` [#2823](https://github.com/DataDog/datadog-api-client-python/pull/2823)
* Add Incident Notification Template Public Docs [#2819](https://github.com/DataDog/datadog-api-client-python/pull/2819)
* Add Cross Org API to Open API specs [#2818](https://github.com/DataDog/datadog-api-client-python/pull/2818)
* Add Public Delete Dora Events Endpoints [#2817](https://github.com/DataDog/datadog-api-client-python/pull/2817)
* Add readonly ID of synthetics test steps [#2814](https://github.com/DataDog/datadog-api-client-python/pull/2814)
* Create Cloud SIEM histsignals endpoints [#2813](https://github.com/DataDog/datadog-api-client-python/pull/2813)

### Fixed
* Remove any references to synthetics test suites [#2848](https://github.com/DataDog/datadog-api-client-python/pull/2848)
* Security Monitoring - Fix payload of Validation Endpoint for Suppressions [#2815](https://github.com/DataDog/datadog-api-client-python/pull/2815)

### Changed
* Add tag pipeline, custom allocation rule and get cloud account by id for AWS/Azure/GCP configs APIs [#2831](https://github.com/DataDog/datadog-api-client-python/pull/2831)

### Deprecated
* Promote unstable aws v2 APIs and deprecate v1 [#2822](https://github.com/DataDog/datadog-api-client-python/pull/2822)

## 2.43.0/2025-09-15

### Added
* Add Query Parameters to ListOrgConnections Endpoint [#2830](https://github.com/DataDog/datadog-api-client-python/pull/2830)
* Add Incident Notification Rules Public Spec [#2825](https://github.com/DataDog/datadog-api-client-python/pull/2825)
* Update v1 and v2 GCP API specs to support `monitored_resource_configs` [#2823](https://github.com/DataDog/datadog-api-client-python/pull/2823)
* Add Incident Notification Template Public Docs [#2819](https://github.com/DataDog/datadog-api-client-python/pull/2819)
* Add Cross Org API to Open API specs [#2818](https://github.com/DataDog/datadog-api-client-python/pull/2818)
* Add readonly ID of synthetics test steps [#2814](https://github.com/DataDog/datadog-api-client-python/pull/2814)
* Create Cloud SIEM histsignals endpoints [#2813](https://github.com/DataDog/datadog-api-client-python/pull/2813)
* Security Monitoring - Validation Endpoint for Suppressions [#2810](https://github.com/DataDog/datadog-api-client-python/pull/2810)
* Update Get All Notification Rules API docs to include pagination, sorting, and filtering params [#2808](https://github.com/DataDog/datadog-api-client-python/pull/2808)
* Security Monitoring - Related Suppressions for a Rule [#2805](https://github.com/DataDog/datadog-api-client-python/pull/2805)
* Add action datastore API [#2803](https://github.com/DataDog/datadog-api-client-python/pull/2803)
* Extend Widget time schema with support for hide_incomplete_cost_data [#2793](https://github.com/DataDog/datadog-api-client-python/pull/2793)
* Add SDS rule `should_save_match` field [#2791](https://github.com/DataDog/datadog-api-client-python/pull/2791)
* Add spec for Agentless GetAwsScanOptions [#2788](https://github.com/DataDog/datadog-api-client-python/pull/2788)
* Add Cross Org API to Open API specs [#2786](https://github.com/DataDog/datadog-api-client-python/pull/2786)
* Add DNAP Spark Pod Autosizing service to API client [#2782](https://github.com/DataDog/datadog-api-client-python/pull/2782)
* Add version parameter to synthetic test trigger ci endpoint [#2781](https://github.com/DataDog/datadog-api-client-python/pull/2781)
* Document Error Tracking public APIs [#2778](https://github.com/DataDog/datadog-api-client-python/pull/2778)

### Deprecated
* Promote unstable aws v2 APIs and deprecate v1 [#2822](https://github.com/DataDog/datadog-api-client-python/pull/2822)

### Fixed
* Security Monitoring - Fix payload of Validation Endpoint for Suppressions [#2815](https://github.com/DataDog/datadog-api-client-python/pull/2815)

### Changed
* Allow to send batches of events in pipelines API [#2807](https://github.com/DataDog/datadog-api-client-python/pull/2807)
* Update public cost permissions [#2790](https://github.com/DataDog/datadog-api-client-python/pull/2790)

## 2.42.0/2025-09-09

### Added
* Add Incident Notification Template Public Docs [#2819](https://github.com/DataDog/datadog-api-client-python/pull/2819)
* Add Cross Org API to Open API specs [#2818](https://github.com/DataDog/datadog-api-client-python/pull/2818)
* Add readonly ID of synthetics test steps [#2814](https://github.com/DataDog/datadog-api-client-python/pull/2814)
* Create Cloud SIEM histsignals endpoints [#2813](https://github.com/DataDog/datadog-api-client-python/pull/2813)
* Security Monitoring - Validation Endpoint for Suppressions [#2810](https://github.com/DataDog/datadog-api-client-python/pull/2810)
* Update Get All Notification Rules API docs to include pagination, sorting, and filtering params [#2808](https://github.com/DataDog/datadog-api-client-python/pull/2808)
* Security Monitoring - Related Suppressions for a Rule [#2805](https://github.com/DataDog/datadog-api-client-python/pull/2805)
* Extend Widget time schema with support for hide_incomplete_cost_data [#2793](https://github.com/DataDog/datadog-api-client-python/pull/2793)
* Add SDS rule `should_save_match` field [#2791](https://github.com/DataDog/datadog-api-client-python/pull/2791)
* Add spec for Agentless GetAwsScanOptions [#2788](https://github.com/DataDog/datadog-api-client-python/pull/2788)
* Add Cross Org API to Open API specs [#2786](https://github.com/DataDog/datadog-api-client-python/pull/2786)
* Add DNAP Spark Pod Autosizing service to API client [#2782](https://github.com/DataDog/datadog-api-client-python/pull/2782)
* Add version parameter to synthetic test trigger ci endpoint [#2781](https://github.com/DataDog/datadog-api-client-python/pull/2781)
* Document Error Tracking public APIs [#2778](https://github.com/DataDog/datadog-api-client-python/pull/2778)
* Add docs for 404 not found error in cost-onboarding-api [#2772](https://github.com/DataDog/datadog-api-client-python/pull/2772)
* Adds async Scorecard outcomes batch update endpoint [#2763](https://github.com/DataDog/datadog-api-client-python/pull/2763)

### Fixed
* Security Monitoring - Fix payload of Validation Endpoint for Suppressions [#2815](https://github.com/DataDog/datadog-api-client-python/pull/2815)
* [CCA-938][CCC-883] Audit existing CCM endpoints in OpenAPI spec [#2768](https://github.com/DataDog/datadog-api-client-python/pull/2768)
* Add enum Dataset type to Dataset API spec [#2766](https://github.com/DataDog/datadog-api-client-python/pull/2766)

### Changed
* Update public cost permissions [#2790](https://github.com/DataDog/datadog-api-client-python/pull/2790)
* Add Product Scales support to RUM v2 Applications API [#2770](https://github.com/DataDog/datadog-api-client-python/pull/2770)

## 2.41.0/2025-08-12

### Added
* Add Flex_Logs_Compute_XL to API Spec [#2750](https://github.com/DataDog/datadog-api-client-python/pull/2750)
* Support Host and IaC finding types in security notifications  [#2749](https://github.com/DataDog/datadog-api-client-python/pull/2749)
* New keys for summary public endpoint for Event Management Correlation product [#2745](https://github.com/DataDog/datadog-api-client-python/pull/2745)
* Add log autosubscription tag filters config to aws v2 API [#2741](https://github.com/DataDog/datadog-api-client-python/pull/2741)
* Extended List Findings API to expose resource related Private IP Addresses to details [#2733](https://github.com/DataDog/datadog-api-client-python/pull/2733)
* update metrics.yaml for ListMetricAssets and include Dashboard info [#2728](https://github.com/DataDog/datadog-api-client-python/pull/2728)
* Support Cloud SIEM scheduled rules in API client [#2725](https://github.com/DataDog/datadog-api-client-python/pull/2725)
* Uncomment edit dataset block, add dataset limitations into endpoint descriptions  [#2723](https://github.com/DataDog/datadog-api-client-python/pull/2723)
* Add `text` field in synthetics search endpoint [#2722](https://github.com/DataDog/datadog-api-client-python/pull/2722)
* Adding all action connection types to public API [#2721](https://github.com/DataDog/datadog-api-client-python/pull/2721)
* Document case management attributes endpoints [#2719](https://github.com/DataDog/datadog-api-client-python/pull/2719)
* add AP2 endpoint for On-Call Paging [#2716](https://github.com/DataDog/datadog-api-client-python/pull/2716)
* Flag IP case action [#2714](https://github.com/DataDog/datadog-api-client-python/pull/2714)
* Add DNS specs for Cloud Network Monitoring API [#2712](https://github.com/DataDog/datadog-api-client-python/pull/2712)
* Adding Datadog Connection to Connection API [#2706](https://github.com/DataDog/datadog-api-client-python/pull/2706)

### Fixed
* Split Dataset into separate request and response objects, mark unstable [#2732](https://github.com/DataDog/datadog-api-client-python/pull/2732)
* Disables some tests to avoid fails as the service is disabled [#2727](https://github.com/DataDog/datadog-api-client-python/pull/2727)
* OP make 'support_rules' field in parse_grok processor optional [#2717](https://github.com/DataDog/datadog-api-client-python/pull/2717)

### Deprecated
* Deprecate signals triage v1 endpoints [#2729](https://github.com/DataDog/datadog-api-client-python/pull/2729)

## 2.40.0/2025-07-14

### Added
* Add Datasets API to Open API Spec  [#2691](https://github.com/DataDog/datadog-api-client-python/pull/2691)
* Add support for vulnerability management - GetSBOMsList new endpoint and update existing ones [#2690](https://github.com/DataDog/datadog-api-client-python/pull/2690)
* Add spreadsheet to restriction_policy specs [#2684](https://github.com/DataDog/datadog-api-client-python/pull/2684)
* Adds missing /api/v1/synthetics/tests/search spec [#2673](https://github.com/DataDog/datadog-api-client-python/pull/2673)
* Add API spec for AWS Integrations IAM permissions [#2665](https://github.com/DataDog/datadog-api-client-python/pull/2665)
* New keys added for multiple products [#2663](https://github.com/DataDog/datadog-api-client-python/pull/2663)
* Add extractFromEmailBody step for synthetics browser test [#2660](https://github.com/DataDog/datadog-api-client-python/pull/2660)
* Add support for `Array Processor` in `Logs Pipelines` [#2658](https://github.com/DataDog/datadog-api-client-python/pull/2658)
* Update Incident API specs to include `is_test` in `POST /incidents` and incidents response [#2651](https://github.com/DataDog/datadog-api-client-python/pull/2651)

### Fixed
* update aiosonic from 0.15.1 to 0.24.0 [#2677](https://github.com/DataDog/datadog-api-client-python/pull/2677)
* Synthetics mobile test `message` field is now required [#2657](https://github.com/DataDog/datadog-api-client-python/pull/2657)

### Deprecated
* stop supporting python 3.7 for the client [#2676](https://github.com/DataDog/datadog-api-client-python/pull/2676)

### Changed
* Update template variable schemas with type field in dashboards and shared dashboards endpoints for group by template variables [#2659](https://github.com/DataDog/datadog-api-client-python/pull/2659)
* Update events intake specs for v2 Events post endpoint [#2652](https://github.com/DataDog/datadog-api-client-python/pull/2652)

### Removed
* Remove caseIndex from historical jobs api spec [#2656](https://github.com/DataDog/datadog-api-client-python/pull/2656)

## 2.39.0/2025-06-30

### Fixed
* Synthetics mobile test `message` field is now required [#2657](https://github.com/DataDog/datadog-api-client-python/pull/2657)
* Make dns port be string and number [#2641](https://github.com/DataDog/datadog-api-client-python/pull/2641)
* Fix basic auth requirements [#2638](https://github.com/DataDog/datadog-api-client-python/pull/2638)
* Add support for the api_security detection rule type [#2633](https://github.com/DataDog/datadog-api-client-python/pull/2633)

### Security
* Remove caseIndex from historical jobs api spec [#2656](https://github.com/DataDog/datadog-api-client-python/pull/2656)

### Changed
* Update events intake specs for v2 Events post endpoint [#2652](https://github.com/DataDog/datadog-api-client-python/pull/2652)
* Update events intake specs for v2 Events post endpoint [#2615](https://github.com/DataDog/datadog-api-client-python/pull/2615)
* Add billing read permission [#2611](https://github.com/DataDog/datadog-api-client-python/pull/2611)

### Added
* Update Incident API specs to include `is_test` in `POST /incidents` and incidents response [#2651](https://github.com/DataDog/datadog-api-client-python/pull/2651)
* Add App Key Registration API  [#2645](https://github.com/DataDog/datadog-api-client-python/pull/2645)
* Microsoft Sentinel Public API support [#2636](https://github.com/DataDog/datadog-api-client-python/pull/2636)
* Add the AP2 datacenter. [#2634](https://github.com/DataDog/datadog-api-client-python/pull/2634)
* Add custom fields to Rule update/validate API public documentation. [#2624](https://github.com/DataDog/datadog-api-client-python/pull/2624)
* Add hash field to actions in CWS agent rules [#2621](https://github.com/DataDog/datadog-api-client-python/pull/2621)
* Add `form` field for `multipart/form-data` HTTP API tests [#2606](https://github.com/DataDog/datadog-api-client-python/pull/2606)

### Deprecated
* Deprecate SLO metadata fields in api spec [#2608](https://github.com/DataDog/datadog-api-client-python/pull/2608)

## 2.38.0/2025-06-24

### Fixed
* Fix basic auth requirements [#2638](https://github.com/DataDog/datadog-api-client-python/pull/2638)
* Add support for the api_security detection rule type [#2633](https://github.com/DataDog/datadog-api-client-python/pull/2633)

### Added
* Microsoft Sentinel Public API support [#2636](https://github.com/DataDog/datadog-api-client-python/pull/2636)
* Add the AP2 datacenter. [#2634](https://github.com/DataDog/datadog-api-client-python/pull/2634)
* Add custom fields to Rule update/validate API public documentation. [#2624](https://github.com/DataDog/datadog-api-client-python/pull/2624)
* Add hash field to actions in CWS agent rules [#2621](https://github.com/DataDog/datadog-api-client-python/pull/2621)
* Add `form` field for `multipart/form-data` HTTP API tests [#2606](https://github.com/DataDog/datadog-api-client-python/pull/2606)
* SDCD-1142: adding `custom_tags` optional attribute to DORA API spec [#2605](https://github.com/DataDog/datadog-api-client-python/pull/2605)
* Add sampling fields to SDS spec [#2601](https://github.com/DataDog/datadog-api-client-python/pull/2601)
* Add new endpoint to upsert/list/delete custom kinds [#2600](https://github.com/DataDog/datadog-api-client-python/pull/2600)
* Add spec for team on-call endpoint [#2598](https://github.com/DataDog/datadog-api-client-python/pull/2598)

### Changed
* Update events intake specs for v2 Events post endpoint [#2615](https://github.com/DataDog/datadog-api-client-python/pull/2615)
* Add billing read permission [#2611](https://github.com/DataDog/datadog-api-client-python/pull/2611)

## 2.37.0/2025-06-23

### Fixed
* Fix basic auth requirements [#2638](https://github.com/DataDog/datadog-api-client-python/pull/2638)
* Add support for the api_security detection rule type [#2633](https://github.com/DataDog/datadog-api-client-python/pull/2633)

### Added
* Microsoft Sentinel Public API support [#2636](https://github.com/DataDog/datadog-api-client-python/pull/2636)
* Add custom fields to Rule update/validate API public documentation. [#2624](https://github.com/DataDog/datadog-api-client-python/pull/2624)
* Add hash field to actions in CWS agent rules [#2621](https://github.com/DataDog/datadog-api-client-python/pull/2621)
* Add `form` field for `multipart/form-data` HTTP API tests [#2606](https://github.com/DataDog/datadog-api-client-python/pull/2606)
* SDCD-1142: adding `custom_tags` optional attribute to DORA API spec [#2605](https://github.com/DataDog/datadog-api-client-python/pull/2605)
* Add sampling fields to SDS spec [#2601](https://github.com/DataDog/datadog-api-client-python/pull/2601)
* Add new endpoint to upsert/list/delete custom kinds [#2600](https://github.com/DataDog/datadog-api-client-python/pull/2600)
* Add spec for team on-call endpoint [#2598](https://github.com/DataDog/datadog-api-client-python/pull/2598)

### Changed
* Update events intake specs for v2 Events post endpoint [#2615](https://github.com/DataDog/datadog-api-client-python/pull/2615)
* Add billing read permission [#2611](https://github.com/DataDog/datadog-api-client-python/pull/2611)
* Update DORA endpoints [#2591](https://github.com/DataDog/datadog-api-client-python/pull/2591)

## 2.36.0/2025-06-16

### Changed
* Add billing read permission [#2611](https://github.com/DataDog/datadog-api-client-python/pull/2611)
* Update DORA endpoints [#2591](https://github.com/DataDog/datadog-api-client-python/pull/2591)

### Added
* Add `form` field for `multipart/form-data` HTTP API tests [#2606](https://github.com/DataDog/datadog-api-client-python/pull/2606)
* Add new endpoint to upsert/list/delete custom kinds [#2600](https://github.com/DataDog/datadog-api-client-python/pull/2600)
* Add spec for team on-call endpoint [#2598](https://github.com/DataDog/datadog-api-client-python/pull/2598)
* Add support for Datadog Events as a data source for rules [#2578](https://github.com/DataDog/datadog-api-client-python/pull/2578)
* Add public APIs to search DORA events [#2575](https://github.com/DataDog/datadog-api-client-python/pull/2575)
* Add support for all subtypes in multistep steps [#2573](https://github.com/DataDog/datadog-api-client-python/pull/2573)
* Added new optional field definition to include more detail in findings for '/api/v2/posture_management/findings'  [#2569](https://github.com/DataDog/datadog-api-client-python/pull/2569)
* Exposing set action on Terraform V2 [#2568](https://github.com/DataDog/datadog-api-client-python/pull/2568)
* Adding endpoints to manage Resource Evaluation Filters [#2567](https://github.com/DataDog/datadog-api-client-python/pull/2567)
* Add monitor draft status field [#2566](https://github.com/DataDog/datadog-api-client-python/pull/2566)

### Fixed
* add `include` parameter to On-Call team rules test [#2582](https://github.com/DataDog/datadog-api-client-python/pull/2582)
* fix On-Call spec [#2572](https://github.com/DataDog/datadog-api-client-python/pull/2572)

## 2.35.0/2025-05-28

### Fixed
* add `include` parameter to On-Call team rules test [#2582](https://github.com/DataDog/datadog-api-client-python/pull/2582)
* fix On-Call spec [#2572](https://github.com/DataDog/datadog-api-client-python/pull/2572)
* Fix incorrect pattern for url [#2558](https://github.com/DataDog/datadog-api-client-python/pull/2558)
* Make metadata optional for GCS destination [#2549](https://github.com/DataDog/datadog-api-client-python/pull/2549)
* Remove isReadOnly default when creating dashboards [#2548](https://github.com/DataDog/datadog-api-client-python/pull/2548)
* Make assertion target be int or string [#2545](https://github.com/DataDog/datadog-api-client-python/pull/2545)

### Added
* Add support for Datadog Events as a data source for rules [#2578](https://github.com/DataDog/datadog-api-client-python/pull/2578)
* Add public APIs to search DORA events [#2575](https://github.com/DataDog/datadog-api-client-python/pull/2575)
* Adding endpoints to manage Resource Evaluation Filters [#2567](https://github.com/DataDog/datadog-api-client-python/pull/2567)
* Add Sev0 as a supported incident severity [#2561](https://github.com/DataDog/datadog-api-client-python/pull/2561)
* Share timerestriction object [#2557](https://github.com/DataDog/datadog-api-client-python/pull/2557)
* add On-Call Paging spec [#2551](https://github.com/DataDog/datadog-api-client-python/pull/2551)
* Add pagination method for NDM ListDevices. [#2547](https://github.com/DataDog/datadog-api-client-python/pull/2547)

## 2.34.0 / 2025-04-14

### Fixed
* Change `type` to enum to discriminate included items in the response of `ListCatalogEntity` by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2465
* Deprecate options from logs aggregate API public spec by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2476
* change a category in enum for datadog_appsec_waf_custom_rule by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2470
### Added
* Add datasource to job definition for security monitoring  by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2460
* Include new rum types in Usage_metering Yaml by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2463
* Adding new UT apm_error_events keys in summary endpoint by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2457
* Add more triggers for workflow automation by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2471
* Add specs for Cloud Network Monitoring API by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2480
* Add more Security Monitoring Data Source enum values by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2475
* Add componentOf field to Service, Queue, and Datastore V3 Software Catalog definitions by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2478
* Add 'mute_buttons' argument to slack channel definition by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2482
* Add Observability Pipelines API  by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2481
* add rum slo bugfix by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2490
* Add trace_rate support to APM retention filter APIs by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2494
* Update NDM GetInterfaces documentation to add ip_addresses attribute by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2493
* Add assertRequests browser step type by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2498
* Add user behavior case actions in API spec by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2497
### Changed
* Remove OpenAPI enum enforcement of Service Definition v2dot2 type field from service definition endpoint by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2461
* Add on-call schedules endpoint by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2486

## New Contributors
* @ofek made their first contribution in https://github.com/DataDog/datadog-api-client-python/pull/2403

**Full Changelog**: https://github.com/DataDog/datadog-api-client-python/compare/2.33.1...2.34.0

## 2.33.1 / 2025-03-11

### Changed
* Remove meta from RUM retention filters APIs by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2454


**Full Changelog**: https://github.com/DataDog/datadog-api-client-python/compare/2.33.0...2.33.1

## 2.33.0 / 2025-03-11

### Fixed
* Remove `javascript` browser variable type by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2399
* Additional rules to inject openapi type by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2420
* Fix `ListCatalogEntity` pagination endpoint to use correct offset value by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2439
### Added
* add new related_assets filter query parameter to the get a list of metrics V2 API by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2366
* Add actions and groupSignalsBy field in detection rules API by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2401
* Add Workflows CRUD Public API Endpoints by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2391
* Add endpoint to retrieve Security Monitoring rule version history by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2372
* Adds override_existing_configurations and include_actively_queried_configurations to bulk tag config endpoint by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2410
* Add `number_format` to each formula in widget by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2413
* Add `trend` support for `cell_display_mode` by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2409
* Add support for span id remapper in logs pipelines processors by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2421
* Add evaluation_window and keep_alive for Security monitoring rule by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2422
* Add `extractedValuesFromScript` to multistep API tests by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2426
* Update timezone for cumulative window by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2425
* Document Agentless AWS scan options routes by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2435
* Create types for app builder queries explicitly, remove experimental flag by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2411
* Document Agentless AWS on demand routes by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2440
* Add quality_issues to monitor schema on monitor search API by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2442
* Introduce public v2 endpoints for Application Security by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2427
* Add delete log index to public API by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2441
* Add v2 endpoints for RUM retention filters. by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2436
* Added storage class information to the S3 archive destination by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2448
### Changed
* Revert GetSBOM to `x-unstable` by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2404
* Update documentation with account filtering info for aws_cur_config endpoints by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2416
* Update sharing APIs to match server by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2424
* Update Vulnerabilities endpoints documentation by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2428
### Deprecated
* Deprecate API management endpoints by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2415

## New Contributors
* @ava-silver made their first contribution in https://github.com/DataDog/datadog-api-client-python/pull/2433

**Full Changelog**: https://github.com/DataDog/datadog-api-client-python/compare/2.32.0...2.33.0

## 2.32.0 / 2025-02-05

### Fixed
* Modify owner properties to be a string by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2392
### Added
* Add UT breakdown for fargate_container_profiler billing dimension by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2323
* Add synthetics browser step public_id field by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2183
* Add support for vulnerability management  by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2324
* add start_date to suppression APIs by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2291
* Add CSM Coverage Analysis API specs by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2329
* Add allow_self_lockout to documentation by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2338
* Ephemeral Infra_host new keys in summary endpoint by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2340
* Update app builder API by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2333
* Add meta and source fields to JSONAPIErrorItem by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2332
* Add CSM Agentless Read Endpoint by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2330
* Update rum doc to include new usage types by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2343
* add cost monitor type to API Spec by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2354
* Add Action Connection API for Workflow Automation by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2341
* Add `type` in Data Deletion API by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2358
* Add a cost monitor example by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2363
* Add `provider_name` attribute to pipelines API by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2345
* Add support for vulnerability management - GetSBOM new endpoint by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2359
* Remove preview status for GetBillingDimensionMapping endpoint by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2371
* Add encryption field to logs archive destination by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2369
* Add tags and description to logs pipelines by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2374
* Publish security notification rules API endpoints by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2367
* Publish app builder API documentation by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2347
* update public document with configuration event type by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2382
* Add support for Entity kind API by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2387
* Rename `embeddedQueries` attribute to `queries` in app builder api by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2388
### Changed
* Fix specification for Azure metric filtering by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2327
* Change allow_self_lockout from string to bool by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2342
* remove flag Beta for cost-by-tag endpoint by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2379
* Added Support for Workflow Webhooks Public API by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2383
* Vulnerabilities endpoints GA - Remove `x-unstable` by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2389


**Full Changelog**: https://github.com/DataDog/datadog-api-client-python/compare/2.31.0...2.32.0

## 2.31.0 / 2024-12-17

### Fixed
* Stop strings in arbitrary type fields from automatically converting to UUID by @nkzou in https://github.com/DataDog/datadog-api-client-python/pull/2274
### Added
* Adds accepted reasons for archiving signal by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2162
* Add usage type breakdown for error tracking billing dimension by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2251
* Add Historical Job endpoints to Datadog API spec by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2250
* Add new keys for CWS Fargate Task in summary usage and usage attribution endpoints by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2254
* Add missing measures for SLOs data source by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2255
* Create AWS Integrations v2 API spec by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1990
* Add step_functions as valid enum for v1 AWS tag filter spec by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2263
* Fix authz scope descriptions by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2273
* Updated OpenAPI logs_pattern_query to support Patterns for any attribute by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2272
* Add API specification for events intake v2 by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2205
* Data Deletion Endpoints Documentation by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2258
* Add `exitIfSucceed` to multistep API tests by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2307
* Security Monitoring Rule - Add the updatedAt field in the SecurityMonitoringStandardRuleResponse by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2283
* add docs for pagination in /api/v2/metrics endpoint by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2174
* Add daily as a valid enum for SLOReportInterval by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2316
* Add new product Code Security host for summary endpoint and UA endpoints by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2285
* Add CSM Agents Read Endpoint by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2314
* Add app builder API spec by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2309
### Changed
* Fix spelling error for bindings by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2252
* Revert the earlier spelling change by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2257
* Remove mobile device ids and make all device ids simple string by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2269
* Remove support for `namespace_filters.include/exclude_all` in v2 AWS Integrations API by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2271
* Add running pipelines on custom pipelines API by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2266
### Removed
* Remove unnecessary field in list stream column config by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2317
### Deprecated
* Remove `/api/v2/cost/enabled` by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2304

## New Contributors
* @bthuilot made their first contribution in https://github.com/DataDog/datadog-api-client-python/pull/2312

**Full Changelog**: https://github.com/DataDog/datadog-api-client-python/compare/2.30.0...2.31.0

## 2.30.0 / 2024-11-07

### Fixed
* Fix Toplist widget's stacked display style - remove legend as required field by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2184
* Remove user fields that are unsupported by the Incidents API by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2195
* Refactor data serialization by @therve in https://github.com/DataDog/datadog-api-client-python/pull/2211
* Fix Synthetics batch status by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2245
### Added
* Add MSTeams integration metadata info by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2197
* Add `code_analysis_sa_committers_hwm` and `code_analysis_sca_committers_hwm` to UsageMetering by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2198
* Update GCP API Spec to support `is_resource_change_collection_enabled` by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2201
* Add vulnerability type to Findings API by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2200
* Update Documentation for Data Stream Monitoring by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2207
* Add LLM Observability to ListStreamSource by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2206
* Add synthetics stepDetail.allowFailure and stepDetail.failure by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2217
* Integrate incident types into Incidents API documentation by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2199
* Add `use_recommended_keywords` attribute to sensitive data scanner rule spec by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2228
* Add code 512 to retry status codes by @HantingZhang2 in https://github.com/DataDog/datadog-api-client-python/pull/2225
* Add domain allowlist endpoints by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2224
* Add v2 endpoints for RUM custom metrics. by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2223
* Documentation for beta /v2/usage/billing_dimension_mapping by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2152
* Add `alwaysExecute` and `exitIfSucceed` to Synthetics steps by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2246
* Add metric_namespace_configs to GCP v2 API by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2248
### Changed
* Edit Naming for v2 Microsoft Teams Integration Endpoints by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2196
* Change the mobile device ids from enum to string by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2194
* Mark Cost Attribution end_month parameter as not required by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2181
* Allow for any type for additionalProperties in HTTPLogItem by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2216
* Make some amendments to the new mobiles schema by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2215
* Make value be oneOf number or string by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2229
* Add examples for resources for Cloudflare by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2222
### Removed
* Remove deprecated estimated usage types for usage attribution by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2220
### Deprecated
* Deprecate two sds metadata fields by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2214
* Delete `api/v2/cost/aws_related_accounts` from spec by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2232
* Deprecate `api/v2/cost/enabled` by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2241


**Full Changelog**: https://github.com/DataDog/datadog-api-client-python/compare/2.29.0...2.30.0

## 2.29.0 / 2024-10-02

### Fixed
* change schema used in FastlyServicesResponse by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2173
* Fix crash when closing an async client. by @jack-edmonds-dd in https://github.com/DataDog/datadog-api-client-python/pull/2186
### Added
* Add new synthetics HTTP javascript assertion by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2091
* Dashboards - Toplist widget style - Add palette by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2146
* Allow Table Widget requests to specify text replace formatting in dashboards by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2147
* Add documentation for Data Jobs Monitoring summary keys by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2154
* Update estimate docs with realtime changes by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2177
* Ensure clients can handle empty oneOf objects by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2175
* Add referenceTables field to security monitoring endpoints by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2170
* Add UA documentation for new DJM usage_type by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2171
* Add v2 endpoints for MS Teams Integration by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2180
* Add documention for OCI Integration by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2188
* Add schema for mobile test by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2163
* Add Synthetics endpoint to fetch uptimes in API spec by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2140
### Changed
* Split the synthetics request port field into a oneOf by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2157
* Remove unused field `color` in `TeamUpdateAttributes` by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2155
* Powerpack add support for prefix and available values by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2164
* Update v2 metrics list endpoint filter by metric type to use metric type category by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2179


**Full Changelog**: https://github.com/DataDog/datadog-api-client-python/compare/2.28.0...2.29.0

## 2.28.0 / 2024-09-04

### Fixed
* Enable additionalProperties by default by @skarimo in https://github.com/DataDog/datadog-api-client-python/pull/2111
* Add `is_totp` and `is_fido` to Synthetic global variables by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2059
* Handle nested oneOfs during serialization by @skarimo in https://github.com/DataDog/datadog-api-client-python/pull/2136
### Added
* Add `api_key` and `name` to `CloudflareAccountResponseAttributes`. by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2105
* Add `api_key` and `name` to `FastlyAccountUpdateRequestAttributes`. by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2106
* Add `opsgenie_api_key` to `OpsgenieServiceResponseAttributes`. by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2107
* Add `category` and `remote_config_read_enabled` to `APIKeyCreateAttributes`, and add `LeakedKey`. by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2108
* Allow 4 group-bys for pattern viz by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2116
* add url attribute to metrics assets v2 api by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2118
* Add editable field to suppression rule by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2021
* Add `num_flex_logs_retention_days` field to logs_indexes api spec by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2119
* Software catalog openapi spec by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2137
### Changed
* allow variables in port by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2092
* Fix VFTs and extracted local variables enum types by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2078
* Changed Widget time schema to add support for new fixed_span and live_span object by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2097
### Deprecated
* mark groupby_simple_monitor as deprecated by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2134


**Full Changelog**: https://github.com/DataDog/datadog-api-client-python/compare/2.27.0...2.28.0

## 2.27.0 / 2024-08-12

### Fixed
* fix monitor enum by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2046
* dashboards add support for time-slice SLOs by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2047
* Make modified by field nullable for get all API keys by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2053
* Add `409 Conflict` to `CreateGlobalVariable` by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2063
* Dont inject content type on empty body by @skarimo in https://github.com/DataDog/datadog-api-client-python/pull/2079
### Added
* add cross org uuids to timeseries query by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2010
* Add network performance monitor type to API spec by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2022
* Document `force_delete_dependencies` for synthetics test deletion by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2016
* Support metric filtering in integration azure GET, PUT APIs by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2027
* add enableProfiling and enableSecurityTesting options by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2037
* Add convert rule JSON to terraform to Datadog API Spec. by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2014
* add changes for datadog partner program to estimated cost and billable usage APIs by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2018
* Add type as a required field for the different basic auth types by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2029
* Adding Network Device Monitoring API Documentation by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2024
* Security Monitoring - Support anomaly threshold detection method by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2044
* update hourly usage API docs for partner program by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2054
* Add resource_type query param to authn mapping spec by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1989
* Add rum stream to API definition by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2058
* Support `incident_analytics` enum in dashboard widget `FormulaAndFunctionEventsDataSource` data sources by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2068
* update usage summary API docs for partner program by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2065
* update historical_cost and projected_cost for partner program by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2056
* Add custom cost endpoints to public API documentation by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2076
* Update documentation for Cloud SIEM Analyzed Logs by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2070
* Update documentation for App Sec SCA by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2061
* Add trigger API documentation for workflow automation by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2034
* Add PUT endpoint to scorecards APIs by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2081
* Documentation for new device tags endpoints by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2072
* Update documentation for Flex Logs Starter by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2089
### Changed
* add mfa_enabled field and change created_at type to datetime by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2090
### Deprecated
* Deprecate `ListAWSRelatedAccounts` by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2062

## New Contributors
* @amaskara-dd made their first contribution in https://github.com/DataDog/datadog-api-client-python/pull/2051

**Full Changelog**: https://github.com/DataDog/datadog-api-client-python/compare/2.26.0...2.27.0

## 2.26.0 / 2024-07-01

### Fixed
* Security Monitoring - Define specific payload for rule validation/testing by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1987
* Remove the maximum limitation for the synthetics renotify_interval monitor option by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1991
* Add bodyHash as a synthetics assertion type. by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1992
* Handle unparseable objects in the Python client. by @jack-edmonds-dd in https://github.com/DataDog/datadog-api-client-python/pull/2009
* Add missing attributes envelope in ListAPIs response by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2000
### Added
* Allow the usage of the filters field when creating an agent rule by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1967
* Add tileDef sort attribute by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1969
* Add Security Monitoring rule test endpoint by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1983
* Add originalFileName field to the SyntheticsTestRequestBodyFile definition by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1988
* Add support for API management ListAPIs by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1995
* Add elementsOperator to json path assertion for synthetic HTTP tests by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2006
* Add /api/v2/org_configs specs by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2005
* Update docs for RU Rollout New and Deprecated Keys planned for Oct 1st by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2020
* Add option for wait step in multistep api tests by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2019
### Changed
* Monitor priority can have custom ranges and be null by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/2017

## New Contributors
* @tim-chaplin-dd made their first contribution in https://github.com/DataDog/datadog-api-client-python/pull/1927
* @jack-edmonds-dd made their first contribution in https://github.com/DataDog/datadog-api-client-python/pull/2009

**Full Changelog**: https://github.com/DataDog/datadog-api-client-python/compare/2.25.0...2.26.0

## 2.25.0 / 2024-05-21

### Fixed
* Fix param retrieval for async client paginated calls by @garretruh in https://github.com/DataDog/datadog-api-client-python/pull/1951
### Added
* Add JSONSchema assertion support to API and multistep tests by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1925
* add 1 day logs to usage api docs by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1952
* Update UserTeamIncluded to include teams by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1957
* Security Monitoring - Make Default Tags available in the response by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1966
* Add flex logs storage tier by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1968
### [**Breaking**] Changed
* Rename the Cloud Workload Security tag to CSM Threats by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1956

## New Contributors
* @garretruh made their first contribution in https://github.com/DataDog/datadog-api-client-python/pull/1951

**Full Changelog**: https://github.com/DataDog/datadog-api-client-python/compare/2.24.1...2.25.0

## 2.24.1 / 2024-04-18

### Fixed
* fix case search documentation by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1943
### Added
* Add support variablesFromScript in Synthetics API test by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1945


**Full Changelog**: https://github.com/DataDog/datadog-api-client-python/compare/2.24.0...2.24.1

## 2.24.0 / 2024-04-11

### Fixed
* Update Cleanup script to use GCP STS endpoint by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1903
* Add include data to get team memberships response by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1889
### Added
* Add `ci-pipeline-fingerprints` field in v2.2 by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1909
* Add validation endpoint for Security Monitoring Rules by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1930
* Add UA documentation for online_archive and incident_management by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1932
* Mark `unit` as nullable by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1934
* Add query_interval_seconds to time-slice SLO condition parameters by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1936
* Support providing files for the file upload feature when creating a Synthetic API test by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1935
* Adding SLO Reporting API Documentation by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1906
* Security Monitoring Suppression - Add data_exclusion_query field by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1940
* aws api adding extended and deprecating old resource collection field by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1938
### Changed
* Add Team relationship to AuthNMappings by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1864
### Deprecated
* Remove deprecated /api/v1/usage/attribution by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1920
* Deprecate legacy hourly usage metering endpoints by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1916


**Full Changelog**: https://github.com/DataDog/datadog-api-client-python/compare/2.23.0...2.24.0

## 2.23.0 / 2024-03-13

### Fixed
* Move under common tag Case Management by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1867
* Include user data with team membership resource by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1863
* Disable additionalProperties for Downtime Schedule UpdateRequest oneOfs by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1873
* Fix ListServiceDefinitions pagination information by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1897
### Added
* Case Management Public API documentation by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1848
* Make grpc steps available for synthetics api multisteps tests by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1866
* Add cloud run filter to GCP v1 and v2 spec by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1845
* add ASM serverless to usage metering API docs by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1876
* Add new products to usage API docs by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1880
* Adds support for `ListMetricAssets` endpoint by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1878
* Add support for new CRUD agent rules endpoints by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1892
* Add documentation for workflow usage attribution by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1898
* Add Custom Destinations Public API by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1902
### Changed
* Update spec for DORA Metrics Incident endpoint by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1865
### Deprecated
* Deprecate the pattern property for SDS Standard Pattern Attributes by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1893
* Deprecate Incident Services endpoints by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1904

## New Contributors
* @antonio-ramadas-dd made their first contribution in https://github.com/DataDog/datadog-api-client-python/pull/1901

**Full Changelog**: https://github.com/DataDog/datadog-api-client-python/compare/2.22.0...2.23.0

## 2.22.0 / 2024-02-06

### Fixed
* Add test support for file parameters by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1839
* Make validation target type a union of int and float by @nkzou in https://github.com/DataDog/datadog-api-client-python/pull/1843
* Security Monitoring Suppressions - Make expiration date nullable in update payload by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1849
### Added
* Security Monitoring - Add API support for suppression rules by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1834
* Document support for BYDAY in SLO corrections by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1840
* Add missing optional field env in DORA API endpoints by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1841
* Add compressedProtoFile field to SyntheticsTestRequest by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1838
* Add daily limit reset options to logs indexes api by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1842
* Add support for API management API by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1837
* Add pagination helper for team memberships by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1851
* Increase limit on allowed number of graphs in split graph widget by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1856
### Deprecated
* Mark dashboard 'is_read_only' and 'restricted_roles' properties as deprecated by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1827


**Full Changelog**: https://github.com/DataDog/datadog-api-client-python/compare/2.21.0...2.22.0

## 2.21.0 / 2024-01-10

### Fixed
* Prioritize auth configuration values over environment variables by @therve in https://github.com/DataDog/datadog-api-client-python/pull/1787
### Added
* Add priority field to SDS rule and standard-pattern by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1803
* Document new `resource_collection` and `is_security_command_center_enabled` fields in GCP APIs by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1804
* Add SAML attributes by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1797
* Security Monitoring - Support custom third party rules by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1821
* Add public API support for time-slice SLOs by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1813
* Add included_keyword_configuration field to SDS rule by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1824
* Update Documentation for APM DevSecOps by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1825
### Changed
* Mark v1 downtime endpoints as deprecated by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1818
* Adding Cloud Cost Management API Documentation by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1811
* Add support for Cloudflare API `zone` and `resource` fields by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1823


**Full Changelog**: https://github.com/DataDog/datadog-api-client-python/compare/2.20.0...2.21.0

## 2.20.0 / 2023-12-12

### Fixed
* Fix Powerpack schema by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1752
### Added
* Add support for projected-cost endpoint by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1735
* Document missing incident fields by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1756
* Add active billing dimensions to usage metering by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1773
* Add Cost Attribution To Usage Metering Public Beta Documentation by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1759
* Update spec to include new DORA API endpoints by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1772
* Add support to patch Synthetics test with partial data using JSON Patch by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1767
* Document new api/app key schemas by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1755
* Document new field `filters` for `CloudWorkloadSecurityAgentRule` by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1774
* Live and historical custom timeseries docs by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1765
* Add week_to_date and month_to_date to widget livespan by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1768
* Document `included_keywords` in `ListStandardPatterns` response by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1777
* Document fields `remote_config_read_enabled` and `category` by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1775
* Update Azure Spec to include Resource Collection by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1782
* Allow creation of Application Security detection rules from the v2 API by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1784
* Add Okta Integration APIs by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1766
* Remove unstable flag for Events v2 api by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1791


**Full Changelog**: https://github.com/DataDog/datadog-api-client-python/compare/2.19.0...2.20.0

## 2.19.0 / 2023-11-15

### Fixed
* Add minimal typing_extensions version by @therve in https://github.com/DataDog/datadog-api-client-python/pull/1728
* Remove notify_no_data default by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1732
* Fix SecurityMonitoringSignalAttribute field name by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1739
* Fix typo in service definition field by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1754
### Added
* Update documentation for Cloud SIEM by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1722
* Add containers API spec by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1723
* Add serverless apm to usage attribution api by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1729
* Document missing parameters by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1680
* Powerpack Live Span Support by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1738
* Add Amazon EventBridge endpoints to AWS Integration API by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1724
* Add Container App filters to Azure API by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1703
* Add UUID format support by @HantingZhang2 in https://github.com/DataDog/datadog-api-client-python/pull/1743
* Add new UA products to usage metering docs by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1741
* Add scorecards endpoints  by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1747
* Document top list widget style by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1733
* Add optional group-bys support to security signals by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1748
### Changed
* Add Beta Banner to Send Pipeline Events Endpoint by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1737
* Remove endpoint for mute or unmute a finding and add support for bulk mute findings endpoint by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1734


**Full Changelog**: https://github.com/DataDog/datadog-api-client-python/compare/2.18.0...2.19.0

## 2.18.0 / 2023-10-16

### Fixed
* Fix schema for query scalar API by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1668
* Remove the application key from CreateCIAppPipelineEvent endpoint by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1679
* Document 403 on team endpoints by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1687
* Pass all keyword/ arguments to avoid panics with `setuptools_scm` > 8 by @skarimo in https://github.com/DataDog/datadog-api-client-python/pull/1702
* Powerpack improve group_widget object by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1704
* Remove escalation message default by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1720
### Added
* Add split graph widget to dashboard schema  by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1644
* Update public docs for CSM Enterprise and CSPM by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1664
* Add serverless apps to usage and usage attribution by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1685
* Add Network Device Monitoring Netflow to usage by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1694
* Add Powerpacks endpoints to public api spec by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1665
* Add account-tags to GCP Service Account Attributes by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1678
* Add powerpack widget to dashboard schema by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1697
* Add custom schedule to monitor scheduling options by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1681
* Service Catalog support service definition schema v2.2 by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1709
* Powerpack pagination and test fixes by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1716
* Add support for container images endpoint by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1714
* Add global IP ranges to spec by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1349
### Changed
* Add APM retention filter api documentation by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1653
* Update request requirements of CI Visibility public pipelines write API by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1689
* Add get APM retention filter endpoint by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1692
* Remove beta label notice on create pipeline API endpoint by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1715

## New Contributors
* @romainkomorndatadog made their first contribution in https://github.com/DataDog/datadog-api-client-python/pull/1710

**Full Changelog**: https://github.com/DataDog/datadog-api-client-python/compare/2.17.0...2.18.0

## 2.17.0 / 2023-09-14

### Fixed
* Fix downtimes monitor relationship id schema type by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1649
* Pass SSL configuration arguments to Async Api Client by @vxuv in https://github.com/DataDog/datadog-api-client-python/pull/1655
### Added
* Add trace_stream to dashboard ListStreamSource by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1622
* Add pagination extension to SLO corrections by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1631
* Adding aas count to the documentation for summary and hourly usage endpoints by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1635
* Add pagination extension to SLOs by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1632
* Add pagination extension to monitors by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1633
* Add pagination extension to synthetics tests by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1640
* Add 'style' to sunburst requests by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1639
* Add pagination extension to notebook by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1642
* Add support for dashboard listing pagination parameters by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1646
* Add pagination parameters to downtimes listing by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1648
* Add pagination extension to user list by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1647
* Add pagination extension to team listing by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1650
* Remove private beta for Downtimes v2 by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1645
* Update v1 monitor api docs to exclude downtimes v2 by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1660
* Add timing scope for response time assertions by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1651
* Add Formula and Function query support to heatmap widgets by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1661
* Add synthetics mobile application testing to usage metering API by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1657
### Changed
* Add spectral rule for validating `no unnamed objects` in lists by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1656

## New Contributors
* @vxuv made their first contribution in https://github.com/DataDog/datadog-api-client-python/pull/1655

**Full Changelog**: https://github.com/DataDog/datadog-api-client-python/compare/2.16.0...2.17.0

## 2.16.0 / 2023-08-23

### Fixed
* Handle `{}` and `bool` for additionalProperties by @skarimo in https://github.com/DataDog/datadog-api-client-python/pull/1590
* Update team schemas by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1588
* Mark downtime v2 start response as required by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1601
* Document new properties and fix security monitoring schemas by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1587
* Add missing CI App fields `page` and `test_level` by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1565
### Added
* Update stated limit for api/v2/metrics from 14 days to 30 days by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1594
* Add missing sensitive data scanner fields by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1584
* Add support for retry of HTTP requests by @HantingZhang2 in https://github.com/DataDog/datadog-api-client-python/pull/1384
* Add Workflow Executions to usage metering API by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1597
* Add missing `type` field for OnDemandConcurrencyCap response by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1586
* Add CI Visibility Intelligent Test Runner to usage metering API by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1595
* Add custom_links to distribution widget schema by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1605
* Add usage field `region` by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1606
* Add `message` field to audit logs response by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1608
* Add `tags` field to dashboard list response by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1607
* Support retry in async client by @therve in https://github.com/DataDog/datadog-api-client-python/pull/1613
* API specs for user team memberships by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1618
* Document `EQUAL` comparator by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1621
* Add persistCookies option synthetics test request by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1620
* Expose sds_scanned_bytes_usage in usage attribution API by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1624
* Add support in azure integration endpoint for app service plan filters/cspm/custom metrics by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1619
* Support paginated methods in async client by @therve in https://github.com/DataDog/datadog-api-client-python/pull/1615
* Add APM and USM usage attribution type by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1617
* Document new attributes for team models by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1614

## New Contributors
* @HantingZhang2 made their first contribution in https://github.com/DataDog/datadog-api-client-python/pull/1384

**Full Changelog**: https://github.com/DataDog/datadog-api-client-python/compare/2.15.0...2.16.0

## 2.15.0 / 2023-07-20

### Fixed
* Spans API docs update by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1553
* Fix filter indexes parameter in logs search by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1559
* Fix Spans endpoint schemas by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1580
### Added
* Add support for geomap widget using response_type `event_list` by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1534
* Add support for the spans API endpoints by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1539
* Add a new field additional_query_filters to formula and function slo query by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1555
* Add support for `enable_custom_metrics` in Confluent Account by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1562
* Add missing `id` attribute for Confluent Account Response by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1560
* Fix downtimes v2 schema and add missing field `canceled` by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1568
* Add cloud_cost data source and query definition to dashboards by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1569
* Add missing cloud workload security fields by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1575
* Add `integration_id` field for dashboard list item by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1579
* Add events response fields `message` and `status` by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1576
* Add missing `GetRUMApplications` response field `id` by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1577
* Add missing service definition fields by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1578
* Add overlay type to Dashboards WidgetDisplayType by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1581
* Update IP ranges with remote configuration section by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1583
* Add missing `relationships` to UsersInvitations response by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1585
* Added optional field filters when creating a cloud configuration rule by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1589
### Changed
* Add downtime v2 API in private beta by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1482
* Allow use of latest urllib3 by @therve in https://github.com/DataDog/datadog-api-client-python/pull/1556
* Mark `access_role` as nullable by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1566


**Full Changelog**: https://github.com/DataDog/datadog-api-client-python/compare/2.14.0...2.15.0

## 2.14.0 / 2023-06-27

### Fixed
* Mark `restricted_roles` as nullable in monitor update request by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1508
* Mark additional usage fields as `nullable` by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1516
* Updated findings api error responses by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1486
* Mark usage metering field `lines_indexed` as `nullable` by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1521
* Update dashboard widget axis field descriptions by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1507
* Fix `CreateGCPSTSAccount` return code and update tests by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1528
* Fix `CreateGCPSTSAccount` response status code by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1531
* Add missing descriptions for authorization scopes in public docs  by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1529
* Update CI Visibility pipelines write API endpoint fields by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1535
### Added
* Add support for mute findings endpoint by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1469
* Expose `database-monitoring` monitor type by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1354
* Add endpoint to get Synthetics default locations by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1515
* Add usage metering RUM Roku fields by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1522
* Add usage metering fields for AWS and Azure cloud cost management by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1524
* Add support for CI Visibility create pipeline events endpoint by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1523
* Add isUndefined synthetics assertion operator by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1527
* Add missing Synthetics and Metrics Scope descriptions by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1530
### Deprecated
* mark v1 GCP APIs as deprecated by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1518


**Full Changelog**: https://github.com/DataDog/datadog-api-client-python/compare/2.13.2...2.14.0

## 2.13.2 / 2023-06-05

### Fixed
* Re-introduce array container models by @skarimo in https://github.com/DataDog/datadog-api-client-python/pull/1503


**Full Changelog**: https://github.com/DataDog/datadog-api-client-python/compare/2.13.1...2.13.2

## 2.13.1 / 2023-06-01

### Fixed
* Add back array models for compatibility by @therve in https://github.com/DataDog/datadog-api-client-python/pull/1499
### Changed
* Team name and handle length updates by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1495


**Full Changelog**: https://github.com/DataDog/datadog-api-client-python/compare/2.13.0...2.13.1

## 2.13.0 / 2023-05-31

### Fixed
* Mark usage fields as nullable by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1432
* Properly mark usage fields as nullable by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1451
* Remove read only attributes from team create and update by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1455
### Added
* Expose `include_breakdown` param for v2 hourly_usage by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1424
* Add support for deserializing `additionalProperties` in GO client by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1417
* Add new grpc assertions for Synthetics tests by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1429
* add additional_query_filters to slo widget  by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1443
* Add `customer_impact_scope` to fields by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1441
* Add notify_end_states and notify_end_types options to downtime by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1445
* Add snapshot timestamp to GetFinding by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1457
* Support schema version parameter in Get and List Service Definition endpoints by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1460
* Add Application Vulnerability Management to usage metering API by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1461
* Add formula and function slo query to dash widgets by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1466
* Add secure field to Synthetics Browser Test variables and update docs by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1465
* Add MatchingDowntime to monitor schema and with_downtimes parameter to GetMonitor by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1475
* Add auth scopes for the `service_definition` endpoints by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1479
* Update documentation for observability pipeline bytes usage attribution by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1472
* Add option to obfuscate extracted values from Synthetics multistep tests by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1473
* Add support for GCP STS endpoints by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1464
* Add `sort` field to List Stream Widget's request query by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1492
### Changed
* Update spec to change findings limit and security monitoring menu order by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1426
* Require teams_manage scope for creating and deleting teams by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1444
* Remove models for arrays by @therve in https://github.com/DataDog/datadog-api-client-python/pull/1431
* Update team name and handle length restrictions by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1493
### Deprecated
* Deprecate note for Incident Teams endpoints by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1450


**Full Changelog**: https://github.com/DataDog/datadog-api-client-python/compare/2.12.0...2.13.0

## 2.12.0 / 2023-04-18

### Fixed
* Fix application_security_host_top99p usage field by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1383
* Mark `resource_type` attribute as required for Confluent Account by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1400
* Fix spec errors caught with prism validation by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1413
* Fix spans/logs custom metrics delete operation responses by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1419
### Added
* Add support for Incident Todo APIs by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1368
* Add supported relations in restriction policy  by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1380
* Add parameter to downtime API for returning creator info by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1382
* Publish the new ingested timeseries metrics for usage attribution by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1365
* Add tags field to dashboard API spec by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1373
* Add pagination support to SearchIncidents by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1391
* Add service catalog v2.1 schema by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1387
* Add team API specs by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1385
* Add spans metrics API endpoints specification by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1392
* Add universal service monitoring to usage metering API by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1395
* Add a new contact type in service catalog api for schema v2 and v2.1 by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1398
* Add pagination support for the GET service_definitions endpoint by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1403
* Publish logs forwarding fields in summary usage API by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1402
* Add compressedJsonDescriptor to Synthetics gRPC tests by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1401
* Add region field and note about multiregion start by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1386
* Add AP1 support by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1409
* Add support for shared dashboards endpoints by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1396
### Deprecated
* Deprecate audit logs usage by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1411


**Full Changelog**: https://github.com/DataDog/datadog-api-client-python/compare/2.11.0...2.12.0

## 2.11.0 / 2023-03-14

### Fixed
* Fix oneOf generation with mixed types including primitives by @nkzou in https://github.com/DataDog/datadog-api-client-python/pull/1374
### Added
* Add restriction policy APIs by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1337
* Support RUM data source in Query API and fix aggregators by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1345
* Add endpoint to get and set on demand concurrency cap for Synthetics by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1341
* Publish IP allowlist APIs by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1330
* Expose Flutter fields to rum product in the meter usage API by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1350
* Improve typing coverage on the api_client module by @therve in https://github.com/DataDog/datadog-api-client-python/pull/1347
* Add profiled fargate tasks to usage attribution by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1355
* Add cipipeline stream to ListStreamSource by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1321
* Add application_security to security monitoring rule type enum by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1353
* Add `ci_pipelines` enum to `FormulaAndFunctionEventsDataSource` by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1363
* Add citest stream to ListStreamSource by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1358
* Add `logs_issue_stream` enum to `ListStreamSource` by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1364
* Add support for Incident Integration Metadata APIs by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1356
* Add SLO to GRACE API spec by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1371
* Add audit trail to usage metering API by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1370


**Full Changelog**: https://github.com/DataDog/datadog-api-client-python/compare/2.10.0...2.11.0

## 2.10.0 / 2023-02-15

### Fixed
* Set hosts versions as `type any` by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1339
### Added
* Add orchestrator section in IP ranges by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1331
* Add Cloud Cost Management fields to Usage Metering endpoints by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1335
* Add cloud-cost as a supported query data source by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1327
* Add Cloud Cost And Container Excl Agent Usage Fields by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1340
* Add SLO status and error budget remaining to search API by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1344
* Add `sort` field to SLOListWidgetQuery by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1342


**Full Changelog**: https://github.com/DataDog/datadog-api-client-python/compare/2.9.0...2.10.0

## 2.9.0 / 2023-02-08

### Fixed
* Mark timeseries values as nullable by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1296
* Fix APIs default init by @therve in https://github.com/DataDog/datadog-api-client-python/pull/1303
* Add namespaces attribute and rename excluded_attributes in SDS Public API by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1308
* Set macV as `type any` by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1323
### Added
* Add Support for Incident Management Search API by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1251
* Add TOTP parameters to Synthetics test options by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1291
* Add httpVersion option to Synthetics API tests by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1300
* Add deprecationDate to security monitoring rule response by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1301
* Add new group by configuration to list stream widget by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1298
* Add synthetics advanced scheduling by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1282
* Add notification preset enum field to monitor options by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1305
* Add support for Cloudflare integration API by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1304
* Add support for Fastly account API by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1233
* Add monitor configuration policies by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1307
* Support is_cspm_enabled field in GCP integrations by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1316
* Add run workflow widget to dashboard schema by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1309
* Add new missing enum values for `aggregation` and `detectionMethod` by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1325
* Add region to estimated cost and historical cost response by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1326
* Add Usage Metering container_excl_agent_usage fields by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1328
* Add event_stream fields to dashboard list stream widget by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1329
### Changed
* Remove indexed logs from Usage Attribution by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1290
* Remove pagination parameter from CI visibility aggregate endpoints by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1295
* Move Service account create from users to service accounts by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1313


**Full Changelog**: https://github.com/DataDog/datadog-api-client-python/compare/2.8.0...2.9.0

## 2.8.0 / 2023-01-05

### Fixed
* Remove incorrect required fields from CloudConfigurationComplianceRuleOptions by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1276
* Update CI Visibility types of BucketResponse schema by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1278
* Fix logs aggregate integer facets by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1285
### Added
* Add support for query scalar and timeseries endpoints by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1274
* Add estimated rum sessions usage types to UA enums by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1269
* Update API spec to allow primary timeframe, target, and warning by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1280
* Add Usage Metering Cont Usage fields by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1281
* Add secure field to synthetics config variables by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1283
* Expose helper method to retrieve oneOf instance by @skarimo in https://github.com/DataDog/datadog-api-client-python/pull/1284


**Full Changelog**: https://github.com/DataDog/datadog-api-client-python/compare/2.7.0...2.8.0

## 2.7.0 / 2022-12-20

### Fixed
* Add missing response fields to MTD usage attribution endpoint by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1259
* Fix missing field in Synthetics tests authentication configuration by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1263
* Mark `hosts` response version fields as nullable by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1261
### Added
* Add fields for CSPM GCP usage by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1237
* Add offset and limit parameter to SLO correction API by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1241
* Add documentation for Logs Pipelines ReferenceTableLogsLookupProcessor  by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1240
* Adding new field for the usage metering infra hosts by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1244
* Add `include_percentiles` field in Logs Custom Metrics by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1224
* Add OAuth support for Synthetics tests by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1247
* Add new billable summary fields by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1257
* RUM Applications Management API add client_token by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1243
* Support GRPC unary calls in Synthetics by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1253
* Add style object to dashboard widget formulas by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1266
* Add enable_samples monitor option by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1267
* Update security_monitoring endpoints for cloud_configuration rules by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1268
* Add support for sensitive data scanner APIs by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1265
* Add synthetics_parallel_testing to Usage Metering API by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1270
* Synthetics add pagination params to get all tests endpoint by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1271


**Full Changelog**: https://github.com/DataDog/datadog-api-client-python/compare/2.6.0...2.7.0

## 2.6.0 / 2022-11-16

### Fixed
* Fix service catalog schema change by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1232
### Added
* Add support for CI Visibility API by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1210
* Add support for querying logs in Online Archives by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1199
* Add new SDS fields to usage API by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1211
* Remove Beta status for SLO history endpoint by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1212
* Update formula and function monitor enum datasource by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1217
* Add scheduling_options to monitor definition by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1218
* Appsec Fargate Public Documentation by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1221
* Adds noScreenshot to SyntheticsStep by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1223
* Add support for xpath assertions in synthetics tests by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1204
* Add bodyType to Synthetics request by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1229


**Full Changelog**: https://github.com/DataDog/datadog-api-client-python/compare/2.5.0...2.6.0

## 2.5.0 / 2022-10-24

### Fixed
* Add Default Rule ID in SignalRuleResponseQuery by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1196
* Remove incident's resolved attribute from update requests by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1197
* Fix event monitor created_at by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1198
* Fix spectral rules by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1202
### Added
* Add notify_by monitor option by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1189
* Add support for service definitions APIs by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1203
* Add support for confluent cloud integration by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1143
* Add type annotations to models by @therve in https://github.com/DataDog/datadog-api-client-python/pull/1200
### Deprecated
* Deprecate metric field of Security Monitoring Rules by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1208


**Full Changelog**: https://github.com/DataDog/datadog-api-client-python/compare/2.4.0...2.5.0

## 2.4.0 / 2022-10-03

### Fixed
* Refactor RuleQuery models by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1183
* Fix SearchSLO response structure by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1184
* Handle deprecation of APIs and attributes by @therve in https://github.com/DataDog/datadog-api-client-python/pull/1170
### Added
* Add ListActiveConfigurations endpoint and add new filter[queried] param to list tag configurations endpoint by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1120
* Improve enum handling by @therve in https://github.com/DataDog/datadog-api-client-python/pull/1159
* Support proxy in async client by @therve in https://github.com/DataDog/datadog-api-client-python/pull/1162
* Add doesNotExist to synthetics operator enum by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1153
* Add TopologyMapWidget to dashboard schema by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1157
* Add Overall Status support to SLO Search API by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1158
* Add APM Fargate to Usage Metering API by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1152
* Add support for template variable multiselect in dashboards by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1163
* Add storage option to widget query definitions by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1167
* Add support for retrieving a security signal by ID by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1175
* Add support for signal correlation API by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1168
* Add support for SLO List widget by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1174
* Add new historical_cost endpoint, and update estimate_cost by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1166
* Add support for incident attachment APIs by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1181

## New Contributors
* @nkzou made their first contribution in https://github.com/DataDog/datadog-api-client-python/pull/1151
* @dependabot made their first contribution in https://github.com/DataDog/datadog-api-client-python/pull/1171

**Full Changelog**: https://github.com/DataDog/datadog-api-client-python/compare/2.3.0...2.4.0

## 2.3.0 / 2022-08-31

### Fixed
* Update Pagerduty operation `DeletePagerDutyIntegrationService` response status code by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1114
* Fix oneOf primitive objects creation by @therve in https://github.com/DataDog/datadog-api-client-python/pull/1125
### Added
* Add support for digest auth in synthetics tests by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1121
* Add support for RUM application endpoints by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1122
* add priority parameters for dashboard monitor summary widget by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1127
* Add `logs_pattern_stream` to `list_stream` widget source by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1129
* Add group_retention_duration and on_missing_data monitor options by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1124
* Expose CSPM aws host count in Usage Metering API by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1141
* Add estimated ingested logs attribution by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1115
* Add org region to usage summary and billable usage summary by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1136
* add compression methods to metric payloads by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1112
* Add role relationships to RoleUpdateData by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1138
* Add `ci_tests` enum to FormulaAndFunctionEventsDataSource by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1137
* Add missing options and request option to synthetics test by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1128
* Add support for global variable from multistep synthetics tests by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1100
### Changed
* update deprecated usage attribution API docs to direct users to migra… by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1130
* [Synthetics] remove started form eventType enum by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1132


**Full Changelog**: https://github.com/DataDog/datadog-api-client-python/compare/2.2.0...2.3.0

## 2.2.0 / 2022-08-01

### Added
* docs(dataviz): update Treemap widget definition with deprecated properties + updated description [VIZZ-2305] by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1099
* Add hourly usage v2 endpoint by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1084
* Add metrics field in the RuleQuery by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1085
* Add support for Events V2 endpoint by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1057
* [RQ-2492]: Add custom_events to list of product families in hourly-usage api. by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1108
* Re-introduce Estimated Cost API by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1116


**Full Changelog**: https://github.com/DataDog/datadog-api-client-python/compare/2.1.0...2.2.0

## 2.1.0 / 2022-07-19

### Fixed
* Remove include_percentiles default by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1065
* Mark message as required for Synthetics tests by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1059
* Add synthetics results api replay only tests by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1098
### Added
* New usage metering endpoint for estimated cost by org by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1069
* Add estimated indexed spans usage attribution by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1068
* Handle raw  json for additionalProperties in typescript  by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1040
* Add Application Security Monitoring Hosts Attribution by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1070
* Add support for security monitoring rule dynamic criticality by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1054
* Update IP ranges with synthetics private locations section by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1075
* Add typing information to pagination methods by @therve in https://github.com/DataDog/datadog-api-client-python/pull/1078
* Add new products to billable summary by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1080
* Update usage attribution enums by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1071
* Add estimated ingested spans to usage attribution by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1089
* Add v2 Security monitoring signals triage operations. by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1081
### Changed
* Add typing to API arguments by @therve in https://github.com/DataDog/datadog-api-client-python/pull/1076
* Update metric intake v2 accept response by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1077
* Add description of metric type enums by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1090
* remove x-unstable property for usage attribution endpoints by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1097

## New Contributors
* @ganeshkumarsv made their first contribution in https://github.com/DataDog/datadog-api-client-python/pull/1095

**Full Changelog**: https://github.com/DataDog/datadog-api-client-python/compare/2.0.0...2.1.0

## 2.0.0 / 2022-06-24

### Fixed
* AuthN Mapping spec cleanup to match implementation by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1006
* Fix compress call by @therve in https://github.com/DataDog/datadog-api-client-python/pull/1028
* Add cls to the list of keywords by @therve in https://github.com/DataDog/datadog-api-client-python/pull/1038
* Fix additionalProperties on SyntheticsAPITestResultData by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1036
* Fix synthetics vitals type by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1039
### Added
* Add connection to synthetics assertion type enum by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1010
* Add grpc subtype to synthetics tests by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/985
* Add support for `zstd1` Content-Encoding by @jirikuncar in https://github.com/DataDog/datadog-api-client-python/pull/946
* Add include descendants to monthly and hourly usage attribution APIs by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1032
* Add v2 endpoints for Opsgenie Integration by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1021
* Add distribution points intake endpoint by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1019
* Add height and width params to graph snapshot by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1048
* Add support for defining histogram requests in Distribution widgets by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1030
* Add DowngradeOrg endpoint by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1050
* Add new options for new value detection type on security monitoring rules by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1042
* Add ci execution rule in Synthetics options by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1043
* Add SLO Search API endpoint  by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/949
### Changed
* Remove unstable marker from SLO corrections API by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1020
* Remove unstable/beta note since Metrics Without Limits is GA by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1029
* Refactor API client by @therve in https://github.com/DataDog/datadog-api-client-python/pull/1018
* Remove unstable marker on security list signal endpoint by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1047

## New Contributors
* @jybp made their first contribution in https://github.com/DataDog/datadog-api-client-python/pull/1063

**Full Changelog**: https://github.com/DataDog/datadog-api-client-python/compare/1.12...2.0.0

## 1.12 / 2022-05-23

### Fixed
* Remove duplicated lazy imports by @therve in https://github.com/DataDog/datadog-api-client-python/pull/983
* Remove unused pararameter from authn mapping by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/986
### Added
* Expose v2 usage endpoint for application security monitoring by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/978
* Add `rehydration_max_scan_size_in_gb` field to Logs Archives by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/973
* Add `mute_first_recovery_notification` option to downtime by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/942
* Add lambda traced invocations usage endpoint by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/984
* Expose new usage field for react sessions by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/987
* Add missing option and enum value for SecurityMonitoringRule by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/993
* Adds docs for metric estimate endpoint by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/975
* Allow additional log attributes by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/966
* Add v2 endpoint for submitting series by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/911
* Add `ci-tests` monitor type by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/992
* Add RUM settings schema to synthetics tests by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/1001
* Add v1 signal triage endpoints by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/997
### Deprecated
* Deprecate old usage apis by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/989


**Full Changelog**: https://github.com/DataDog/datadog-api-client-python/compare/1.11.0...1.12

## 1.11.0 / 2022-04-27

### Fixed
* Fix type for `date` field in `LogsByRetentionMonthlyUsage` by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/864
* Fix org name maximum by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/894
* Fix pagination for top avg metrics endpoint by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/899
* Rename models and operations with mixed cases by @therve in https://github.com/DataDog/datadog-api-client-python/pull/904
* Fix generation of oneOf types by @jirikuncar in https://github.com/DataDog/datadog-api-client-python/pull/921
* Allow bool coercion/conversion by @therve in https://github.com/DataDog/datadog-api-client-python/pull/922
* Fix type of nullable additionalProperties by @jirikuncar in https://github.com/DataDog/datadog-api-client-python/pull/926
* Make type optional for synthetics basic auth model by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/933
* Fix camel case version of `ListSLOs` by @jirikuncar in https://github.com/DataDog/datadog-api-client-python/pull/955
* Serialize body in async client by @therve in https://github.com/DataDog/datadog-api-client-python/pull/952
* Set correct type for `tags` property by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/950
### Added
* Add impossible travel detection method by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/855
* Add CI App usage endpoint and usage summary columns by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/860
* [RUM] Add search endpoints by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/859
* Add support for getting online archive usage by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/868
* Add endpoint for retrieving audit logs by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/866
* Add support for Error Tracking monitors by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/896
* Add support for `ci-pipelines` monitor using Formulas and Functions by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/906
* Add aggregate endpoint for RUM by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/919
* Add  `median` aggregation functions to RUM and logs by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/931
* Add endpoint for validation of existing monitors by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/932
* Create new ListStreamSource types in order to deprecate ISSUE_STREAM by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/939
* [Query Value Widget] Add the timeseries background by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/930
* Add `restricted_roles` to Synthetics tests and private locations by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/941
* Add v2 SAML config IdP Metadata upload endpoint by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/948
* Support pagination in Python by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/957
* Add Usage API endpoint for observability-pipelines and add properties to v1 GetUsageSummary by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/928
* Add Historical Chargeback Summary endpoint by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/967
### Changed
* Move shared modules outside of versions by @therve in https://github.com/DataDog/datadog-api-client-python/pull/870
* Bump minimum python by @therve in https://github.com/DataDog/datadog-api-client-python/pull/883
* Migrate to a global configuration by @therve in https://github.com/DataDog/datadog-api-client-python/pull/900
### Removed
* Remove `lambda_usage` and `lambda_percentage` from usage API by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/914
* [dashboards] Removed `issue_stream` type from `ListStreamSource` by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/944
### Deprecated
* [monitors] Deprecate `locked` property and clarify documentation for `restricted_roles` by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/888

## New Contributors
* @juan-fernandez made their first contribution in https://github.com/DataDog/datadog-api-client-python/pull/869

**Full Changelog**: https://github.com/DataDog/datadog-api-client-python/compare/1.10.0...1.11.0

## 1.10.0 / 2022-03-02

### Fixed
* Add missing type to enum by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/844
* Add nullable user relationships to incidents and use this relationship schema for `commander_user` by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/799
* Fix event intake response by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/849
* Use custom generator by @therve in https://github.com/DataDog/datadog-api-client-python/pull/853
### Added
* [Synthetics] Add missing option for SSL tests by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/851


**Full Changelog**: https://github.com/DataDog/datadog-api-client-python/compare/1.9.0...1.10.0

## 1.9.0 / 2022-02-17

### Fixed
* Add missing type to `CloudWorkloadSecurityAgentRuleAttributes` by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/841
### Added
* Add organization metadata to additional Usage API responses by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/809
* Add support for formula and function in monitors by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/815
* Add endpoint for managing SAML AuthN mappings by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/813
* [Synthetics] Add `isCritical` to browser test steps by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/826
* Add metrics bulk-config endpoint by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/818
* Add support for "estimated usage attribution" by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/839
* Add org metadata for all hourly usage endpoints by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/843
### Changed
* Add CSPM usage fields and change properties to nullable doubles by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/795
* Add synthetics test result failure field by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/811
* Fix funnel steps definition by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/832
* Store unknown model properties in `_data_store` map by @therve in https://github.com/DataDog/datadog-api-client-python/pull/837
* Extract incident meta object by @api-clients-generation-pipeline in https://github.com/DataDog/datadog-api-client-python/pull/838


**Full Changelog**: https://github.com/DataDog/datadog-api-client-python/compare/1.8.0...1.9.0

## 1.8.0 / 2022-01-20

* [Added] Add `filter[deleted]` parameter for searching recently deleted dashboards. See [#787](https://github.com/DataDog/datadog-api-client-python/pull/787).
* [Added] Add support for authentication and proxy options in Synthetics. See [#742](https://github.com/DataDog/datadog-api-client-python/pull/742).
* [Added] Support formulas and functions in Treemap Widget. See [#782](https://github.com/DataDog/datadog-api-client-python/pull/782).
* [Added] Add Cloud Workload Security Agent Rules API. See [#769](https://github.com/DataDog/datadog-api-client-python/pull/769).
* [Added] Add `offset` and `limit` parameters to usage listing endpoint. See [#774](https://github.com/DataDog/datadog-api-client-python/pull/774).
* [Added] Add monthly usage attribution API spec. See [#754](https://github.com/DataDog/datadog-api-client-python/pull/754).
* [Added] Add missing hosts metadata fields. See [#747](https://github.com/DataDog/datadog-api-client-python/pull/747).
* [Added] Add `replay_session_count ` and update documentation for `rum_session_count`. See [#773](https://github.com/DataDog/datadog-api-client-python/pull/773).
* [Added] Add retry options for a step in Synthetics multistep test. See [#758](https://github.com/DataDog/datadog-api-client-python/pull/758).
* [Added] Document `author_name` in dashboard response. See [#755](https://github.com/DataDog/datadog-api-client-python/pull/755).
* [Added] Add organization metadata for RUM sessions usage and expose `rum_browser_and_mobile_session_count`. See [#748](https://github.com/DataDog/datadog-api-client-python/pull/748).
* [Added] Add endpoint to retrieve hourly usage attribution. See [#724](https://github.com/DataDog/datadog-api-client-python/pull/724).
* [Added] Add support for scoped application keys. See [#705](https://github.com/DataDog/datadog-api-client-python/pull/705).
* [Added] Add endpoint for cloning roles. See [#732](https://github.com/DataDog/datadog-api-client-python/pull/732).
* [Added] Add organization metadata for audit logs, CWS, CSPM, DBM. See [#740](https://github.com/DataDog/datadog-api-client-python/pull/740).
* [Added] Add `ci-pipelines alert` to monitors enum. See [#731](https://github.com/DataDog/datadog-api-client-python/pull/731).
* [Added] Add support for sunburst widget in dashboard. See [#736](https://github.com/DataDog/datadog-api-client-python/pull/736).
* [Added] Add async client to Python. See [#737](https://github.com/DataDog/datadog-api-client-python/pull/737).
* [Fixed] Clarify required fields for `SyntheticsAPIStep`, `SyntheticsAPITest`, and `SyntheticsBrowserTest`. See [#667](https://github.com/DataDog/datadog-api-client-python/pull/667).
* [Fixed] Fixes to Cloud Workload Security API. See [#785](https://github.com/DataDog/datadog-api-client-python/pull/785).
* [Fixed] Make downtime weekdays nullable. See [#761](https://github.com/DataDog/datadog-api-client-python/pull/761).
* [Fixed] Do type conversion all the time in Python. See [#757](https://github.com/DataDog/datadog-api-client-python/pull/757).
* [Fixed] Fix a typo in an incident field attribute description. See [#713](https://github.com/DataDog/datadog-api-client-python/pull/713).
* [Fixed] Fix `SecurityMonitoringSignal.attributes.tags` type. See [#716](https://github.com/DataDog/datadog-api-client-python/pull/716).
* [Changed] Remove read only fields in `EventCreateRequest`. See [#783](https://github.com/DataDog/datadog-api-client-python/pull/783).
* [Changed] Change pagination arguments for querying usage attribution. See [#753](https://github.com/DataDog/datadog-api-client-python/pull/753).
* [Deprecated] Remove session counts from RUM units response. See [#728](https://github.com/DataDog/datadog-api-client-python/pull/728).
* [Removed] Remove deprecated AgentRule field in Security Rules API for CWS. See [#746](https://github.com/DataDog/datadog-api-client-python/pull/746).

## 1.7.0 / 2021-12-10

* [Added] [dashboards formulas and functions] Add formulas and functions support to change widget. See [#567](https://github.com/DataDog/datadog-api-client-python/pull/567).
* [Added] Add RUM Units to usage metering API. See [#657](https://github.com/DataDog/datadog-api-client-python/pull/657).
* [Added] Add trigger synthetics tests endpoint. See [#642](https://github.com/DataDog/datadog-api-client-python/pull/642).
* [Added] [Synthetics] Add support for UDP API tests. See [#662](https://github.com/DataDog/datadog-api-client-python/pull/662).
* [Added] Add support for `websocket` synthetics tests. See [#674](https://github.com/DataDog/datadog-api-client-python/pull/674).
* [Added] Add support for profiled Fargate tasks in Usage API. See [#670](https://github.com/DataDog/datadog-api-client-python/pull/670).
* [Added] Add 429 error responses. See [#675](https://github.com/DataDog/datadog-api-client-python/pull/675).
* [Added] Document query in `MonitorSearchResult`. See [#690](https://github.com/DataDog/datadog-api-client-python/pull/690).
* [Added] Expose `public_id` and `org_name` in Usage API response. See [#692](https://github.com/DataDog/datadog-api-client-python/pull/692).
* [Added] Add endpoint to get corrections applied to an SLO. See [#689](https://github.com/DataDog/datadog-api-client-python/pull/689).
* [Added] Expose estimated logs usage in Usage Attribution API. See [#700](https://github.com/DataDog/datadog-api-client-python/pull/700).
* [Added] Add Limit Note for Hourly Requests. See [#699](https://github.com/DataDog/datadog-api-client-python/pull/699).
* [Fixed] Fix type for `ratio_in_month` in usage metering. See [#652](https://github.com/DataDog/datadog-api-client-python/pull/652).
* [Fixed] Change `UsageNetworkFlowsHour.indexed_event_count` to match actual API. See [#661](https://github.com/DataDog/datadog-api-client-python/pull/661).
* [Fixed] SLO Correction attributes `rrule` and `duration` can be nullable. See [#665](https://github.com/DataDog/datadog-api-client-python/pull/665).
* [Fixed] Mark `batch_id` in Synthetics Trigger CI response as nullable. See [#677](https://github.com/DataDog/datadog-api-client-python/pull/677).
* [Fixed] Remove event title length constraint. See [#682](https://github.com/DataDog/datadog-api-client-python/pull/682).
* [Fixed] Fix monitor `timeout_h` example and limits. See [#687](https://github.com/DataDog/datadog-api-client-python/pull/687).
* [Fixed] Be more resilient to plain text errors. See [#696](https://github.com/DataDog/datadog-api-client-python/pull/696).
* [Fixed] Make python fail properly on invalid header. See [#711](https://github.com/DataDog/datadog-api-client-python/pull/711).
* [Fixed] Remove python unused conversion arguments calls. See [#714](https://github.com/DataDog/datadog-api-client-python/pull/714).
* [Changed] [Synthetics] Fix required target in assertions and type in step results. See [#666](https://github.com/DataDog/datadog-api-client-python/pull/666).
* [Changed] Reorganize python params_map. See [#710](https://github.com/DataDog/datadog-api-client-python/pull/710).

## 1.6.0 / 2021-11-09

* [Added] Add support for Azure `automute` option. See [#647](https://github.com/DataDog/datadog-api-client-python/pull/647).
* [Added] Add v2 intake endpoint. See [#640](https://github.com/DataDog/datadog-api-client-python/pull/640).
* [Added] Add support for RRULE fields in SLO corrections. See [#600](https://github.com/DataDog/datadog-api-client-python/pull/600).
* [Added] Add aggregations attribute to v2 metric tag configuration. See [#577](https://github.com/DataDog/datadog-api-client-python/pull/577).
* [Added] Add `apm_stats_query` property to `DistributionWidgetRequest`. See [#628](https://github.com/DataDog/datadog-api-client-python/pull/628).
* [Fixed] Use plural form for dbm hosts usage properties. See [#611](https://github.com/DataDog/datadog-api-client-python/pull/611).
* [Fixed] Make monitor properties `priority` and `restricted_roles` nullable. See [#627](https://github.com/DataDog/datadog-api-client-python/pull/627).
* [Changed] Update Synthetics CI test metadata. See [#610](https://github.com/DataDog/datadog-api-client-python/pull/610).
* [Deprecated] Update property descriptions for Dashboard RBAC release. See [#639](https://github.com/DataDog/datadog-api-client-python/pull/639).

## 1.5.0 / 2021-10-15

* [Added] Add `type` and `is_template` properties to notebooks. See [#615](https://github.com/DataDog/datadog-api-client-python/pull/615).
* [Added] Add `renotify_occurrences` and `renotify_statuses` monitor options. See [#613](https://github.com/DataDog/datadog-api-client-python/pull/613).
* [Added] Add `servername` property to SSL Synthetics tests request. See [#603](https://github.com/DataDog/datadog-api-client-python/pull/603).
* [Added] Document encoding in metrics intake. See [#604](https://github.com/DataDog/datadog-api-client-python/pull/604).
* [Added] Add support for formulas and functions in the Scatterplot Widget for dashboards. See [#587](https://github.com/DataDog/datadog-api-client-python/pull/587).
* [Added] Add support for gzip and deflate encoding. See [#593](https://github.com/DataDog/datadog-api-client-python/pull/593).
* [Added] Add information about creator to Synthetics tests details. See [#596](https://github.com/DataDog/datadog-api-client-python/pull/596).
* [Added] Add support for funnel widget in dashboards. See [#590](https://github.com/DataDog/datadog-api-client-python/pull/590).
* [Added] Add formula and function APM resource stats query definition for dashboards. See [#582](https://github.com/DataDog/datadog-api-client-python/pull/582).
* [Added] ApmDependencyStatsQuery for formulas and functions dashboard widgets. See [#581](https://github.com/DataDog/datadog-api-client-python/pull/581).
* [Fixed] Fix handling of primitive types in oneOfs. See [#621](https://github.com/DataDog/datadog-api-client-python/pull/621).
* [Fixed] Remove event title length constraint. See [#598](https://github.com/DataDog/datadog-api-client-python/pull/598).
* [Fixed] Allow nullable date in notebook cells. See [#607](https://github.com/DataDog/datadog-api-client-python/pull/607).
* [Fixed] `IncidentFieldAttributesMultipleValue` can be nullable. See [#602](https://github.com/DataDog/datadog-api-client-python/pull/602).
* [Fixed] Fix incidents schemas. See [#601](https://github.com/DataDog/datadog-api-client-python/pull/601).
* [Fixed] Make sure that OpenAPI definition are valid with real server responses. See [#595](https://github.com/DataDog/datadog-api-client-python/pull/595).
* [Fixed] Fix typo in usage attribution field names for profiled containers. See [#597](https://github.com/DataDog/datadog-api-client-python/pull/597).
* [Fixed] Make the name property required for APM Dependency Stat Query widget. See [#586](https://github.com/DataDog/datadog-api-client-python/pull/586).
* [Fixed] Mark SLO Correction Type as required. See [#568](https://github.com/DataDog/datadog-api-client-python/pull/568).
* [Changed] Enable compression in responses. See [#612](https://github.com/DataDog/datadog-api-client-python/pull/612).
* [Changed] Use AVG aggregation function for DBM queries. See [#592](https://github.com/DataDog/datadog-api-client-python/pull/592).

## 1.4.O / 2021-09-14

* [Added] Add restricted roles for Synthetics global variables. See [#550](https://github.com/DataDog/datadog-api-client-python/pull/550).
* [Added] Add events data source to Dashboard widgets. See [#545](https://github.com/DataDog/datadog-api-client-python/pull/545).
* [Added] Add support for security monitoring rule `type` property. See [#544](https://github.com/DataDog/datadog-api-client-python/pull/544).
* [Added] Add `batch_id` to the synthetics trigger endpoint response. See [#556](https://github.com/DataDog/datadog-api-client-python/pull/556).
* [Added] Add `audit alert` monitor type. See [#559](https://github.com/DataDog/datadog-api-client-python/pull/559).
* [Added] Add DBM usage endpoint. See [#546](https://github.com/DataDog/datadog-api-client-python/pull/546).
* [Added] Add config variables to Synthetics browser test config. See [#563](https://github.com/DataDog/datadog-api-client-python/pull/563).
* [Added] Add `available_values` property to template variables schema. See [#564](https://github.com/DataDog/datadog-api-client-python/pull/564).
* [Added] Add `follow_redirects` options to test request in Synthetics. See [#571](https://github.com/DataDog/datadog-api-client-python/pull/571).
* [Fixed] Minor fixes of the incident schema. See [#552](https://github.com/DataDog/datadog-api-client-python/pull/552).
* [Fixed] Make SLO history metadata unit nullable. See [#555](https://github.com/DataDog/datadog-api-client-python/pull/555).
* [Fixed] Fix python unparsed serialization. See [#569](https://github.com/DataDog/datadog-api-client-python/pull/569).
* [Fixed] Fix SLO history error response type for overall errors. See [#570](https://github.com/DataDog/datadog-api-client-python/pull/570).
* [Changed] Fix SLO history schema for groups and monitors fields. See [#575](https://github.com/DataDog/datadog-api-client-python/pull/575).
* [Changed] Remove metadata from required list for metric SLO history endpoint. See [#579](https://github.com/DataDog/datadog-api-client-python/pull/579).

## 1.3.0 / 2021-08-16

* [Added] Add Webhooks integration support. See [#549](https://github.com/DataDog/datadog-api-client-python/pull/549).
* [Added] Add missing synthetics variable parser type `x_path`. See [#548](https://github.com/DataDog/datadog-api-client-python/pull/548).
* [Added] Add `audit_stream` to `ListStreamSource`. See [#536](https://github.com/DataDog/datadog-api-client-python/pull/536).
* [Added] Add percentile to dashboard `WidgetAggregator` schema. See [#532](https://github.com/DataDog/datadog-api-client-python/pull/532).
* [Added] Add `id_str` property to Event response. See [#538](https://github.com/DataDog/datadog-api-client-python/pull/538).
* [Added] Add edge to Synthetics devices. See [#542](https://github.com/DataDog/datadog-api-client-python/pull/542).
* [Added] Add endpoints to manage Service Accounts v2. See [#523](https://github.com/DataDog/datadog-api-client-python/pull/523).
* [Added] Add `new_group_delay` and deprecate `new_host_delay` monitor properties. See [#535](https://github.com/DataDog/datadog-api-client-python/pull/535).
* [Added] Add `include_descendants` param to usage attribution API. See [#540](https://github.com/DataDog/datadog-api-client-python/pull/540).
* [Added] Update to latest openapi generator image. See [#528](https://github.com/DataDog/datadog-api-client-python/pull/528).
* [Added] Add support for list widget in dashboards. See [#504](https://github.com/DataDog/datadog-api-client-python/pull/504).
* [Added] Extend table widget requests to support formulas and functions. See [#526](https://github.com/DataDog/datadog-api-client-python/pull/526).
* [Added] Add CSPM to usage attribution. See [#518](https://github.com/DataDog/datadog-api-client-python/pull/518).
* [Added] Add support for dashboard bulk delete, restore endpoints. See [#501](https://github.com/DataDog/datadog-api-client-python/pull/501).
* [Added] Add support for audit logs data source in dashboards. See [#521](https://github.com/DataDog/datadog-api-client-python/pull/521).
* [Added] Add `allow_insecure` option for multistep steps in Synthetics. See [#515](https://github.com/DataDog/datadog-api-client-python/pull/515).
* [Fixed] Improve resiliency of the Python SDK. See [#531](https://github.com/DataDog/datadog-api-client-python/pull/531).
* [Fixed] Fix serialization of query metrics response containing nullable points. See [#516](https://github.com/DataDog/datadog-api-client-python/pull/516).
* [Fixed] Fix `status` property name for browser error status in Synthetics. See [#517](https://github.com/DataDog/datadog-api-client-python/pull/517).
* [Changed] Add separate schema for deleting AWS account. See [#513](https://github.com/DataDog/datadog-api-client-python/pull/513).
* [Removed] Remove deprecated endpoints `/api/v1/usage/traces` and `/api/v1/usage/tracing-without-limits`. See [#519](https://github.com/DataDog/datadog-api-client-python/pull/519).

## 1.2.0 / 2021-07-08

* [Added] Add support for `GET /api/v2/application_keys/{app_key_id}`. See [#502](https://github.com/DataDog/datadog-api-client-python/pull/502).
* [Added] Add `meta` property with pagination info to SLOCorrectionList endpoint response. See [#499](https://github.com/DataDog/datadog-api-client-python/pull/499).
* [Added] Add support for treemap widget. See [#494](https://github.com/DataDog/datadog-api-client-python/pull/494).
* [Added] Add missing properties `query_index` and `tag_set` to `MetricsQueryMetadata`. See [#468](https://github.com/DataDog/datadog-api-client-python/pull/468).
* [Added] Add missing fields `hasExtendedTitle`, `type`, `version` and `updateAuthorId` for Security Monitoring Rule endpoints. See [#483](https://github.com/DataDog/datadog-api-client-python/pull/483).
* [Added] Dashboard RBAC role support. See [#478](https://github.com/DataDog/datadog-api-client-python/pull/478).
* [Added] Add missing fields in usage billable summary keys. See [#477](https://github.com/DataDog/datadog-api-client-python/pull/477).
* [Fixed] Remove US only constraint for AWS tag filtering. See [#490](https://github.com/DataDog/datadog-api-client-python/pull/490).
* [Fixed] Add BDD tests to synthetics. See [#489](https://github.com/DataDog/datadog-api-client-python/pull/489).
* [Fixed] Fix Python type checking. See [#487](https://github.com/DataDog/datadog-api-client-python/pull/487).
* [Fixed] Handle null in query metrics unit. See [#486](https://github.com/DataDog/datadog-api-client-python/pull/486).
* [Changed] Specify format of `report_id` parameter. See [#510](https://github.com/DataDog/datadog-api-client-python/pull/510).
* [Changed] Remove Synthetics tick interval enum. See [#488](https://github.com/DataDog/datadog-api-client-python/pull/488).

## 1.1.0 / 2021-06-08

* [Added] Add CWS to usage metering endpoint. See [#458](https://github.com/DataDog/datadog-api-client-python/pull/458).
* [Added] Add endpoint to list Synthetics global variables. See [#459](https://github.com/DataDog/datadog-api-client-python/pull/459).
* [Added] Add monitors search endpoint. See [#455](https://github.com/DataDog/datadog-api-client-python/pull/455).
* [Added] Add `tag_config_source` to usage attribution response. See [#449](https://github.com/DataDog/datadog-api-client-python/pull/449).
* [Added] Add endpoints to configure Security Filters. See [#440](https://github.com/DataDog/datadog-api-client-python/pull/440).
* [Added] Add `active_child` nested downtime object to `Downtime` component for downtime APIs. See [#434](https://github.com/DataDog/datadog-api-client-python/pull/434).
* [Added] Add audit logs to usage endpoints. See [#466](https://github.com/DataDog/datadog-api-client-python/pull/466).
* [Added] Add `override_label` and `is_hidden` attribute for `WidgetCustomLink`. See [#438](https://github.com/DataDog/datadog-api-client-python/pull/438).
* [Added] Add monitor `name` and `priority` attributes to synthetics test options. See [#473](https://github.com/DataDog/datadog-api-client-python/pull/473).
* [Fixed] Fix type of day/month response attribute in custom metrics usage. See [#471](https://github.com/DataDog/datadog-api-client-python/pull/471).
* [Fixed] Fix handling of log aggregation `oneOf`. See [#463](https://github.com/DataDog/datadog-api-client-python/pull/463).
* [Fixed] Make `assertions` field optional for multistep synthetics tests, and add `global` config variable type. See [#457](https://github.com/DataDog/datadog-api-client-python/pull/457).
* [Fixed] Properly mark monitor required fields. See [#448](https://github.com/DataDog/datadog-api-client-python/pull/448).
* [Fixed] Rename `incident_integration_metadata` to `incident_integrations` to match API. See [#444](https://github.com/DataDog/datadog-api-client-python/pull/444).
* [Fixed] Properly mark several synthetics attributes as read only. See [#437](https://github.com/DataDog/datadog-api-client-python/pull/437).
* [Fixed] Fix paging attributes of usage attribution endpoints. See [#435](https://github.com/DataDog/datadog-api-client-python/pull/435).
* [Changed] Rename `compliance` to `CSPM` in usage endpoint. See [#466](https://github.com/DataDog/datadog-api-client-python/pull/466).

## 1.0.0 / 2021-05-12

* [Added] Notebooks Public API Documentation. See [#432](https://github.com/DataDog/datadog-api-client-python/pull/432).
* [Added] Add `logs_by_retention` usage property and `GetUsageLogsByRetention` endpoint. See [#425](https://github.com/DataDog/datadog-api-client-python/pull/425).
* [Added] Add anomaly detection method to `SecurityMonitoringRuleDetectionMethod` enum. See [#424](https://github.com/DataDog/datadog-api-client-python/pull/424).
* [Added] Add `with_configured_alert_ids` parameter to get a SLO details endpoint. See [#421](https://github.com/DataDog/datadog-api-client-python/pull/421).
* [Added] Add `setCookie`, `dnsServerPort`,  `allowFailure ` and `isCritical` fields for Synthetics tests. See [#418](https://github.com/DataDog/datadog-api-client-python/pull/418).
* [Added] Add `metadata` property with pagination info to `SLOList` endpoint response. See [#414](https://github.com/DataDog/datadog-api-client-python/pull/414).
* [Added] Add new properties to group widget, note widget and image widget. See [#412](https://github.com/DataDog/datadog-api-client-python/pull/412).
* [Added] Add support for a `rate` metric type in manage metric tags v2 endpoint. See [#409](https://github.com/DataDog/datadog-api-client-python/pull/409).
* [Added] Add support for ICMP Synthetics tests. See [#406](https://github.com/DataDog/datadog-api-client-python/pull/406).
* [Added] Add vSphere usage information. See [#402](https://github.com/DataDog/datadog-api-client-python/pull/402).
* [Added] Mark metric volumes and ingested tags endpoints as stable. See [#396](https://github.com/DataDog/datadog-api-client-python/pull/396).
* [Added] Add `filter[shared]` query parameter for searching dashboards. See [#390](https://github.com/DataDog/datadog-api-client-python/pull/390).
* [Added] Add profiling product fields in usage metering endpoint. See [#389](https://github.com/DataDog/datadog-api-client-python/pull/389).
* [Added] Add `title` and `background_color` properties to dashboard group widget. See [#388](https://github.com/DataDog/datadog-api-client-python/pull/388).
* [Added] Add `marker`, `xaxis` and `yaxis` properties on distribution widgets. See [#400](https://github.com/DataDog/datadog-api-client-python/pull/400).
* [Fixed] Remove default value of `is_column_break` layout property of dashboard. See [#431](https://github.com/DataDog/datadog-api-client-python/pull/431).
* [Fixed] Remove nulltype. See [#401](https://github.com/DataDog/datadog-api-client-python/pull/401).
* [Changed] Enumerate accepted values for fields parameter in usage attribution requests. See [#428](https://github.com/DataDog/datadog-api-client-python/pull/428).
* [Changed] Add new enum value for tick interval and remove `request` as required field from synthetics test. See [#426](https://github.com/DataDog/datadog-api-client-python/pull/426).
* [Deprecated] Deprecate `legend_size` and `show_legend` properties on distribution widgets. See [#400](https://github.com/DataDog/datadog-api-client-python/pull/400).
* [Removed] Remove deprecated Synthetics methods `CreateTest` and `UpdateTest`. See [#403](https://github.com/DataDog/datadog-api-client-python/pull/403).

## 1.0.0b8 / 2021-04-15

* [Added] Add `reflow_type` property to dashboard object. See [#372](https://github.com/DataDog/datadog-api-client-python/pull/372).
* [Added] Add security track and formulas and functions support for geomap dashboard widget. See [#370](https://github.com/DataDog/datadog-api-client-python/pull/370).
* [Added] Generate intake endpoints. See [#367](https://github.com/DataDog/datadog-api-client-python/pull/367).
* [Added] Add endpoint for listing all downtimes for the specified monitor. See [#361](https://github.com/DataDog/datadog-api-client-python/pull/361).
* [Added] Add `modified_at` attribute to user response v2 schema. See [#352](https://github.com/DataDog/datadog-api-client-python/pull/352).
* [Added] Add default environment loading in clients. See [#347](https://github.com/DataDog/datadog-api-client-python/pull/347).
* [Added] Add `passed`, `noSavingResponseBody`, `noScreenshot`, and `disableCors` fields to Synthetics. See [#346](https://github.com/DataDog/datadog-api-client-python/pull/346).
* [Added] Add compliance usage endpoint and compliance host statistics. See [#342](https://github.com/DataDog/datadog-api-client-python/pull/342).
* [Added] Add tag filter options for `/api/v{1,2}/metrics`. See [#340](https://github.com/DataDog/datadog-api-client-python/pull/340).
* [Added] Add usage fields for Heroku and OpenTelemetry. See [#337](https://github.com/DataDog/datadog-api-client-python/pull/337).
* [Added] Add `global_time_target` field to SLO widget. See [#335](https://github.com/DataDog/datadog-api-client-python/pull/335).
* [Added] Add method to export an API test in Synthetics. See [#334](https://github.com/DataDog/datadog-api-client-python/pull/334).
* [Added] Add metadata to usage top average metrics response. See [#333](https://github.com/DataDog/datadog-api-client-python/pull/333).
* [Added] Add median as valid aggregator for formulas and functions. See [#328](https://github.com/DataDog/datadog-api-client-python/pull/328).
* [Fixed] Fix Python template for exclusiveMinimum/Maximum. See [#377](https://github.com/DataDog/datadog-api-client-python/pull/377).
* [Fixed] Make python fail properly when invalid key is passed. See [#350](https://github.com/DataDog/datadog-api-client-python/pull/350).
* [Fixed] Fix parsing of `oneOf` attributes. See [#344](https://github.com/DataDog/datadog-api-client-python/pull/344).
* [Fixed] Browser Test message required. See [#330](https://github.com/DataDog/datadog-api-client-python/pull/330).
* [Changed] Return correct object in `GetBrowserTest` endpoint. See [#359](https://github.com/DataDog/datadog-api-client-python/pull/359).
* [Changed] Change python API model. See [#351](https://github.com/DataDog/datadog-api-client-python/pull/351).
* [Changed] Add agent rules in security monitoring rules queries. See [#336](https://github.com/DataDog/datadog-api-client-python/pull/336).

## 1.0.0b7 / 2021-03-22

* [Added] Add `legend_layout` and `legend_columns` to timeseries widget definition. See [#320](https://github.com/DataDog/datadog-api-client-python/pull/320).
* [Added] Add support for multistep tests in Synthetics. See [#313](https://github.com/DataDog/datadog-api-client-python/pull/313).
* [Added] Add core web vitals to synthetics browser test results. See [#308](https://github.com/DataDog/datadog-api-client-python/pull/308).
* [Added] Add v2 metric tags and metric volumes endpoints. See [#307](https://github.com/DataDog/datadog-api-client-python/pull/307).
* [Added] Add new endpoints for browser and API tests in Synthetics. See [#301](https://github.com/DataDog/datadog-api-client-python/pull/301).
* [Added] Add `groupby_simple_monitor` option to monitors. See [#300](https://github.com/DataDog/datadog-api-client-python/pull/300).
* [Added] Allow formula and functions in query value requests. See [#299](https://github.com/DataDog/datadog-api-client-python/pull/299).
* [Added] Allow formula and functions in toplist requests. See [#298](https://github.com/DataDog/datadog-api-client-python/pull/298).
* [Added] Add slack resource. See [#292](https://github.com/DataDog/datadog-api-client-python/pull/292).
* [Added] Add `detectionMethod` and `newValueOptions` fields to security monitoring rules. See [#290](https://github.com/DataDog/datadog-api-client-python/pull/290).
* [Added] Expose "event-v2 alert" monitor type. See [#289](https://github.com/DataDog/datadog-api-client-python/pull/289).
* [Added] Add new US3 region. See [#288](https://github.com/DataDog/datadog-api-client-python/pull/288).
* [Added] Add `org_name` field to usage attribution response. See [#287](https://github.com/DataDog/datadog-api-client-python/pull/287).
* [Changed] Make query name required in formulas and functions queries. See [#311](https://github.com/DataDog/datadog-api-client-python/pull/311).
* [Changed] Rename objects for formulas and functions to be more generic. See [#294](https://github.com/DataDog/datadog-api-client-python/pull/294).
* [Changed] Update response schema for service level objective operation `GetSLOHistory`. See [#319](https://github.com/DataDog/datadog-api-client-python/pull/319).

## 1.0.0b6 / 2021-02-16

* [Added] Add profile_metrics_query properties to dashboard widget requests. See [#282](https://github.com/DataDog/datadog-api-client-python/pull/282).
* [Added] Add geomap widget to dashboards v1. See [#278](https://github.com/DataDog/datadog-api-client-python/pull/278).
* [Added] Add v2 API for metric tag configuration. See [#277](https://github.com/DataDog/datadog-api-client-python/pull/277).
* [Added] Add Lambda invocations usage to response. See [#276](https://github.com/DataDog/datadog-api-client-python/pull/276).
* [Added] Remove unstable flag for logs apis. See [#268](https://github.com/DataDog/datadog-api-client-python/pull/268).
* [Added] Add restricted roles to monitor update. See [#255](https://github.com/DataDog/datadog-api-client-python/pull/255).
* [Added] Add endpoint for IoT billing usage. See [#251](https://github.com/DataDog/datadog-api-client-python/pull/251).
* [Added] Add query parameters for SLO search endpoint. See [#249](https://github.com/DataDog/datadog-api-client-python/pull/249).
* [Added] Add fields for formula and function query definition and widget formulas. See [#245](https://github.com/DataDog/datadog-api-client-python/pull/245).
* [Added] Add global_time to time_window slo widget. See [#243](https://github.com/DataDog/datadog-api-client-python/pull/243).
* [Added] Update required fields in create and update SLO correction requests. See [#235](https://github.com/DataDog/datadog-api-client-python/pull/235).
* [Added] Add docs for log index creation. See [#232](https://github.com/DataDog/datadog-api-client-python/pull/232).
* [Added] Add SLO Corrections. See [#226](https://github.com/DataDog/datadog-api-client-python/pull/226).
* [Fixed] Add missing tlsVersion and minTlsVersion to Synthetics assertion types. See [#284](https://github.com/DataDog/datadog-api-client-python/pull/284).
* [Fixed] Rule: all nested objects in arrays must be defined on top-level. See [#279](https://github.com/DataDog/datadog-api-client-python/pull/279).
* [Fixed] Add support for DD_SITE in examples. See [#271](https://github.com/DataDog/datadog-api-client-python/pull/271).
* [Fixed] Change dashboards analyzed_spans to spans. See [#270](https://github.com/DataDog/datadog-api-client-python/pull/270).
* [Fixed] Fix AWS tag filter delete request. See [#266](https://github.com/DataDog/datadog-api-client-python/pull/266).
* [Fixed] Remove an unnecessary field from TimeSeriesFormulaAndFunctionEventQuery. See [#265](https://github.com/DataDog/datadog-api-client-python/pull/265).
* [Fixed] Fix unit format in SLO history response. See [#260](https://github.com/DataDog/datadog-api-client-python/pull/260).
* [Fixed] Change dashboards group_by from object to list of objects. See [#259](https://github.com/DataDog/datadog-api-client-python/pull/259).
* [Fixed] Fix monitor location of restricted roles. See [#254](https://github.com/DataDog/datadog-api-client-python/pull/254).
* [Fixed] Format the python client using black. See [#252](https://github.com/DataDog/datadog-api-client-python/pull/252).
* [Fixed] Fix paging parameter names for logs aggregate queries. See [#248](https://github.com/DataDog/datadog-api-client-python/pull/248).
* [Fixed] Update to latest apigentools image. See [#230](https://github.com/DataDog/datadog-api-client-python/pull/230).
* [Fixed] Add additionalProperties: false to synthetics target field. See [#228](https://github.com/DataDog/datadog-api-client-python/pull/228).
* [Changed] Fix integer/number formats in Logs and Synthetics endpoints. See [#229](https://github.com/DataDog/datadog-api-client-python/pull/229).

## 1.0.0b5 / 2021-01-13

* [Added] Add new live and rehydrated logs breakdowns to Usage API. See [#223](https://github.com/DataDog/datadog-api-client-python/pull/223).
* [Added] Add support for Synthetics variables from test. See [#214](https://github.com/DataDog/datadog-api-client-python/pull/214).
* [Added] Add filters to rule endpoints in security monitoring API. See [#209](https://github.com/DataDog/datadog-api-client-python/pull/209).
* [Added] Add Azure app services fields to usage v1 endpoints. See [#208](https://github.com/DataDog/datadog-api-client-python/pull/208).
* [Added] Add mobile RUM OS types usage fields. See [#207](https://github.com/DataDog/datadog-api-client-python/pull/207).
* [Added] Add config variables for synthetics API tests. See [#206](https://github.com/DataDog/datadog-api-client-python/pull/206).
* [Added] Add endpoints for the public API of Logs2Metrics. See [#203](https://github.com/DataDog/datadog-api-client-python/pull/203).
* [Added] Add endpoints for API Keys v2. See [#200](https://github.com/DataDog/datadog-api-client-python/pull/200).
* [Added] Add javascript value to synthetics browser variable types. See [#197](https://github.com/DataDog/datadog-api-client-python/pull/197).
* [Added] Add synthetics assertion operator. See [#186](https://github.com/DataDog/datadog-api-client-python/pull/186).
* [Changed] Extract enum to specific schema in incidents endpoint. See [#222](https://github.com/DataDog/datadog-api-client-python/pull/222).
* [Changed] Extract key sorting enum to a specific schema in key management endpoints. See [#218](https://github.com/DataDog/datadog-api-client-python/pull/218).
* [Changed] Rename `list_sl_os` to `list_slos`. See [#216](https://github.com/DataDog/datadog-api-client-python/pull/216).
* [Removed] Remove Synthetic resources property. See [#201](https://github.com/DataDog/datadog-api-client-python/pull/201).

## 1.0.0b4 / 2020-12-10

* [Added] Add Application keys v2 API. See [#182](https://github.com/DataDog/datadog-api-client-python/pull/182).
* [Added] Mark Usage Attribution endpoint as public beta. See [#170](https://github.com/DataDog/datadog-api-client-python/pull/170).
* [Added] Add AWS filtering endpoints. See [#168](https://github.com/DataDog/datadog-api-client-python/pull/168).
* [Added] Add limit parameter for get usage top average metrics. See [#166](https://github.com/DataDog/datadog-api-client-python/pull/166).
* [Added] Add endpoint to fetch process summaries. See [#165](https://github.com/DataDog/datadog-api-client-python/pull/165).
* [Added] Add synthetics private location endpoints. See [#164](https://github.com/DataDog/datadog-api-client-python/pull/164).
* [Added] Add user_update, recommendation and snapshot as event alert types. See [#163](https://github.com/DataDog/datadog-api-client-python/pull/163).
* [Added] Add Usage Attribution endpoint. See [#161](https://github.com/DataDog/datadog-api-client-python/pull/161).
* [Added] Add new API for incident management usage. See [#159](https://github.com/DataDog/datadog-api-client-python/pull/159).
* [Changed] Mark request bodies as required or explicitly optional. See [#176](https://github.com/DataDog/datadog-api-client-python/pull/176).
* [Changed] Mark query field as optional when searching logs. See [#158](https://github.com/DataDog/datadog-api-client-python/pull/158).
* [Deprecated] Deprecate subscription and billing fields in create organization endpoint. See [#167](https://github.com/DataDog/datadog-api-client-python/pull/167).
* [Removed] Remove org_id parameter from Usage Attribution endpoint. See [#172](https://github.com/DataDog/datadog-api-client-python/pull/172).

## 1.0.0b3 / 2020-11-18

* [Added] Add the incident schema. See [#154](https://github.com/DataDog/datadog-api-client-python/pull/154).
* [Added] Add IP prefixes by location for synthetics endpoints. See [#149](https://github.com/DataDog/datadog-api-client-python/pull/149).
* [Added] Add filter parameter for listing teams and services. See [#148](https://github.com/DataDog/datadog-api-client-python/pull/148).
* [Added] Add restricted roles to monitor create and edit requests. See [#146](https://github.com/DataDog/datadog-api-client-python/pull/146).
* [Added] Add 3 new palettes to the conditional formatting options. See [#141](https://github.com/DataDog/datadog-api-client-python/pull/141).
* [Fixed] Quota & retention are now editable fields in log indexes. See [#150](https://github.com/DataDog/datadog-api-client-python/pull/150).
* [Fixed] Add patch to support validating nullable values. See [#144](https://github.com/DataDog/datadog-api-client-python/pull/144).
* [Changed] Change event_query property to use log query definition in dashboard widgets. See [#155](https://github.com/DataDog/datadog-api-client-python/pull/155).
* [Changed] Rename tracing without limits and traces usage endpoints. See [#145](https://github.com/DataDog/datadog-api-client-python/pull/145).

## 1.0.0b2 / 2020-11-05

* [Added] Add missing synthetics step types. See [#129](https://github.com/DataDog/datadog-api-client-python/pull/129).
* [Added] Add include_tags in logs archives. See [#126](https://github.com/DataDog/datadog-api-client-python/pull/126).
* [Changed] Change teams and services objects names to be incident specific. See [#134](https://github.com/DataDog/datadog-api-client-python/pull/134).
* [Removed] Remove `require_full_window` client default value for monitors. See [#135](https://github.com/DataDog/datadog-api-client-python/pull/135).

## 1.0.0b1 / 2020-10-21

* Initial beta release of this client
