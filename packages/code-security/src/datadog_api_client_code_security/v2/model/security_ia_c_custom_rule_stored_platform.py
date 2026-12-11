# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SecurityIaCCustomRuleStoredPlatform(ModelSimple):
    """
    The IaC (Infrastructure as Code) platform of the files that the rule scans, as stored.
        Rules created outside this API can have a platform that custom rules don't support.
        Scans don't run these rules, and create, update, and validate requests don't accept that platform.
        - `ansible`: Ansible playbooks.
        - `azure_resource_manager`: Azure Resource Manager templates. Custom rules don't support it.
        - `buildah`: Buildah files. Custom rules don't support it.
        - `cicd`: GitHub Actions workflows.
        - `cloudformation`: AWS CloudFormation templates.
        - `common`: Rules that aren't specific to one platform. Custom rules don't support it.
        - `crossplane`: Crossplane manifests. Custom rules don't support it.
        - `docker_compose`: Docker Compose files.
        - `dockerfile`: Dockerfiles.
        - `google_deployment_manager`: Google Cloud Deployment Manager templates. Custom rules don't support it.
        - `grpc`: gRPC Protocol Buffers definitions. Custom rules don't support it.
        - `knative`: Knative manifests. Custom rules don't support it.
        - `kubernetes`: Kubernetes manifests.
        - `openapi`: OpenAPI definitions. Custom rules don't support it.
        - `pulumi`: Pulumi programs. Custom rules don't support it.
        - `serverless_fw`: Serverless Framework files. Custom rules don't support it.
        - `terraform`: Terraform configuration files.

    :param value: Must be one of ["ansible", "azure_resource_manager", "buildah", "cicd", "cloudformation", "common", "crossplane", "docker_compose", "dockerfile", "google_deployment_manager", "grpc", "knative", "kubernetes", "openapi", "pulumi", "serverless_fw", "terraform"].
    :type value: str
    """

    allowed_values = {
        "ansible",
        "azure_resource_manager",
        "buildah",
        "cicd",
        "cloudformation",
        "common",
        "crossplane",
        "docker_compose",
        "dockerfile",
        "google_deployment_manager",
        "grpc",
        "knative",
        "kubernetes",
        "openapi",
        "pulumi",
        "serverless_fw",
        "terraform",
    }
    ANSIBLE: ClassVar["SecurityIaCCustomRuleStoredPlatform"]
    AZURE_RESOURCE_MANAGER: ClassVar["SecurityIaCCustomRuleStoredPlatform"]
    BUILDAH: ClassVar["SecurityIaCCustomRuleStoredPlatform"]
    CICD: ClassVar["SecurityIaCCustomRuleStoredPlatform"]
    CLOUDFORMATION: ClassVar["SecurityIaCCustomRuleStoredPlatform"]
    COMMON: ClassVar["SecurityIaCCustomRuleStoredPlatform"]
    CROSSPLANE: ClassVar["SecurityIaCCustomRuleStoredPlatform"]
    DOCKER_COMPOSE: ClassVar["SecurityIaCCustomRuleStoredPlatform"]
    DOCKERFILE: ClassVar["SecurityIaCCustomRuleStoredPlatform"]
    GOOGLE_DEPLOYMENT_MANAGER: ClassVar["SecurityIaCCustomRuleStoredPlatform"]
    GRPC: ClassVar["SecurityIaCCustomRuleStoredPlatform"]
    KNATIVE: ClassVar["SecurityIaCCustomRuleStoredPlatform"]
    KUBERNETES: ClassVar["SecurityIaCCustomRuleStoredPlatform"]
    OPENAPI: ClassVar["SecurityIaCCustomRuleStoredPlatform"]
    PULUMI: ClassVar["SecurityIaCCustomRuleStoredPlatform"]
    SERVERLESS_FW: ClassVar["SecurityIaCCustomRuleStoredPlatform"]
    TERRAFORM: ClassVar["SecurityIaCCustomRuleStoredPlatform"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SecurityIaCCustomRuleStoredPlatform.ANSIBLE = SecurityIaCCustomRuleStoredPlatform("ansible")
SecurityIaCCustomRuleStoredPlatform.AZURE_RESOURCE_MANAGER = SecurityIaCCustomRuleStoredPlatform(
    "azure_resource_manager"
)
SecurityIaCCustomRuleStoredPlatform.BUILDAH = SecurityIaCCustomRuleStoredPlatform("buildah")
SecurityIaCCustomRuleStoredPlatform.CICD = SecurityIaCCustomRuleStoredPlatform("cicd")
SecurityIaCCustomRuleStoredPlatform.CLOUDFORMATION = SecurityIaCCustomRuleStoredPlatform("cloudformation")
SecurityIaCCustomRuleStoredPlatform.COMMON = SecurityIaCCustomRuleStoredPlatform("common")
SecurityIaCCustomRuleStoredPlatform.CROSSPLANE = SecurityIaCCustomRuleStoredPlatform("crossplane")
SecurityIaCCustomRuleStoredPlatform.DOCKER_COMPOSE = SecurityIaCCustomRuleStoredPlatform("docker_compose")
SecurityIaCCustomRuleStoredPlatform.DOCKERFILE = SecurityIaCCustomRuleStoredPlatform("dockerfile")
SecurityIaCCustomRuleStoredPlatform.GOOGLE_DEPLOYMENT_MANAGER = SecurityIaCCustomRuleStoredPlatform(
    "google_deployment_manager"
)
SecurityIaCCustomRuleStoredPlatform.GRPC = SecurityIaCCustomRuleStoredPlatform("grpc")
SecurityIaCCustomRuleStoredPlatform.KNATIVE = SecurityIaCCustomRuleStoredPlatform("knative")
SecurityIaCCustomRuleStoredPlatform.KUBERNETES = SecurityIaCCustomRuleStoredPlatform("kubernetes")
SecurityIaCCustomRuleStoredPlatform.OPENAPI = SecurityIaCCustomRuleStoredPlatform("openapi")
SecurityIaCCustomRuleStoredPlatform.PULUMI = SecurityIaCCustomRuleStoredPlatform("pulumi")
SecurityIaCCustomRuleStoredPlatform.SERVERLESS_FW = SecurityIaCCustomRuleStoredPlatform("serverless_fw")
SecurityIaCCustomRuleStoredPlatform.TERRAFORM = SecurityIaCCustomRuleStoredPlatform("terraform")
