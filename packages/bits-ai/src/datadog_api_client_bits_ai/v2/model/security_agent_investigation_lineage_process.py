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
    from datadog_api_client_bits_ai.v2.model.security_agent_investigation_lineage_process_verdict import (
        SecurityAgentInvestigationLineageProcessVerdict,
    )


class SecurityAgentInvestigationLineageProcess(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_bits_ai.v2.model.security_agent_investigation_lineage_process_verdict import (
            SecurityAgentInvestigationLineageProcessVerdict,
        )

        return {
            "command_line": (str,),
            "image_path": (str,),
            "is_alert_process": (bool,),
            "parent_process_id": (str,),
            "parent_start_time": (str,),
            "pid": (int,),
            "process_id": (str,),
            "start_time": (str,),
            "step": (str,),
            "verdict": (SecurityAgentInvestigationLineageProcessVerdict,),
        }

    attribute_map = {
        "command_line": "command_line",
        "image_path": "image_path",
        "is_alert_process": "is_alert_process",
        "parent_process_id": "parent_process_id",
        "parent_start_time": "parent_start_time",
        "pid": "pid",
        "process_id": "process_id",
        "start_time": "start_time",
        "step": "step",
        "verdict": "verdict",
    }

    def __init__(
        self_,
        is_alert_process: bool,
        process_id: str,
        command_line: Union[str, UnsetType] = unset,
        image_path: Union[str, UnsetType] = unset,
        parent_process_id: Union[str, UnsetType] = unset,
        parent_start_time: Union[str, UnsetType] = unset,
        pid: Union[int, UnsetType] = unset,
        start_time: Union[str, UnsetType] = unset,
        step: Union[str, UnsetType] = unset,
        verdict: Union[SecurityAgentInvestigationLineageProcessVerdict, UnsetType] = unset,
        **kwargs,
    ):
        """
        A process in a process tree.

        :param command_line: Command line of the process. URLs and email addresses in it are rewritten so they can't be clicked,
            such as ``hxxps://example[.]com``.
        :type command_line: str, optional

        :param image_path: Path of the process's executable.
        :type image_path: str, optional

        :param is_alert_process: Whether the alert was raised on this process.
        :type is_alert_process: bool

        :param parent_process_id: ID of the parent process.
        :type parent_process_id: str, optional

        :param parent_start_time: When the parent process started.
        :type parent_start_time: str, optional

        :param pid: Operating system ID of the process.
        :type pid: int, optional

        :param process_id: ID of the process, as the endpoint security product reports it.
        :type process_id: str

        :param start_time: When the process started.
        :type start_time: str, optional

        :param step: The step that investigated this process, as named in ``steps``.
        :type step: str, optional

        :param verdict: Verdict on the process. Absent when the process has none.
        :type verdict: SecurityAgentInvestigationLineageProcessVerdict, optional
        """
        if command_line is not unset:
            kwargs["command_line"] = command_line
        if image_path is not unset:
            kwargs["image_path"] = image_path
        if parent_process_id is not unset:
            kwargs["parent_process_id"] = parent_process_id
        if parent_start_time is not unset:
            kwargs["parent_start_time"] = parent_start_time
        if pid is not unset:
            kwargs["pid"] = pid
        if start_time is not unset:
            kwargs["start_time"] = start_time
        if step is not unset:
            kwargs["step"] = step
        if verdict is not unset:
            kwargs["verdict"] = verdict
        super().__init__(kwargs)

        self_.is_alert_process = is_alert_process
        self_.process_id = process_id
