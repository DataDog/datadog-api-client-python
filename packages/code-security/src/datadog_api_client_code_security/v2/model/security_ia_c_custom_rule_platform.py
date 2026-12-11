# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SecurityIaCCustomRulePlatform(ModelSimple):
    """
    The IaC (Infrastructure as Code) platform of the files that the rule scans.
        - `ansible`: Ansible playbooks.
        - `cicd`: GitHub Actions workflows.
        - `cloudformation`: AWS CloudFormation templates.
        - `docker_compose`: Docker Compose files.
        - `dockerfile`: Dockerfiles.
        - `kubernetes`: Kubernetes manifests.
        - `terraform`: Terraform configuration files.

        List operations filter on it with `filter[platform]=terraform`.

    :param value: Must be one of ["ansible", "cicd", "cloudformation", "docker_compose", "dockerfile", "kubernetes", "terraform"].
    :type value: str
    """

    allowed_values = {
        "ansible",
        "cicd",
        "cloudformation",
        "docker_compose",
        "dockerfile",
        "kubernetes",
        "terraform",
    }
    ANSIBLE: ClassVar["SecurityIaCCustomRulePlatform"]
    CICD: ClassVar["SecurityIaCCustomRulePlatform"]
    CLOUDFORMATION: ClassVar["SecurityIaCCustomRulePlatform"]
    DOCKER_COMPOSE: ClassVar["SecurityIaCCustomRulePlatform"]
    DOCKERFILE: ClassVar["SecurityIaCCustomRulePlatform"]
    KUBERNETES: ClassVar["SecurityIaCCustomRulePlatform"]
    TERRAFORM: ClassVar["SecurityIaCCustomRulePlatform"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SecurityIaCCustomRulePlatform.ANSIBLE = SecurityIaCCustomRulePlatform("ansible")
SecurityIaCCustomRulePlatform.CICD = SecurityIaCCustomRulePlatform("cicd")
SecurityIaCCustomRulePlatform.CLOUDFORMATION = SecurityIaCCustomRulePlatform("cloudformation")
SecurityIaCCustomRulePlatform.DOCKER_COMPOSE = SecurityIaCCustomRulePlatform("docker_compose")
SecurityIaCCustomRulePlatform.DOCKERFILE = SecurityIaCCustomRulePlatform("dockerfile")
SecurityIaCCustomRulePlatform.KUBERNETES = SecurityIaCCustomRulePlatform("kubernetes")
SecurityIaCCustomRulePlatform.TERRAFORM = SecurityIaCCustomRulePlatform("terraform")
