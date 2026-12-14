from pydantic import BaseModel, Field


class TransferEndpoint(BaseModel):
    endpoint_id: str = Field(description="ID of the endpoint")
    display_name: str = Field(description="Friendly name for the endpoint")
    owner_id: str = Field(description="ID of the endpoint owner")
    owner_string: str = Field(description="Identity name of the endpoint owner")
    type: str = Field(description="The type of endpoint")
    description: str | None = Field(default=None, description="A description of the endpoint")


class TransferEvent(BaseModel):
    code: str = Field(description="A code indicating the type of the event.")
    is_error: bool = Field(description="true if event is an error event")
    description: str = Field(description="A description of the event.")
    details: str = Field(description="Type specific details about the event.")
    time: str = Field(
        description=(
            "The date and time the event occurred, in ISO 8601 format"
            " (YYYY-MM-DD HH:MM:SS) and UTC."
        )
    )


class TransferTaskError(BaseModel):
    code: str = Field(description="A code indicating the type of error.")
    description: str = Field(description="A description of the error.")


class TransferTask(BaseModel):
    task_id: str = Field(description="ID of the task")
    type: str = Field(description="The type of task: TRANSFER or DELETE.")
    status: str = Field(
        description="The status of the task: ACTIVE, INACTIVE, SUCCEEDED, or FAILED."
    )
    nice_status: str | None = Field(
        default=None,
        description=(
            "For ACTIVE and INACTIVE tasks, a more detailed status code (e.g. OK, Queued,"
            " PERMISSION_DENIED). Null for completed tasks."
        ),
    )
    nice_status_short_description: str | None = Field(
        default=None,
        description="A human-readable description of nice_status.",
    )
    fatal_error: TransferTaskError | None = Field(
        default=None,
        description="The error that caused the task to fail, if the task FAILED.",
    )
    is_paused: bool = Field(
        description="true if the task is paused, by a pause rule or an administrator."
    )
    label: str | None = Field(default=None, description="The user-supplied label for the task.")
    source_endpoint_id: str | None = Field(default=None, description="ID of the source collection")
    source_endpoint_display_name: str | None = Field(
        default=None, description="Display name of the source collection"
    )
    destination_endpoint_id: str | None = Field(
        default=None,
        description="ID of the destination collection. Null for DELETE tasks.",
    )
    destination_endpoint_display_name: str | None = Field(
        default=None,
        description="Display name of the destination collection. Null for DELETE tasks.",
    )
    request_time: str = Field(
        description="The date and time the task was submitted, in ISO 8601 format and UTC."
    )
    completion_time: str | None = Field(
        default=None,
        description=(
            "The date and time the task completed, in ISO 8601 format and UTC."
            " Null if the task has not completed."
        ),
    )
    deadline: str | None = Field(
        default=None,
        description=(
            "The date and time after which the task will expire if it has not completed,"
            " in ISO 8601 format and UTC."
        ),
    )
    files: int = Field(description="The total number of files in the task.")
    directories: int = Field(description="The total number of directories in the task.")
    files_transferred: int = Field(description="The number of files transferred so far.")
    files_skipped: int = Field(
        description="The number of files skipped due to sync_level or skip_source_errors."
    )
    subtasks_total: int = Field(description="The total number of subtasks in the task.")
    subtasks_pending: int = Field(description="The number of subtasks not yet completed.")
    subtasks_succeeded: int = Field(description="The number of subtasks that succeeded.")
    subtasks_failed: int = Field(description="The number of subtasks that failed.")
    subtasks_retrying: int = Field(
        description="The number of subtasks that encountered an error and are being retried."
    )
    faults: int = Field(
        description="The number of faults (retryable errors) the task has encountered."
    )
    bytes_transferred: int = Field(description="The number of bytes transferred so far.")
    effective_bytes_per_second: int = Field(
        description="The average transfer rate of the task, in bytes per second."
    )


class TransferSubmitResponse(BaseModel):
    task_id: str = Field(description="ID of the transfer task")


class TransferFile(BaseModel):
    name: str = Field(description="Name of the file")
    type: str = Field(description="The type of the entry: dir, file, or invalid_symlink.")
    link_target: str | None = Field(
        default=None,
        description=(
            "If this entry is a symlink (valid or invalid), this is the path of its target,"
            " which may be an absolute or relative path. If this entry is not a symlink, this"
            " field is null."
        ),
    )
    user: str | None = Field(
        default=None,
        description="The user owning the file or directory, if applicable.",
    )
    group: str | None = Field(
        default=None,
        description="The group owning the file or directory, if applicable.",
    )
    permissions: str = Field(description="The unix permissions, as an octal mode string.")
    size: int = Field(description="The file size in bytes.")
    last_modified: str = Field(
        description=(
            "The date and time the file or directory was last modified, in modified ISO 8601"
            " format: YYYY-MM-DD HH:MM:SS+00:00, i.e. using space instead of 'T' to separate"
            " date and time. Always in UTC, indicated explicitly with a trailing '+00:00'"
            " timezone."
        )
    )


###
# Pagination
###


class TransferList(BaseModel):
    offset: int = Field(description="Zero based offset into the result set.")
    limit: int = Field(description="Maximum number of results to return.")


class TransferEndpointList(TransferList):
    has_next_page: bool = Field(
        description="Indicates whether making a query at the next offset would yield more results",
    )
    data: list[TransferEndpoint] = Field(description="Set of transfer endpoints")


class TransferEventList(TransferList):
    data: list[TransferEvent] = Field(description="Set of transfer task events")


class TransferFileList(TransferList):
    data: list[TransferFile] = Field(description="Set of transfer file data")
