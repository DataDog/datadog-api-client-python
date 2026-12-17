# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelComposed,
    cached_property,
)


class TimelineCellContent(ModelComposed):
    def __init__(self, **kwargs):
        """
        The content payload of a timeline cell, varying by cell type. Cell types without a typed payload do not match any of these schemas, so strictly typed clients receive their ``cell_content`` unparsed.

        :param attachments: Attachments linked to the comment.
        :type attachments: [TimelineCellContentCommentAttachment], optional

        :param message: The text content of the comment. Supports Markdown formatting.
        :type message: str

        :param assignee: The UUID of the user the work item was assigned to at creation.
        :type assignee: str, optional

        :param attributes: Key-value pairs of work item attributes. Each key maps to an array of string values, used for flexible metadata such as labels or tags.
        :type attributes: CaseObjectAttributes, optional

        :param case_key: The key of the work item.
        :type case_key: str

        :param notebook_id: The ID of the investigation notebook linked at creation.
        :type notebook_id: int, optional

        :param priority: The priority of the work item at creation.
        :type priority: str, optional

        :param split_from_case_id: The ID of the work item this one was split from.
        :type split_from_case_id: str, optional

        :param split_reason: The reason the work item was split from another.
        :type split_reason: str, optional

        :param status_name: The status of the work item at creation.
        :type status_name: str, optional

        :param title: The title of the work item at creation.
        :type title: str, optional

        :param type: The work item type at creation.
        :type type: str, optional

        :param field: The lifecycle field that changed, for example `status_name`.
        :type field: str

        :param maintenance_window_name: The name of the maintenance window that caused the change, if any.
        :type maintenance_window_name: str, optional

        :param value: The new value of the field.
        :type value: bool, date, datetime, dict, float, int, list, str, UUID, none_type

        :param current: The value of the custom attribute after the change.
        :type current: bool, date, datetime, dict, float, int, list, str, UUID, none_type, optional

        :param display_name: The display name of the custom attribute that changed.
        :type display_name: str

        :param is_multi: Whether the custom attribute holds multiple values.
        :type is_multi: bool, optional

        :param previous: The value of the custom attribute before the change.
        :type previous: bool, date, datetime, dict, float, int, list, str, UUID, none_type, optional
        """
        super().__init__(kwargs)

    @cached_property
    def _composed_schemas(_):
        # we need this here to make our import statements work
        # we must store _composed_schemas in here so the code is only run
        # when we invoke this method. If we kept this at the class
        # level we would get an error because the class level
        # code would be run when this module is imported, and these composed
        # classes don't exist yet because their module has not finished
        # loading
        from datadog_api_client.v2.model.timeline_cell_content_comment import TimelineCellContentComment
        from datadog_api_client.v2.model.timeline_cell_content_case_created import TimelineCellContentCaseCreated
        from datadog_api_client.v2.model.timeline_cell_content_lifecycle import TimelineCellContentLifecycle
        from datadog_api_client.v2.model.timeline_cell_content_attribute_update import (
            TimelineCellContentAttributeUpdate,
        )
        from datadog_api_client.v2.model.timeline_cell_content_custom_attribute_update import (
            TimelineCellContentCustomAttributeUpdate,
        )

        return {
            "oneOf": [
                TimelineCellContentComment,
                TimelineCellContentCaseCreated,
                TimelineCellContentLifecycle,
                TimelineCellContentAttributeUpdate,
                TimelineCellContentCustomAttributeUpdate,
            ],
        }
