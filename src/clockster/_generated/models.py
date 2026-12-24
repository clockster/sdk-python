"""Every shape the Company API answers with or accepts, as TypedDicts.

Generated from openapi/company-v3.json — see scripts/generate.py. A key the document marks optional
is `NotRequired`, which is what an `include` relation is: absent unless it was asked for, never null
because it was not.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Literal, TypedDict

if TYPE_CHECKING:
    # 3.11 has it in `typing`; the annotations here are strings either way, so this import runs in
    # no interpreter and the package keeps its single dependency.
    from typing_extensions import NotRequired, deprecated
else:

    def deprecated(message: str) -> Any:
        # PEP 702's marker: a TypedDict never warns at run time, so the attribute is all it keeps.
        def mark(shape: Any) -> Any:
            shape.__deprecated__ = message

            return shape

        return mark


__all__ = [
    "Attachment",
    "AttendanceInclude",
    "AttendanceListResponse",
    "AttendanceListRow",
    "AttendanceOutcome",
    "AttendanceRecord",
    "AttendanceRecordAttendanceItem",
    "AttendanceRecordBody",
    "AttendanceRecordResponse",
    "AttendanceRecordRow",
    "AttendanceSource",
    "AttendanceStatus",
    "Checklist",
    "ChecklistComment",
    "ChecklistIssue",
    "ChecklistItem",
    "ChecklistManager",
    "ChecklistsCreateBody",
    "ChecklistsCreateChecklist",
    "ChecklistsCreateChecklistItem",
    "ChecklistsCreateResponse",
    "ChecklistsDeleteResponse",
    "ChecklistsGetResponse",
    "ChecklistsInclude",
    "ChecklistsItemType",
    "ChecklistsListResponse",
    "ChecklistsPriority",
    "ChecklistsStatus",
    "ChecklistsType",
    "Company",
    "DeleteOutcome",
    "Department",
    "DepartmentsDeleteResponse",
    "DepartmentsGetResponse",
    "DepartmentsInclude",
    "DepartmentsListResponse",
    "DepartmentsUpsertBody",
    "DepartmentsUpsertItem",
    "DepartmentsUpsertResponse",
    "DismissalReason",
    "Document",
    "DocumentSignature",
    "DocumentSigner",
    "DocumentsDeleteResponse",
    "DocumentsEmploymentType",
    "DocumentsGetResponse",
    "DocumentsInclude",
    "DocumentsListResponse",
    "DocumentsParty",
    "DocumentsType",
    "DocumentsUpsertBody",
    "DocumentsUpsertDocument",
    "DocumentsUpsertResponse",
    "Employee",
    "EmployeeDismissal",
    "EmployeeIdentity",
    "EmployeeMeta",
    "EmployeeRef",
    "EmployeeShort",
    "EntityRef",
    "FilesUploadData",
    "FilesUploadResponse",
    "FreeSchedule",
    "LaborContract",
    "LeaveRequestInput",
    "LeaveSchedule",
    "Location",
    "LocationsDeleteResponse",
    "LocationsGetResponse",
    "LocationsInclude",
    "LocationsListResponse",
    "LocationsUpsertBody",
    "LocationsUpsertItem",
    "LocationsUpsertResponse",
    "MeData",
    "MeResponse",
    "PageLinks",
    "PageMeta",
    "PayrollPayslipsListResponse",
    "PayrollPayslipsListRow",
    "PayrollPayslipsListRowPeriod",
    "PayrollPayslipsListRowSalary",
    "PayrollPayslipsListRowUser",
    "PayrollPayslipsStatus",
    "PayrollSingleAdjustmentsCreateAdjustment",
    "PayrollSingleAdjustmentsCreateBody",
    "PayrollSingleAdjustmentsCreateResponse",
    "PayrollSingleAdjustmentsDeleteResponse",
    "PayrollSingleAdjustmentsListResponse",
    "PayrollSingleAdjustmentsType",
    "Payslip",
    "PayslipLine",
    "PayslipPeriod",
    "PayslipSalary",
    "PermissionTemplate",
    "PermissionTemplatesGetResponse",
    "PermissionTemplatesListResponse",
    "PermissionTemplatesRole",
    "Position",
    "PositionsDeleteResponse",
    "PositionsGetResponse",
    "PositionsListResponse",
    "PositionsUpsertBody",
    "PositionsUpsertItem",
    "PositionsUpsertResponse",
    "Refusal",
    "RefusalError",
    "Schedule",
    "ScheduleShift",
    "ScheduleUser",
    "SchedulesCreateBody",
    "SchedulesCreateResponse",
    "SchedulesDeleteResponse",
    "SchedulesGetResponse",
    "SchedulesLeaveType",
    "SchedulesType",
    "SingleAdjustment",
    "SingleAdjustmentUser",
    "Task",
    "TaskItem",
    "TasksDeleteResponse",
    "TasksGetResponse",
    "TasksInclude",
    "TasksListResponse",
    "TasksPriority",
    "TasksStatus",
    "TasksUpsertBody",
    "TasksUpsertResponse",
    "TasksUpsertTask",
    "TasksUpsertTaskItem",
    "TimesheetActual",
    "TimesheetActualShift",
    "TimesheetDay",
    "TimesheetPageMeta",
    "TimesheetPlan",
    "TimesheetPlanShift",
    "TimesheetVariance",
    "TimesheetsInclude",
    "TimesheetsListMeta",
    "TimesheetsListResponse",
    "TimesheetsListRow",
    "TimesheetsListRowActual",
    "TimesheetsListRowActualShift",
    "TimesheetsListRowPlanned",
    "TimesheetsListRowPlannedShift",
    "TimesheetsListRowVariance",
    "UploadedFile",
    "UpsertOutcome",
    "UserFilter",
    "UserFiltersDeleteResponse",
    "UserFiltersGetResponse",
    "UserFiltersInclude",
    "UserFiltersListResponse",
    "UserFiltersUpsertBody",
    "UserFiltersUpsertItem",
    "UserFiltersUpsertResponse",
    "UserRequest",
    "UserRequestApprover",
    "UserRequestContent",
    "UserRequestContentClockin",
    "UserRequestPeriod",
    "UserRequestsApproveBody",
    "UserRequestsApproveResponse",
    "UserRequestsCancelBody",
    "UserRequestsCancelResponse",
    "UserRequestsCreateResponse",
    "UserRequestsGetResponse",
    "UserRequestsInclude",
    "UserRequestsLeaveType",
    "UserRequestsListResponse",
    "UserRequestsRejectBody",
    "UserRequestsRejectResponse",
    "UserRequestsStatus",
    "UserRequestsType",
    "UsersDismissBody",
    "UsersDismissResponse",
    "UsersDismissUser",
    "UsersEmployment",
    "UsersGender",
    "UsersGetResponse",
    "UsersInclude",
    "UsersListResponse",
    "UsersLocale",
    "UsersRole",
    "UsersStatus",
    "UsersUpsertBody",
    "UsersUpsertResponse",
    "UsersUpsertUser",
    "ValidationRefusal",
    "ValidationRefusalError",
    "WebhookAuth",
    "WebhookDelivery",
    "WebhookDeliveryPayload",
    "WebhookEndpoint",
    "WebhookEndpointAuth",
    "WebhookHealth",
    "WebhooksCreateAuthBasic",
    "WebhooksCreateBody",
    "WebhooksCreateResponse",
    "WebhooksDeleteResponse",
    "WebhooksDeliveriesGetResponse",
    "WebhooksDeliveriesInclude",
    "WebhooksDeliveriesListResponse",
    "WebhooksDeliveriesRedeliverResponse",
    "WebhooksEvent",
    "WebhooksEventsListResponse",
    "WebhooksGetResponse",
    "WebhooksListResponse",
    "WebhooksRotateSecretResponse",
    "WebhooksUpdateAuthBasic",
    "WebhooksUpdateBody",
    "WebhooksUpdateResponse",
    "WorkSchedule",
    "WorkScheduleShift",
]


AttendanceInclude = Literal["user", "location", "attachments"]

AttendanceSource = Literal["device", "mobile", "frontend", "api", "system"]

AttendanceStatus = Literal["out", "in", "break"]

ChecklistsInclude = Literal["items", "managers", "users", "issues", "comments", "attachments", "author"]

ChecklistsItemType = Literal["checkbox", "boolean", "option", "number", "comment"]

ChecklistsPriority = Literal["low", "normal", "high"]

ChecklistsStatus = Literal["created", "started", "completed", "incompleted", "pastdue", "pending"]

ChecklistsType = Literal["default", "audit"]

DepartmentsInclude = Literal["managers"]

DocumentsEmploymentType = Literal["full_time", "part_time", "irregular_hours", "contract_1", "contract_2", "apprenticeship", "traineeship", "piece_rate", "probation", "outstaffing"]

DocumentsInclude = Literal["attachments", "signers", "labor_contract"]

DocumentsParty = Literal["employee", "counterparty"]

DocumentsType = Literal["passport", "cv", "diploma", "medical", "photo", "other", "medical_book", "employment_agreement", "termination_of_employment_agreement", "equipment_agreement", "application", "order", "supplementary_agreement", "job_description", "nda", "non_compete_agreement", "data_processing_agreement", "act_of_service_acceptance", "health_and_safety_briefing", "shift_schedule", "letter", "vacation_schedule", "contract", "agreement", "goods_release_note", "reconciliation_act", "return_to_supplier", "asset_transfer_act", "driver_license", "birth_certificate", "marriage_certificate", "divorce_certificate", "change_fio_certificate", "srts", "vaccination", "social_id", "disability_certificate", "large_family_certificate", "asp_certificate", "tech_passport", "pension", "rk_passport", "student_card", "vnzh", "pcr_certificate", "lbg_card", "insurance_policy", "hunter", "oralman", "attorney"]

LocationsInclude = Literal["managers"]

PayrollPayslipsStatus = Literal["draft", "approved", "paid"]

PayrollSingleAdjustmentsType = Literal["service_charge", "single_addition_pre_tax", "single_addition_post_tax", "single_loan", "single_deduction_pre_tax", "single_deduction_post_tax", "withholding"]

PermissionTemplatesRole = Literal["admin", "employee"]

SchedulesLeaveType = Literal["annual", "unpaid", "sick", "unpaid_sick", "maternity", "paternity", "special", "day_off", "compensatory", "personal", "emergency", "unexcused_absence"]

SchedulesType = Literal["work", "free", "leave"]

TasksInclude = Literal["items", "managers", "user", "author"]

TasksPriority = Literal[0, 1]

TasksStatus = Literal["created", "started", "paused", "completed", "incompleted", "pastdue"]

TimesheetsInclude = Literal["actual", "variance", "user", "location", "department", "position"]

UserFiltersInclude = Literal["managers"]

UserRequestsInclude = Literal["content", "user", "author", "approvers"]

UserRequestsLeaveType = Literal["annual", "unpaid", "sick", "unpaid_sick", "maternity", "paternity", "special", "partial_day", "day_off", "compensatory", "personal", "emergency"]

UserRequestsStatus = Literal["pending", "accepted", "rejected", "cancelled", "approval", "execution", "signing"]

UserRequestsType = Literal["leave", "work", "general", "finance"]

UsersEmployment = Literal["full_time", "part_time", "irregular_hours", "contract_1", "contract_2", "apprenticeship", "traineeship", "piece_rate", "probation", "outstaffing"]

UsersGender = Literal["male", "female", "other"]

UsersInclude = Literal["location", "locations", "department", "position", "user_filters", "dismissal", "meta", "permission_template", "managed_locations", "managed_departments", "managed_user_filters"]

UsersLocale = Literal["en", "ru", "kk", "uk", "id", "uz", "az", "fr", "vi", "zh"]

UsersRole = Literal["admin", "employee"]

UsersStatus = Literal["active", "dismissed", "all"]

WebhooksDeliveriesInclude = Literal["payload"]

WebhooksEvent = Literal["user.created", "user.updated", "user.deleted", "user.restored", "user.purged", "location.created", "location.updated", "location.deleted", "department.created", "department.updated", "department.deleted", "position.created", "position.updated", "position.deleted", "task.created", "task.completed", "task.approved", "task.rejected", "task.reopened", "task.deleted", "checklist.created", "checklist.completed", "checklist.approved", "checklist.rejected", "checklist.deleted", "document.signed", "document.rejected", "document.revoked", "document.annulled", "payslip.approved", "payslip.deleted", "user_request.created", "user_request.approved", "user_request.rejected", "user_request.cancelled"]

class WorkSchedule(TypedDict):
    # Which kind of day this is, and with it what else the item requires.
    type: SchedulesType
    # The days this applies to, each `YYYY-MM-DD`. No repeats.
    dates: list[str]
    # Who the day is for, by id. At least one, and no repeats.
    users: list[int]
    # The location this is filed against, by id. Null clears it.
    location_id: NotRequired[int | None]
    # The department this is filed against, by id. Null clears it.
    department_id: NotRequired[int | None]
    # The position this is filed against, by id. Null clears it.
    position_id: NotRequired[int | None]
    # The UTC offset the clock times beside it are read in — `Z`, or `+05:00`. An offset rather than
    # a zone name, so the day is fixed to a moment rather than to a rule that may be changed later.
    timezone: str
    # When it starts, as a clock time `HH:MM:SS`, read in the offset beside it.
    start: NotRequired[str | None]
    # When it ends, as a clock time `HH:MM:SS`, read in the offset beside it.
    end: NotRequired[str | None]
    # Unpaid break within the day, in seconds.
    break_time: NotRequired[int | None]
    # How late an arrival still counts as on time, in seconds.
    grace_start: NotRequired[int | None]
    # How early a departure still counts as a full day, in seconds.
    grace_end: NotRequired[int | None]
    # How long before the start a punch still belongs to the day, in seconds, whole hours only. Left
    # out or null, the company setting applies.
    boundary_start: NotRequired[int | None]
    # How long after the end a punch still belongs to the day, in seconds, whole hours only. Left
    # out or null, the company setting applies.
    boundary_end: NotRequired[int | None]
    # Split the day into shifts instead of one span. Each carries its own clock times and may sit
    # somewhere other than the day does.
    shifts: NotRequired[list[WorkScheduleShift] | None]

class WorkScheduleShift(TypedDict):
    # When it starts, as a clock time `HH:MM:SS`, read in the offset beside it.
    start: str
    # When it ends, as a clock time `HH:MM:SS`, read in the offset beside it.
    end: str
    # The location this is filed against, by id. Null clears it.
    location_id: NotRequired[int | None]
    # The department this is filed against, by id. Null clears it.
    department_id: NotRequired[int | None]
    # The position this is filed against, by id. Null clears it.
    position_id: NotRequired[int | None]

class FreeSchedule(TypedDict):
    # Which kind of day this is, and with it what else the item requires.
    type: SchedulesType
    # The days this applies to, each `YYYY-MM-DD`. No repeats.
    dates: list[str]
    # Who the day is for, by id. At least one, and no repeats.
    users: list[int]
    # The location this is filed against, by id. Null clears it.
    location_id: NotRequired[int | None]
    # The department this is filed against, by id. Null clears it.
    department_id: NotRequired[int | None]
    # The position this is filed against, by id. Null clears it.
    position_id: NotRequired[int | None]
    # The UTC offset the clock times beside it are read in — `Z`, or `+05:00`. An offset rather than
    # a zone name, so the day is fixed to a moment rather than to a rule that may be changed later.
    timezone: str
    # When it starts, as a clock time `HH:MM:SS`, read in the offset beside it.
    start: str
    # When it ends, as a clock time `HH:MM:SS`, read in the offset beside it.
    end: str
    # How long the person is expected to work that day, in seconds.
    time_planned: NotRequired[int | None]
    # How long after the end a punch still belongs to the day, in seconds, whole hours only. Left
    # out or null, the company setting applies.
    boundary_end: NotRequired[int | None]

class LeaveSchedule(TypedDict):
    # Which kind of day this is, and with it what else the item requires.
    type: SchedulesType
    # The days this applies to, each `YYYY-MM-DD`. No repeats.
    dates: list[str]
    # Who the day is for, by id. At least one, and no repeats.
    users: list[int]
    # The location this is filed against, by id. Null clears it.
    location_id: NotRequired[int | None]
    # The department this is filed against, by id. Null clears it.
    department_id: NotRequired[int | None]
    # The position this is filed against, by id. Null clears it.
    position_id: NotRequired[int | None]
    # What kind of leave the day is.
    leave_type: SchedulesLeaveType

class LeaveRequestInput(TypedDict):
    # The kind of request, and with it what else the body requires. Only `leave` is filed so far;
    # another kind answers `422`.
    type: UserRequestsType
    # The employee the leave is for, by id.
    user_id: int
    # The employee's reason, posted in the request's discussion as theirs.
    comment: NotRequired[str | None]
    # Who decides, in order, for an employee whose approval route names no approver but them, or who
    # has none. Ignored when the route names one.
    approver_ids: NotRequired[list[int] | None]
    # Files uploaded with `POST /company/v3/files` to attach, such as a sick note.
    file_ids: NotRequired[list[int] | None]
    # What kind of leave it is. `partial_day` takes hours off one worked day.
    leave_type: UserRequestsLeaveType
    # The days, up to two years apart and in any order. A `partial_day` takes exactly one.
    dates: list[str]
    # When the hours off begin, as a clock time `HH:MM:SS` read in `timezone`. For a `partial_day`
    # only.
    start: NotRequired[str | None]
    # When the hours off end, as a clock time `HH:MM:SS` read in `timezone`. For a `partial_day`
    # only.
    end: NotRequired[str | None]
    # The fixed offset `start` and `end` are read in, such as `+05:00`. For a `partial_day` only.
    timezone: NotRequired[str | None]

class Refusal(TypedDict):
    error: RefusalError

class RefusalError(TypedDict):
    code: str
    message: str
    request_id: str

class ValidationRefusal(TypedDict):
    error: ValidationRefusalError

class ValidationRefusalError(TypedDict):
    code: str
    message: str
    request_id: str
    errors: dict[str, list[str]]

class PageLinks(TypedDict):
    first: None
    last: None
    prev: str | None
    next: str | None

class PageMeta(TypedDict):
    path: NotRequired[str]
    per_page: int
    next_cursor: str | None
    prev_cursor: str | None

class EmployeeShort(TypedDict):
    id: int
    external_id: str | None
    code: str | None
    first_name: str
    middle_name: str | None
    last_name: str | None

class EmployeeIdentity(TypedDict):
    id: int
    external_id: str | None
    code: NotRequired[str | None]
    first_name: NotRequired[str]
    middle_name: NotRequired[str | None]
    last_name: NotRequired[str | None]

class UpsertOutcome(TypedDict):
    external_id: str | None
    id: int
    result: str

class DeleteOutcome(TypedDict):
    id: int
    result: str

class Employee(TypedDict):
    id: int
    external_id: str | None
    code: str | None
    first_name: str
    middle_name: str | None
    last_name: str | None
    email: str | None
    phone: str | None
    extra_phone: str | None
    role: str | None
    gender: str | None
    national_id: str | None
    tax_id: str | None
    insurance_id: str | None
    employment: str | None
    locale: str
    timezone: str | None
    date_birth: str | None
    date_hire: str | None
    date_leave: str | None
    photo: str | None
    created_at: str
    updated_at: str
    dismissed_at: str | None
    location: NotRequired[Location | None]
    locations: NotRequired[list[Location]]
    department: NotRequired[Department | None]
    position: NotRequired[Position | None]
    user_filters: NotRequired[list[UserFilter]]
    dismissal: NotRequired[DismissalReason | None]
    meta: NotRequired[EmployeeMeta | None]
    permission_template: NotRequired[PermissionTemplate | None]
    managed_locations: NotRequired[list[Location]]
    managed_departments: NotRequired[list[Department]]
    managed_user_filters: NotRequired[list[UserFilter]]

class Location(TypedDict):
    id: int
    external_id: str | None
    code: str | None
    title: str
    description: str | None
    latitude: float | None
    longitude: float | None
    radius: int
    created_at: str | None
    updated_at: str | None
    managers: NotRequired[list[EmployeeShort]]

class Department(TypedDict):
    id: int
    external_id: str | None
    title: str
    description: str | None
    created_at: str | None
    updated_at: str | None
    managers: NotRequired[list[EmployeeShort]]

class Position(TypedDict):
    id: int
    external_id: str | None
    title: str
    description: str | None
    created_at: str | None
    updated_at: str | None

class UserFilter(TypedDict):
    id: int
    external_id: str | None
    title: str
    description: str | None
    created_at: str
    updated_at: str
    managers: NotRequired[list[EmployeeShort]]

class DismissalReason(TypedDict):
    id: int
    title: str

class EmployeeMeta(TypedDict):
    birth_place: str | None
    marital_status: str | None
    religion: str | None
    blood_type: str | None
    children: int | None
    contact_name: str | None
    relationship: str | None
    phone: str | None
    domicile_address: str | None
    domicile_city: str | None
    domicile_province: str | None
    domicile_district: str | None
    domicile_postal_code: str | None
    document_address: str | None
    document_city: str | None
    document_province: str | None
    document_district: str | None
    document_postal_code: str | None
    education_level: str | None
    education_institution: str | None
    education_major: str | None
    graduation_year: int | None
    education_gpa: float | None
    full_name: str | None
    alias_name: str | None
    local_name: str | None
    nationality: str | None
    marriage_date: str | None
    retire_age: int | None
    retire_date: str | None
    ethnic_origin: str | None
    contract_number: str | None
    health_insurance_id: str | None
    gov_savings_id: str | None
    gov_savings_acc: str | None

class PermissionTemplate(TypedDict):
    id: int
    title: str
    description: str | None
    role: str | None
    is_default: bool
    created_at: str
    updated_at: str

class Attachment(TypedDict):
    id: int
    name: str
    description: str | None
    format: str
    url: str
    created_at: str

class EntityRef(TypedDict):
    id: int
    external_id: str | None
    title: str

class Document(TypedDict):
    id: int
    external_id: str | None
    user_id: int | None
    author_id: int | None
    party: str
    type: str
    name: str | None
    contract_number: str | None
    employment_type: str | None
    start_date: str | None
    end_date: str | None
    expiration_date: str | None
    parent_document_id: int | None
    signature: DocumentSignature
    revoked_at: str | None
    created_at: str
    updated_at: str | None
    attachments: NotRequired[list[Attachment]]
    signers: NotRequired[list[DocumentSigner]]
    labor_contract: NotRequired[LaborContract | None]

class DocumentSignature(TypedDict):
    state: str
    completed_at: str | None

class DocumentSigner(TypedDict):
    type: str
    status: str
    signed_at: str | None
    signed_via: str | None
    party_id: int
    party_type: str

class LaborContract(TypedDict):
    id: int
    external_contract_id: str
    iin: str
    contract_number: str | None
    contract_date: str | None
    begin_date: str | None
    end_date: str | None
    termination_date: str | None
    established_post: str | None
    has_contract_file: bool

class Task(TypedDict):
    id: int
    external_id: str | None
    title: str
    description: str | None
    status: str
    active: bool
    priority: int
    user_id: int | None
    author_id: int | None
    category_id: int | None
    location_id: int | None
    department_id: int | None
    position_id: int | None
    due_date: str | None
    time_start: str | None
    time_end: str | None
    timezone: str | None
    kpi_plan: float
    kpi_fact: float
    time_worked: int
    started_at: str | None
    finished_at: str | None
    created_at: str
    updated_at: str
    items: NotRequired[list[TaskItem]]
    managers: NotRequired[list[EmployeeShort]]
    user: NotRequired[EmployeeShort | None]
    author: NotRequired[EmployeeShort | None]

class TaskItem(TypedDict):
    id: int
    title: str
    order: int | None
    is_completed: bool

class Checklist(TypedDict):
    id: int
    external_id: str | None
    title: str
    description: str | None
    type: str
    status: str
    priority: str
    min_score: int | None
    score_percent: int
    template_id: int | None
    author_id: int | None
    locations: list[int]
    departments: list[int]
    positions: list[int]
    user_filters: list[int]
    date_start: str | None
    date_end: str | None
    time_start: str | None
    time_end: str | None
    timezone: str | None
    time_notify: str | None
    req_approve: bool
    req_notify: bool
    geofence: bool
    gallery: bool
    is_keep_status: bool
    time_worked: int
    started_at: str | None
    completed_at: str | None
    created_at: str
    updated_at: str
    items: NotRequired[list[ChecklistItem]]
    managers: NotRequired[list[ChecklistManager]]
    users: NotRequired[list[EmployeeShort]]
    issues: NotRequired[list[ChecklistIssue]]
    comments: NotRequired[list[ChecklistComment]]
    attachments: NotRequired[list[Attachment]]
    author: NotRequired[EmployeeShort | None]

class ChecklistItem(TypedDict):
    id: int
    section: str | None
    title: str
    type: str
    is_required: bool
    photos: int
    geofence: bool
    time_start: str | None
    time_end: str | None
    min_number: int | None
    max_number: int | None
    value: bool | int | str | None
    note: str | None
    score: int
    is_completed: bool
    completed_at: str | None
    user: EmployeeShort | None
    latitude: float | None
    longitude: float | None
    has_issue: bool
    issue: str | None
    attachments: list[Attachment]

class ChecklistManager(TypedDict):
    id: int
    external_id: str | None
    code: str | None
    first_name: str
    middle_name: str | None
    last_name: str | None
    status: str
    updated_at: str

class ChecklistIssue(TypedDict):
    id: int
    item_id: int
    stage: str
    severity: str
    description: str | None
    reporter_id: int | None
    assignee_id: int | None
    due_date: str | None
    resolved_note: str | None
    resolved_at: str | None
    resolved_by: int | None
    verified_at: str | None
    verified_by: int | None
    created_at: str

class ChecklistComment(TypedDict):
    id: int
    parent_id: int | None
    user: EmployeeShort | None
    text: str
    created_at: str

class Schedule(TypedDict):
    id: int
    type: str
    leave_type: str | None
    is_split: bool
    dates: list[str]
    timezone: str | None
    start: str | None
    end: str | None
    time_planned: int
    break_time: int
    grace_start: int
    grace_end: int
    boundary_start: int
    boundary_end: int
    location_id: int | None
    department_id: int | None
    position_id: int | None
    shifts: list[ScheduleShift]
    users: list[EmployeeRef]

class ScheduleShift(TypedDict):
    id: int
    start: str | None
    end: str | None
    time_planned: int
    location_id: int | None
    department_id: int | None
    position_id: int | None

class EmployeeRef(TypedDict):
    id: int
    external_id: str | None

class SingleAdjustment(TypedDict):
    id: int
    user: EmployeeRef
    type: str
    title: str | None
    amount: float | None
    date: str
    created_at: str

class PayslipLine(TypedDict):
    title: str
    type: str
    value: float
    pre_tax: bool
    comment: str | None

class WebhookEndpoint(TypedDict):
    id: int
    title: str | None
    url: str
    contact_email: str | None
    secret: str
    events: list[WebhooksEvent | str]
    auth: WebhookAuth
    active: bool
    health: WebhookHealth

class WebhookAuth(TypedDict):
    type: str
    username: str | None

class WebhookHealth(TypedDict):
    consecutive_failures: int
    last_success_at: str | None
    last_failure_at: str | None
    last_failure_status: int | None
    disabled_at: str | None
    disabled_reason: str | None

class WebhookDelivery(TypedDict):
    id: int
    webhook_id: int | None
    event: WebhooksEvent | str
    state: str
    attempts: int
    response_status: int | None
    failure_reason: str | None
    occurred_at: str
    next_attempt_at: str | None
    processed_at: str | None
    payload: NotRequired[dict[str, Any]]

class UserRequest(TypedDict):
    id: int
    type: str
    subtype: str | None
    status: str
    awaiting_signature: bool
    user_id: int | None
    author_id: int | None
    period: UserRequestPeriod
    comment: str | None
    amount: float | None
    currency: str | None
    created_at: str
    updated_at: str
    content: NotRequired[dict[str, Any]]
    user: NotRequired[EmployeeShort | None]
    author: NotRequired[EmployeeShort | None]
    approvers: NotRequired[list[UserRequestApprover]]

class UserRequestPeriod(TypedDict):
    date_start: str | None
    date_end: str | None

class UserRequestApprover(TypedDict):
    id: int
    external_id: str | None
    code: str | None
    first_name: str
    middle_name: str | None
    last_name: str | None
    status: str
    decided_at: str | None

class Company(TypedDict):
    id: int
    title: str

class AttendanceRecord(TypedDict):
    id: int
    user_id: int
    location_id: int | None
    datetime: str
    status: str
    source: str
    latitude: float | None
    longitude: float | None
    address: str | None
    comment: str | None
    created_at: str | None
    user: NotRequired[EmployeeShort | None]
    location: NotRequired[Location | None]
    attachments: NotRequired[list[Attachment]]

class AttendanceOutcome(TypedDict):
    user_id: int
    datetime: str
    status: str
    id: int
    result: str

class UploadedFile(TypedDict):
    id: int
    name: str
    format: str
    url: str
    created_at: str

class Payslip(TypedDict):
    id: int
    user: EmployeeRef
    author_id: int | None
    period: PayslipPeriod
    status: str
    currency: str | None
    take_home: float | None
    ctc: float | None
    salary: PayslipSalary
    additions: list[PayslipLine]
    deductions: list[PayslipLine]
    allowances: list[PayslipLine]
    loan_repaid: float
    updated_at: str | None

PayslipPeriod = TypedDict("PayslipPeriod", {"from": "str", "to": "str", "month": "str | None"})

class PayslipSalary(TypedDict):
    basic_rate: float | None
    basic_type: str | None
    work_days: int | None
    worked_days: int | None

class TimesheetDay(TypedDict):
    date: str
    user: EmployeeIdentity
    planned: TimesheetPlan | None
    actual: NotRequired[TimesheetActual]
    variance: NotRequired[TimesheetVariance]

class TimesheetPlan(TypedDict):
    schedule_id: int
    type: str
    leave_type: str | None
    is_split: bool
    timezone: str | None
    start: str | None
    end: str | None
    time_planned: int
    break_time: int
    grace_start: int
    grace_end: int
    shifts: list[TimesheetPlanShift]
    location_id: int | None
    department_id: int | None
    position_id: int | None
    location: NotRequired[EntityRef | None]
    department: NotRequired[EntityRef | None]
    position: NotRequired[EntityRef | None]

class TimesheetPlanShift(TypedDict):
    id: int
    code: str | None
    start: str | None
    end: str | None
    time_planned: int
    location_id: int | None
    department_id: int | None
    position_id: int | None
    location: NotRequired[EntityRef | None]
    department: NotRequired[EntityRef | None]
    position: NotRequired[EntityRef | None]

TimesheetActual = TypedDict("TimesheetActual", {"in": "str | None", "out": "str | None", "time_worked": "int", "time_break": "int", "time_worked_day_off": "int", "time_night": "int", "shifts": "list[TimesheetActualShift]"})

TimesheetActualShift = TypedDict("TimesheetActualShift", {"id": "int", "in": "str | None", "out": "str | None", "time_worked": "int"})

class TimesheetVariance(TypedDict):
    time_late: int
    time_early_left: int
    time_overworked: int
    time_underworked: int

class TimesheetPageMeta(TypedDict):
    users_per_page: int
    next_cursor: str | None
    prev_cursor: str | None

class AttendanceListResponse(TypedDict):
    data: list[AttendanceRecord]
    links: PageLinks
    meta: PageMeta

class AttendanceRecordResponse(TypedDict):
    data: list[AttendanceOutcome]

class AttendanceRecordBody(TypedDict):
    # The marks to record, up to 100 a call.
    attendance: list[AttendanceRecordAttendanceItem]

class AttendanceRecordAttendanceItem(TypedDict):
    # The employee this belongs to, by the id this API issued.
    user_id: int
    # Where the mark was made, by id.
    location_id: NotRequired[int | None]
    # The shift this mark belongs to, by id, where you know which one it is.
    shift_id: NotRequired[int | None]
    # What the mark is: coming in, going out, or going on a break.
    status: AttendanceStatus
    # When it happened, as `2026-08-01T09:00:00+05:00`. The offset is part of it rather than
    # optional. Not in the future, and at most 24 hours late.
    datetime: str
    # A note carried alongside, for people to read.
    comment: NotRequired[str | None]

class ChecklistsListResponse(TypedDict):
    data: list[Checklist]
    meta: PageMeta

class ChecklistsCreateResponse(TypedDict):
    data: list[UpsertOutcome]

class ChecklistsCreateBody(TypedDict):
    # The checklists to create, up to 100 a call and 2,000 items across them.
    checklists: list[ChecklistsCreateChecklist]

class ChecklistsCreateChecklist(TypedDict):
    # Your own key for this checklist. A key already on file answers `exists` and nothing is
    # applied.
    external_id: str
    # The name this is shown under.
    title: str
    # Free text about this row, for people rather than for your code.
    description: NotRequired[str | None]
    # On a checklist, `default` or `audit`. On an item, the answer it takes: `checkbox` or `boolean`
    # a boolean, `option` one of `bad`, `normal` or `good`, `number` an integer, `comment` free
    # text.
    type: ChecklistsType
    priority: ChecklistsPriority
    # The UTC offset the clock times beside it are read in — `Z`, or `+05:00`. An offset rather than
    # a zone name, so the day is fixed to a moment rather than to a rule that may be changed later.
    timezone: str
    # The day it opens, `YYYY-MM-DD`: today in `timezone` for a new key.
    date_start: str
    # The last day it may be filled in, `YYYY-MM-DD`: on or after `date_start`, at most 30 days past
    # it.
    date_end: str
    # When in the day it starts, as a clock time `HH:MM:SS`.
    time_start: NotRequired[str | None]
    # When in the day it ends, as a clock time `HH:MM:SS`.
    time_end: NotRequired[str | None]
    # When today the "new checklist" push goes out, `HH:MM:SS` in `timezone`.
    time_notify: NotRequired[str | None]
    req_approve: NotRequired[bool]
    req_notify: NotRequired[bool]
    geofence: NotRequired[bool]
    gallery: NotRequired[bool]
    # Keeps the status when the time runs out: an untouched checklist stays `created` rather than
    # turning `pastdue`, and a started one stays `started` rather than being handed in by itself.
    is_keep_status: NotRequired[bool]
    # The pass mark for `score_percent`. A handed-in checklist below `min_score`, or with any item
    # left unticked, is `incompleted`; an open required item refuses the hand-in. With `req_approve`
    # it goes to `pending`, and the same rule settles it once approved.
    min_score: NotRequired[int | None]
    # Who it is filed under, by id; the author can fill it in too. Without it the checklist has no
    # author, and the checklists report names the calling key instead.
    author_id: NotRequired[int | None]
    # Aimed at people at these locations, by id. Left out or empty: every location. Your company's
    # own locations only: one shared from a parent company, which `GET /company/v3/locations` also
    # lists, is a `422`.
    locations: NotRequired[list[int] | None]
    # Aimed at people in these departments, by id. Left out or empty: every department.
    departments: NotRequired[list[int] | None]
    # Aimed at people in these positions, by id. Left out or empty: every position.
    positions: NotRequired[list[int] | None]
    # Aimed at people in these user filters, by id. Left out or empty: every user filter. It narrows
    # who sees the checklist but lets nobody fill it in.
    user_filters: NotRequired[list[int] | None]
    # People the checklist is assigned to by name, by id, on top of the audience.
    users: NotRequired[list[int] | None]
    # Who approves or is notified, by id. Required with `req_approve` or `req_notify`.
    managers: NotRequired[list[int] | None]
    # The questions, in the order given.
    items: list[ChecklistsCreateChecklistItem]

class ChecklistsCreateChecklistItem(TypedDict):
    # The heading the item sits under. Items naming the same section share it; an item without one
    # sits under an unnamed one.
    section: NotRequired[str | None]
    # The name this is shown under.
    title: str
    # On a checklist, `default` or `audit`. On an item, the answer it takes: `checkbox` or `boolean`
    # a boolean, `option` one of `bad`, `normal` or `good`, `number` an integer, `comment` free
    # text.
    type: ChecklistsItemType
    is_required: bool
    photos: int
    geofence: bool
    # When in the day it starts, as a clock time `HH:MM:SS`.
    time_start: NotRequired[str | None]
    # When in the day it ends, as a clock time `HH:MM:SS`.
    time_end: NotRequired[str | None]
    # What the item weighs in `score_percent`.
    score: NotRequired[int | None]
    min_number: NotRequired[int | None]
    max_number: NotRequired[int | None]

class ChecklistsGetResponse(TypedDict):
    data: Checklist

class ChecklistsDeleteResponse(TypedDict):
    data: DeleteOutcome

class DepartmentsListResponse(TypedDict):
    data: list[Department]
    links: PageLinks
    meta: PageMeta

class DepartmentsUpsertResponse(TypedDict):
    data: list[UpsertOutcome]

class DepartmentsUpsertBody(TypedDict):
    # The rows to write. Each carries your own `external_id`, and a row already stored under that
    # key is updated rather than added.
    items: list[DepartmentsUpsertItem]

class DepartmentsUpsertItem(TypedDict):
    # Your own key for this row. Send it on every write and the next one updates rather than
    # duplicates.
    external_id: str
    # The name this is shown under.
    title: str
    # Free text about this row, for people rather than for your code.
    description: NotRequired[str | None]

class DepartmentsGetResponse(TypedDict):
    data: Department

class DepartmentsDeleteResponse(TypedDict):
    data: DeleteOutcome

class DocumentsListResponse(TypedDict):
    data: list[Document]
    links: PageLinks
    meta: PageMeta

class DocumentsUpsertResponse(TypedDict):
    data: list[UpsertOutcome]

class DocumentsUpsertBody(TypedDict):
    # The documents to write, up to 100 a call.
    documents: list[DocumentsUpsertDocument]

class DocumentsUpsertDocument(TypedDict):
    # Your own key for this row. Send it on every write and the next one updates rather than
    # duplicates.
    external_id: str
    # Which kind of document this is.
    type: DocumentsType
    # The employee this belongs to, by the id this API issued.
    user_id: int
    # What to call this document.
    name: NotRequired[str | None]
    # The number written on the contract.
    contract_number: NotRequired[str | None]
    # The terms the contract is on.
    employment_type: NotRequired[DocumentsEmploymentType | None]
    # The day it begins, `YYYY-MM-DD`.
    start_date: NotRequired[str | None]
    # The day it ends, `YYYY-MM-DD`.
    end_date: NotRequired[str | None]
    # The day it stops being valid, `YYYY-MM-DD`.
    expiration_date: NotRequired[str | None]
    # The document this one hangs under, by your key for that one.
    parent_external_id: NotRequired[str | None]
    # The stored file this points at, from `POST /files`. Upload the bytes first and name the id it
    # answered with.
    file_id: NotRequired[int | None]

class DocumentsGetResponse(TypedDict):
    data: Document

class DocumentsDeleteResponse(TypedDict):
    data: DeleteOutcome

class FilesUploadResponse(TypedDict):
    data: UploadedFile

class LocationsListResponse(TypedDict):
    data: list[Location]
    links: PageLinks
    meta: PageMeta

class LocationsUpsertResponse(TypedDict):
    data: list[UpsertOutcome]

class LocationsUpsertBody(TypedDict):
    # The rows to write. Each carries your own `external_id`, and a row already stored under that
    # key is updated rather than added.
    items: list[LocationsUpsertItem]

class LocationsUpsertItem(TypedDict):
    # Your own key for this row. Send it on every write and the next one updates rather than
    # duplicates.
    external_id: str
    # The name this is shown under.
    title: str
    # Free text about this row, for people rather than for your code.
    description: NotRequired[str | None]
    # A short code people read, yours to choose. The listing beside this write can filter on it.
    code: NotRequired[str | None]
    # Where the location is. A mobile clock-in is checked against this and `radius`.
    latitude: NotRequired[float | None]
    # Where the location is. A mobile clock-in is checked against this and `radius`.
    longitude: NotRequired[float | None]
    # How far from those coordinates a mobile clock-in still counts, in metres. A location written
    # without one gets 100.
    radius: NotRequired[int]

class LocationsGetResponse(TypedDict):
    data: Location

class LocationsDeleteResponse(TypedDict):
    data: DeleteOutcome

class MeResponse(TypedDict):
    data: Company

class PayrollPayslipsListResponse(TypedDict):
    data: list[Payslip]
    meta: PageMeta

class PayrollSingleAdjustmentsListResponse(TypedDict):
    data: list[SingleAdjustment]
    links: PageLinks
    meta: PageMeta

class PayrollSingleAdjustmentsCreateResponse(TypedDict):
    data: list[SingleAdjustment]

class PayrollSingleAdjustmentsCreateBody(TypedDict):
    # The adjustments to file, up to 100 a call.
    adjustments: list[PayrollSingleAdjustmentsCreateAdjustment]

class PayrollSingleAdjustmentsCreateAdjustment(TypedDict):
    # The employee this belongs to, by the id this API issued.
    user_id: int
    # What the amount does: an addition or a deduction, before or after tax, a service charge, a
    # one-off loan, or a withholding from the take-home pay that leaves the company's cost as it is.
    type: PayrollSingleAdjustmentsType
    # How much, never negative — `type` says which way it goes. At most two decimal places.
    amount: float
    # The day it is dated, `YYYY-MM-DD`. The payslip whose period holds this day takes it in.
    date: str
    # The name this is shown under.
    title: NotRequired[str | None]

class PayrollSingleAdjustmentsDeleteResponse(TypedDict):
    data: DeleteOutcome

class PermissionTemplatesListResponse(TypedDict):
    data: list[PermissionTemplate]
    links: PageLinks
    meta: PageMeta

class PermissionTemplatesGetResponse(TypedDict):
    data: PermissionTemplate

class PositionsListResponse(TypedDict):
    data: list[Position]
    links: PageLinks
    meta: PageMeta

class PositionsUpsertResponse(TypedDict):
    data: list[UpsertOutcome]

class PositionsUpsertBody(TypedDict):
    # The rows to write. Each carries your own `external_id`, and a row already stored under that
    # key is updated rather than added.
    items: list[PositionsUpsertItem]

class PositionsUpsertItem(TypedDict):
    # Your own key for this row. Send it on every write and the next one updates rather than
    # duplicates.
    external_id: str
    # The name this is shown under.
    title: str
    # Free text about this row, for people rather than for your code.
    description: NotRequired[str | None]

class PositionsGetResponse(TypedDict):
    data: Position

class PositionsDeleteResponse(TypedDict):
    data: DeleteOutcome

class SchedulesCreateResponse(TypedDict):
    data: list[Schedule]

class SchedulesCreateBody(TypedDict):
    # The days to write, up to 25 a call. Each is one of three shapes, and `type` says which.
    schedules: list[WorkSchedule | FreeSchedule | LeaveSchedule]

class SchedulesGetResponse(TypedDict):
    data: Schedule

class SchedulesDeleteResponse(TypedDict):
    data: DeleteOutcome

class TasksListResponse(TypedDict):
    data: list[Task]
    meta: PageMeta

class TasksUpsertResponse(TypedDict):
    data: list[UpsertOutcome]

class TasksUpsertBody(TypedDict):
    # The tasks to write, up to 100 a call.
    tasks: list[TasksUpsertTask]

class TasksUpsertTask(TypedDict):
    # Your own key for this row. Send it on every write and the next one updates rather than
    # duplicates.
    external_id: str
    # The name this is shown under.
    title: str
    # Free text about this row, for people rather than for your code.
    description: NotRequired[str | None]
    # The employee this belongs to, by the id this API issued.
    user_id: int
    # The category it belongs to, by id.
    category_id: NotRequired[int | None]
    # The location this is filed against, by id. Null clears it.
    location_id: NotRequired[int | None]
    # The department this is filed against, by id. Null clears it.
    department_id: NotRequired[int | None]
    # The position this is filed against, by id. Null clears it.
    position_id: NotRequired[int | None]
    # The day it is due, `YYYY-MM-DD`.
    due_date: NotRequired[str | None]
    # When in the day it starts, as a clock time `HH:MM:SS`.
    time_start: NotRequired[str | None]
    # When in the day it ends, as a clock time `HH:MM:SS`.
    time_end: NotRequired[str | None]
    # The UTC offset the clock times beside it are read in — `Z`, or `+05:00`. An offset rather than
    # a zone name, so the day is fixed to a moment rather than to a rule that may be changed later.
    timezone: NotRequired[str | None]
    # Whether the task is flagged as a priority: `1` if it is, `0` if not.
    priority: NotRequired[TasksPriority]
    # Whether the task is active.
    active: NotRequired[bool]
    # The planned figure this task is measured against.
    kpi_plan: NotRequired[float | None]
    # Who may decide on this task, by id. Up to ten.
    managers: NotRequired[list[int] | None]
    # The checklist inside this task, in the order given.
    items: NotRequired[list[TasksUpsertTaskItem] | None]

class TasksUpsertTaskItem(TypedDict):
    # The name this is shown under.
    title: str
    # Where this item sits in the checklist, counting from zero.
    order: NotRequired[int | None]

class TasksGetResponse(TypedDict):
    data: Task

class TasksDeleteResponse(TypedDict):
    data: DeleteOutcome

class TimesheetsListResponse(TypedDict):
    data: list[TimesheetDay]
    meta: TimesheetPageMeta

class UserFiltersListResponse(TypedDict):
    data: list[UserFilter]
    links: PageLinks
    meta: PageMeta

class UserFiltersUpsertResponse(TypedDict):
    data: list[UpsertOutcome]

class UserFiltersUpsertBody(TypedDict):
    # The rows to write. Each carries your own `external_id`, and a row already stored under that
    # key is updated rather than added.
    items: list[UserFiltersUpsertItem]

class UserFiltersUpsertItem(TypedDict):
    # Your own key for this row. Send it on every write and the next one updates rather than
    # duplicates.
    external_id: str
    # The name this is shown under.
    title: str
    # Free text about this row, for people rather than for your code.
    description: NotRequired[str | None]

class UserFiltersGetResponse(TypedDict):
    data: UserFilter

class UserFiltersDeleteResponse(TypedDict):
    data: DeleteOutcome

class UserRequestsListResponse(TypedDict):
    data: list[UserRequest]
    links: PageLinks
    meta: PageMeta

class UserRequestsCreateResponse(TypedDict):
    data: UserRequest

class UserRequestsGetResponse(TypedDict):
    data: UserRequest

class UserRequestsApproveResponse(TypedDict):
    data: UserRequest

class UserRequestsApproveBody(TypedDict):
    # The approver the request waits on, by id. The key decides as them.
    approver_id: int
    # Their words with the decision, posted in the request's discussion as theirs.
    comment: NotRequired[str | None]

class UserRequestsCancelResponse(TypedDict):
    data: UserRequest

class UserRequestsCancelBody(TypedDict):
    # Why, posted in the request's discussion as the employee's.
    comment: NotRequired[str | None]

class UserRequestsRejectResponse(TypedDict):
    data: UserRequest

class UserRequestsRejectBody(TypedDict):
    # The approver the request waits on, by id. The key decides as them.
    approver_id: int
    # Their reason, posted in the request's discussion as theirs.
    comment: NotRequired[str | None]

class UsersListResponse(TypedDict):
    data: list[Employee]
    links: PageLinks
    meta: PageMeta

class UsersDismissResponse(TypedDict):
    data: list[UpsertOutcome]

class UsersDismissBody(TypedDict):
    # The people to dismiss, up to 100 a call.
    users: list[UsersDismissUser]

class UsersDismissUser(TypedDict):
    # Who to dismiss, by your key for them. This or `id`, exactly one per item.
    external_id: NotRequired[str]
    # Who to dismiss, by the id this API issued. This or `external_id`, exactly one per item.
    id: NotRequired[int]

class UsersUpsertResponse(TypedDict):
    data: list[UpsertOutcome]

class UsersUpsertBody(TypedDict):
    # The people to write, up to 100 a call.
    users: list[UsersUpsertUser]

class UsersUpsertUser(TypedDict):
    # Who to update, by the id this API issued. Names somebody already here and never creates.
    id: NotRequired[int | None]
    # Your own key for the person. Without `id`, whoever holds it is updated, or someone new created
    # under it; beside `id`, it is given to that person, and null takes theirs off.
    external_id: NotRequired[str | None]
    # Given name. Required on an item that may create someone: every item without `id`.
    first_name: NotRequired[str]
    # Middle name, where the place they live uses one.
    middle_name: NotRequired[str | None]
    # Family name.
    last_name: NotRequired[str | None]
    # A short code people read, yours to choose. The listing beside this write can filter on it.
    code: NotRequired[str | None]
    # Their email address.
    email: NotRequired[str | None]
    # Their phone number.
    phone: NotRequired[str | None]
    # A second phone number.
    extra_phone: NotRequired[str | None]
    # Whether the person administers the company or is an employee in it; someone new is an employee
    # unless this says otherwise. A role other than the one held, or a new admin, needs
    # `access:write`, and resets their abilities to the role's own, taking any permission template
    # off.
    role: NotRequired[UsersRole]
    # Their gender, as the personnel file records it.
    gender: NotRequired[UsersGender | None]
    # Which language the application speaks to them in.
    locale: NotRequired[UsersLocale | None]
    # The zone they work in, as a name — `Asia/Almaty`. A name rather than an offset, unlike a
    # schedule or a task, because a person's zone follows the rules of the place they are in.
    timezone: NotRequired[str | None]
    # The day they started, `YYYY-MM-DD`.
    date_hire: NotRequired[str | None]
    # The day they leave or left, `YYYY-MM-DD`. Filled in for you on a dismissal that does not carry
    # one. The night after it passes they are dismissed, so giving an admin a new one needs
    # `access:write`.
    date_leave: NotRequired[str | None]
    # Their date of birth, `YYYY-MM-DD`.
    date_birth: NotRequired[str | None]
    # Their national identifier.
    national_id: NotRequired[str | None]
    # Their tax identifier.
    tax_id: NotRequired[str | None]
    # Their insurance identifier.
    insurance_id: NotRequired[str | None]
    # The terms they are employed on.
    employment: NotRequired[UsersEmployment | None]
    # Free text about what this person is responsible for.
    responsibility: NotRequired[str | None]
    # The location they are filed under, by id. Required on an item that may create someone —
    # everybody belongs somewhere. An admin manages the location they are moved to, so moving one
    # needs `access:write`.
    location_id: NotRequired[int]
    # Every other location they may work at, by id, beside the one they are filed under.
    locations: NotRequired[list[int] | None]
    # The department this is filed against, by id. Null clears it.
    department_id: NotRequired[int | None]
    # The position this is filed against, by id. Null clears it.
    position_id: NotRequired[int | None]
    # The groupings they belong to, by id.
    user_filters: NotRequired[list[int] | None]
    # The permission template to give them, by id from `GET /permission-templates`. It sets their
    # role too, so a `role` beside it must match. Null takes their template off, leaving the role's
    # own abilities. Needs `access:write`.
    permission_template_id: NotRequired[int | None]
    # The locations they manage, by id, replacing those they do; null or an empty list clears them.
    # Their own location is always among them. Admins only; needs `access:write`.
    managed_locations: NotRequired[list[int] | None]
    # The departments they manage, by id, replacing those they do; null or an empty list clears
    # them. Admins only; needs `access:write`.
    managed_departments: NotRequired[list[int] | None]
    # The groupings whose members they manage, by id, replacing those they do; null or an empty list
    # clears them. Admins only; needs `access:write`.
    managed_user_filters: NotRequired[list[int] | None]

class UsersGetResponse(TypedDict):
    data: Employee

class WebhooksListResponse(TypedDict):
    data: list[WebhookEndpoint]
    links: PageLinks
    meta: PageMeta

class WebhooksCreateResponse(TypedDict):
    data: WebhookEndpoint

class WebhooksCreateBody(TypedDict):
    # What to call this endpoint, so a list of them reads.
    title: NotRequired[str | None]
    # Where deliveries are posted. `http` or `https`.
    url: str
    # An address to reach you about this endpoint.
    contact_email: NotRequired[str | None]
    # Which events this endpoint receives. At least one, and no repeats.
    events: list[WebhooksEvent | str]
    # Send deliveries with HTTP basic authentication. Not alongside `auth_token`.
    auth_basic: NotRequired[WebhooksCreateAuthBasic | None]
    # Send deliveries carrying this bearer token. Not alongside `auth_basic`.
    auth_token: NotRequired[str | None]
    # Whether the endpoint receives deliveries. False stops them without deleting it.
    active: bool

class WebhooksCreateAuthBasic(TypedDict):
    # The user for `auth_basic`.
    username: NotRequired[str]
    # The password for `auth_basic`.
    password: NotRequired[str]

class WebhooksDeliveriesListResponse(TypedDict):
    data: list[WebhookDelivery]
    links: PageLinks
    meta: PageMeta

class WebhooksDeliveriesGetResponse(TypedDict):
    data: WebhookDelivery

class WebhooksDeliveriesRedeliverResponse(TypedDict):
    data: DeleteOutcome

class WebhooksEventsListResponse(TypedDict):
    data: list[WebhooksEvent | str]

class WebhooksGetResponse(TypedDict):
    data: WebhookEndpoint

class WebhooksUpdateResponse(TypedDict):
    data: WebhookEndpoint

class WebhooksUpdateBody(TypedDict):
    # What to call this endpoint, so a list of them reads.
    title: NotRequired[str | None]
    # Where deliveries are posted. `http` or `https`.
    url: str
    # An address to reach you about this endpoint.
    contact_email: NotRequired[str | None]
    # Which events this endpoint receives. At least one, and no repeats.
    events: list[WebhooksEvent | str]
    # Send deliveries with HTTP basic authentication. Not alongside `auth_token`.
    auth_basic: NotRequired[WebhooksUpdateAuthBasic | None]
    # Send deliveries carrying this bearer token. Not alongside `auth_basic`.
    auth_token: NotRequired[str | None]
    # Whether the endpoint receives deliveries. False stops them without deleting it.
    active: bool

class WebhooksUpdateAuthBasic(TypedDict):
    # The user for `auth_basic`.
    username: NotRequired[str]
    # The password for `auth_basic`.
    password: NotRequired[str]

class WebhooksDeleteResponse(TypedDict):
    data: DeleteOutcome

class WebhooksRotateSecretResponse(TypedDict):
    data: WebhookEndpoint

@deprecated("Use AttendanceRecord.")
class AttendanceListRow(AttendanceRecord):
    pass

@deprecated("Use AttendanceOutcome.")
class AttendanceRecordRow(AttendanceOutcome):
    pass

@deprecated("Use DismissalReason.")
class EmployeeDismissal(DismissalReason):
    pass

@deprecated("Use UploadedFile.")
class FilesUploadData(UploadedFile):
    pass

@deprecated("Use Company.")
class MeData(Company):
    pass

@deprecated("Use Payslip.")
class PayrollPayslipsListRow(Payslip):
    pass

@deprecated("Use PayslipPeriod.")
class PayrollPayslipsListRowPeriod(PayslipPeriod):
    pass

@deprecated("Use PayslipSalary.")
class PayrollPayslipsListRowSalary(PayslipSalary):
    pass

@deprecated("Use EmployeeRef.")
class PayrollPayslipsListRowUser(EmployeeRef):
    pass

@deprecated("Use EmployeeRef.")
class ScheduleUser(EmployeeRef):
    pass

@deprecated("Use EmployeeRef.")
class SingleAdjustmentUser(EmployeeRef):
    pass

@deprecated("Use TimesheetPageMeta.")
class TimesheetsListMeta(TimesheetPageMeta):
    pass

@deprecated("Use TimesheetDay.")
class TimesheetsListRow(TimesheetDay):
    pass

@deprecated("Use TimesheetActual.")
class TimesheetsListRowActual(TimesheetActual):
    pass

@deprecated("Use TimesheetActualShift.")
class TimesheetsListRowActualShift(TimesheetActualShift):
    pass

@deprecated("Use TimesheetPlan.")
class TimesheetsListRowPlanned(TimesheetPlan):
    pass

@deprecated("Use TimesheetPlanShift.")
class TimesheetsListRowPlannedShift(TimesheetPlanShift):
    pass

@deprecated("Use TimesheetVariance.")
class TimesheetsListRowVariance(TimesheetVariance):
    pass

# Deprecated: use dict[str, Any].
UserRequestContent = dict[str, Any]

# Deprecated: use dict[str, Any].
UserRequestContentClockin = dict[str, Any]

# Deprecated: use dict[str, Any].
WebhookDeliveryPayload = dict[str, Any]

@deprecated("Use WebhookAuth.")
class WebhookEndpointAuth(WebhookAuth):
    pass
