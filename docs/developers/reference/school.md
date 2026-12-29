# Marks, timetable, homework

Generated from release 1.20.1. Base URL: `https://api.ihsu.uz`.

Send `Authorization: Bearer <TOKEN>`. `GET` needs `me:read`. Every other method needs `me:write`. Some routes also need a role, for example student.

## GET /v1/me/academic/control-periods { #get_v1_me_academic_control_periods }

List Control Periods.

| Parameter | In | Type | Required |
|---|---|---|---|
| `from` | query | string (date) or null | no |
| `to` | query | string (date) or null | no |

Response `200`: [ControlPeriodListResponse](#controlperiodlistresponse)

## GET /v1/me/alerts { #get_v1_me_alerts }

Get Alerts.

Response `200`: list of [AlertResponse](#alertresponse)

## GET /v1/me/assessments { #get_v1_me_assessments }

List Assessments.

| Parameter | In | Type | Required |
|---|---|---|---|
| `from` | query | string (date) or null | no |
| `to` | query | string (date) or null | no |
| `subject_id` | query | string (uuid) or null | no |

Response `200`: [AssessmentListResponse](#assessmentlistresponse)

## POST /v1/me/assessments { #post_v1_me_assessments }

Propose Assessment.

Body (`application/json`): [ProposalBody](#proposalbody)

Response `201`: [AssessmentItem](#assessmentitem)

## GET /v1/me/attendance { #get_v1_me_attendance }

Get Attendance.

| Parameter | In | Type | Required |
|---|---|---|---|
| `from` | query | string (date) or null | no |
| `to` | query | string (date) or null | no |

Response `200`: [StudentAttendanceResponse](#studentattendanceresponse)

## GET /v1/me/curriculum { #get_v1_me_curriculum }

Get Curriculum.

Response `200`: [CurriculumResponse](#curriculumresponse) or null

## GET /v1/me/emis/rating-book { #get_v1_me_emis_rating_book }

Get Rating Book.

Response `200`: [RatingBookResponse](#ratingbookresponse)

## GET /v1/me/excuse-templates { #get_v1_me_excuse_templates }

List Templates.

Response `200`: [ExcuseTemplateListOut](#excusetemplatelistout)

## GET /v1/me/excuses { #get_v1_me_excuses }

List Mine.

| Parameter | In | Type | Required |
|---|---|---|---|
| `status` | query | `pending`, `approved`, `rejected`, `cancelled` or null | no |
| `cursor` | query | string, max length 200 or null | no |

Response `200`: [ExcuseListOut](#excuselistout)

## POST /v1/me/excuses { #post_v1_me_excuses }

Request Excuse.

Body (`application/json`): [ExcuseRequestIn](#excuserequestin)

Response `201`: [ExcuseOut](#excuseout)

## GET /v1/me/excuses/{excuse_id} { #get_v1_me_excuses_excuse_id }

Get Mine.

| Parameter | In | Type | Required |
|---|---|---|---|
| `excuse_id` | path | string (uuid) | yes |

Response `200`: [ExcuseOut](#excuseout)

## POST /v1/me/excuses/{excuse_id}/cancel { #post_v1_me_excuses_excuse_id_cancel }

Cancel.

| Parameter | In | Type | Required |
|---|---|---|---|
| `excuse_id` | path | string (uuid) | yes |

Response `200`: [ExcuseOut](#excuseout)

## POST /v1/me/excuses/{excuse_id}/messages { #post_v1_me_excuses_excuse_id_messages }

Post Message.

| Parameter | In | Type | Required |
|---|---|---|---|
| `excuse_id` | path | string (uuid) | yes |

Body (`application/json`): [ExcuseMessageIn](#excusemessagein)

Response `201`: [ExcuseOut](#excuseout)

## GET /v1/me/grades { #get_v1_me_grades }

Get Grades.

| Parameter | In | Type | Required |
|---|---|---|---|
| `semester` | query | integer, min 1, max 4 or null | no |

Response `200`: [SemesterGradesResponse](#semestergradesresponse)

## GET /v1/me/grades/day { #get_v1_me_grades_day }

Get Day Grades.

| Parameter | In | Type | Required |
|---|---|---|---|
| `date` | query | string (date) | yes |

Response `200`: [DayGradesResponse](#daygradesresponse)

## GET /v1/me/group/rankings { #get_v1_me_group_rankings }

Get My Group Rankings.

| Parameter | In | Type | Required |
|---|---|---|---|
| `scope` | query | `course`, `lyceum` | no |
| `metric` | query | `gpa`, `attendance` | no |

Response `200`: [GroupRankingsResponse](#grouprankingsresponse)

## GET /v1/me/homework { #get_v1_me_homework }

List Homework.

| Parameter | In | Type | Required |
|---|---|---|---|
| `status` | query | `overdue`, `upcoming`, `later`, `done` | no |
| `subject_id` | query | string (uuid) or null | no |
| `from` | query | string (date) or null | no |
| `to` | query | string (date) or null | no |

Response `200`: list of [ClassworkHomeworkItemResponse](#classworkhomeworkitemresponse)

## PUT /v1/me/homework/{lesson_id}/done { #put_v1_me_homework_lesson_id_done }

Set Homework Done.

| Parameter | In | Type | Required |
|---|---|---|---|
| `lesson_id` | path | string (uuid) | yes |

Body (`application/json`): [HomeworkDoneBody](#homeworkdonebody)

Response `200`: [ClassworkHomeworkItemResponse](#classworkhomeworkitemresponse)

## PUT /v1/me/homework/{lesson_id}/note { #put_v1_me_homework_lesson_id_note }

Set Homework Note.

| Parameter | In | Type | Required |
|---|---|---|---|
| `lesson_id` | path | string (uuid) | yes |

Body (`application/json`): [HomeworkNoteBody](#homeworknotebody)

Response `200`: [ClassworkHomeworkItemResponse](#classworkhomeworkitemresponse)

## DELETE /v1/me/homework/{lesson_id}/submission { #delete_v1_me_homework_lesson_id_submission }

Withdraw Homework Submission.

| Parameter | In | Type | Required |
|---|---|---|---|
| `lesson_id` | path | string (uuid) | yes |

Response `204`: no body.

## GET /v1/me/homework/{lesson_id}/submission { #get_v1_me_homework_lesson_id_submission }

Get Homework Submission.

| Parameter | In | Type | Required |
|---|---|---|---|
| `lesson_id` | path | string (uuid) | yes |

Response `200`: [HomeworkSubmissionResponse](#homeworksubmissionresponse)

## PUT /v1/me/homework/{lesson_id}/submission { #put_v1_me_homework_lesson_id_submission }

Submit Homework.

| Parameter | In | Type | Required |
|---|---|---|---|
| `lesson_id` | path | string (uuid) | yes |

Body (`application/json`): [HomeworkSubmissionBody](#homeworksubmissionbody)

Response `200`: [HomeworkSubmissionResponse](#homeworksubmissionresponse)

## GET /v1/me/honours { #get_v1_me_honours }

Get Honours.

Response `200`: [HonoursResponse](#honoursresponse)

## GET /v1/me/lesson-results { #get_v1_me_lesson_results }

List Lesson Results.

| Parameter | In | Type | Required |
|---|---|---|---|
| `from` | query | string (date) | yes |
| `to` | query | string (date) | yes |

Response `200`: list of [LessonResultRow](#lessonresultrow)

## GET /v1/me/lessons/{id} { #get_v1_me_lessons_id }

Get Lesson.

| Parameter | In | Type | Required |
|---|---|---|---|
| `id` | path | string (uuid) | yes |

Response `200`: [StudentLessonResponse](#studentlessonresponse)

## GET /v1/me/record-book { #get_v1_me_record_book }

Get Record Book.

Response `200`: [RecordBookResponse](#recordbookresponse)

## GET /v1/me/subjects { #get_v1_me_subjects }

List Subjects.

| Parameter | In | Type | Required |
|---|---|---|---|
| `semester` | query | integer, min 1, max 4 or null | no |

Response `200`: list of [SubjectCardResponse](#subjectcardresponse)

## GET /v1/me/subjects/{subject_id} { #get_v1_me_subjects_subject_id }

Get Subject.

| Parameter | In | Type | Required |
|---|---|---|---|
| `subject_id` | path | string (uuid) | yes |
| `semester` | query | integer, min 1, max 4 or null | no |

Response `200`: [SubjectDetailResponse](#subjectdetailresponse)

## GET /v1/me/subjects/{subject_id}/lessons { #get_v1_me_subjects_subject_id_lessons }

List Subject Lessons.

| Parameter | In | Type | Required |
|---|---|---|---|
| `subject_id` | path | string (uuid) | yes |
| `around` | query | `now` | no |
| `semester` | query | integer, min 1, max 4 or null | no |
| `past_limit` | query | integer, min 1, max 100 | no |
| `past_offset` | query | integer, min 0 | no |
| `upcoming_days` | query | integer, min 0, max 60 | no |

Response `200`: [SubjectLessonListResponse](#subjectlessonlistresponse)

## GET /v1/me/subjects/{subject_id}/planner { #get_v1_me_subjects_subject_id_planner }

Get Planner.

| Parameter | In | Type | Required |
|---|---|---|---|
| `subject_id` | path | string (uuid) | yes |
| `semester` | query | integer, min 1, max 4 or null | no |
| `what_if` | query | list of string or null | no |

Response `200`: [SubjectPlannerResponse](#subjectplannerresponse)

## GET /v1/me/sync { #get_v1_me_sync }

Get Sync.

Response `200`: [SyncStatusResponse](#syncstatusresponse) or null

## POST /v1/me/sync { #post_v1_me_sync }

Post Sync.

Response `202`: [SyncStatusResponse](#syncstatusresponse)

## GET /v1/me/teachers { #get_v1_me_teachers }

Get My Teachers.

Response `200`: list of [MyTeacherResponse](#myteacherresponse)

## GET /v1/me/teachers/{teacher_id} { #get_v1_me_teachers_teacher_id }

Get My Teacher.

| Parameter | In | Type | Required |
|---|---|---|---|
| `teacher_id` | path | string (uuid) | yes |

Response `200`: [MyTeacherResponse](#myteacherresponse)

## GET /v1/me/teachers/{teacher_id}/timetable { #get_v1_me_teachers_teacher_id_timetable }

Get My Teacher Timetable.

| Parameter | In | Type | Required |
|---|---|---|---|
| `teacher_id` | path | string (uuid) | yes |
| `from` | query | string (date) or null | no |
| `to` | query | string (date) or null | no |

Response `200`: list of [TeacherSlotResponse](#teacherslotresponse)

## GET /v1/me/timetable { #get_v1_me_timetable }

Get Timetable.

| Parameter | In | Type | Required |
|---|---|---|---|
| `from` | query | string (date) or null | no |
| `to` | query | string (date) or null | no |

Response `200`: list of [StudentLessonItemResponse](#studentlessonitemresponse)

## GET /v1/me/timetable/day-blocks { #get_v1_me_timetable_day_blocks }

Get Day Blocks.

| Parameter | In | Type | Required |
|---|---|---|---|
| `from` | query | string (date) or null | no |
| `to` | query | string (date) or null | no |

Response `200`: list of [DayBlockOccurrenceResponse](#dayblockoccurrenceresponse)

## GET /v1/me/today { #get_v1_me_today }

Get Today.

Response `200`: [StudentTodayResponse](#studenttodayresponse)

## GET /v1/me/work-offs { #get_v1_me_work_offs }

List My Work Offs.

| Parameter | In | Type | Required |
|---|---|---|---|
| `status` | query | `open`, `all` | no |

Response `200`: list of [MyWorkOffResponse](#myworkoffresponse)

---

## Objects

### AbsenceDayResponse { #absencedayresponse }

| Field | Type | Required |
|---|---|---|
| `absences` | integer | yes |
| `date` | string (date) | yes |

### AlertResponse { #alertresponse }

| Field | Type | Required |
|---|---|---|
| `action_url` | string or null | yes |
| `kind` | `emis_reauth`, `no_subgroup`, `seminar_soon`, `files_expiring`, `pending_approvals`, `sync_failed`, `connect_ai` | yes |
| `params` | object | yes |

### AssessmentItem { #assessmentitem }

| Field | Type | Required |
|---|---|---|
| `control` | `midterm_1`, `midterm_2`, `final` or null | yes |
| `date` | string (date) | yes |
| `days_left` | integer | yes |
| `has_date` | boolean | yes |
| `id` | string (uuid) | yes |
| `kind` | `midterm`, `final`, `other` | yes |
| `lesson_id` | string (uuid) or null | yes |
| `note` | string or null | yes |
| `period` | [ControlPeriodResponse](#controlperiodresponse) or null | yes |
| `room` | string or null | yes |
| `source` | `teacher`, `admin`, `emis`, `head_student` | yes |
| `starts_at` | string (date-time) or null | yes |
| `status` | `planned`, `tentative`, `cancelled` | yes |
| `subject` | [AssessmentSubject](#assessmentsubject) | yes |
| `title` | string | yes |

### AssessmentListResponse { #assessmentlistresponse }

| Field | Type | Required |
|---|---|---|
| `items` | list of [AssessmentItem](#assessmentitem) | yes |

### AssessmentSubject { #assessmentsubject }

| Field | Type | Required |
|---|---|---|
| `id` | string (uuid) | yes |
| `name` | string | yes |
| `short_name` | string | yes |

### AttachmentOut { #attachmentout }

| Field | Type | Required |
|---|---|---|
| `download_url` | string | yes |
| `file_id` | string (uuid) | yes |
| `mime` | string | yes |
| `name` | string | yes |
| `size` | integer | yes |

### AudienceItem { #audienceitem }

| Field | Type | Required |
|---|---|---|
| `group_id` | string (uuid) | yes |
| `group_name` | string | yes |
| `subgroup` | `1`, `2` or null | yes |

### Averages { #averages }

| Field | Type | Required |
|---|---|---|
| `final` | number or null | yes |
| `lesson` | number or null | yes |
| `midterm` | number or null | yes |

### ClassworkAudienceItemResponse { #classworkaudienceitemresponse }

| Field | Type | Required |
|---|---|---|
| `group_id` | string (uuid) | yes |
| `group_name` | string | yes |
| `subgroup` | `1`, `2` or null | yes |

### ClassworkHomeworkItemResponse { #classworkhomeworkitemresponse }

| Field | Type | Required |
|---|---|---|
| `accepts_submissions` | boolean | yes |
| `days_overdue` | integer | yes |
| `done_at` | string (date-time) or null | yes |
| `due_date` | string (date) or null | yes |
| `emis_files` | list of [ResourceItemResponse](#resourceitemresponse) | yes |
| `given_on` | string (date) | yes |
| `lesson_id` | string (uuid) | yes |
| `note` | string or null | yes |
| `source` | `teacher`, `emis`, `both` or null | yes |
| `subject` | [ClassworkSubjectRefResponse](#classworksubjectrefresponse) | yes |
| `submission` | [SubmissionSummaryResponse](#submissionsummaryresponse) or null | no |
| `teacher` | [ClassworkPersonRefResponse](#classworkpersonrefresponse) or null | yes |
| `text` | string | yes |
| `topic` | string or null | yes |
| `updated` | boolean | yes |

### ClassworkLessonItemResponse { #classworklessonitemresponse }

| Field | Type | Required |
|---|---|---|
| `attendance_submitted` | boolean | yes |
| `audience` | list of [ClassworkAudienceItemResponse](#classworkaudienceitemresponse) | yes |
| `changes` | object or null | yes |
| `date` | string (date) | yes |
| `ends_at` | string (date-time) | yes |
| `has_homework` | boolean | yes |
| `id` | string (uuid) | yes |
| `is_overridden` | boolean | yes |
| `kind` | `lecture`, `practice`, `midterm`, `final`, `other` | no |
| `period` | integer | yes |
| `room` | [ClassworkRoomRefLiteResponse](#classworkroomrefliteresponse) or null | yes |
| `starts_at` | string (date-time) | yes |
| `status` | `scheduled`, `cancelled` | yes |
| `subject` | [ClassworkSubjectRefResponse](#classworksubjectrefresponse) | yes |
| `teacher` | [ClassworkPersonRefResponse](#classworkpersonrefresponse) or null | yes |
| `topic` | string or null | yes |
| `topic_source` | `emis`, `manual` or null | no |

### ClassworkPersonRefResponse { #classworkpersonrefresponse }

| Field | Type | Required |
|---|---|---|
| `first_name` | string | yes |
| `id` | string (uuid) | yes |
| `last_name` | string | yes |

### ClassworkRoomRefLiteResponse { #classworkroomrefliteresponse }

| Field | Type | Required |
|---|---|---|
| `id` | string (uuid) | yes |
| `name` | string or null | yes |
| `slug` | string or null | yes |

### ClassworkSubjectRefResponse { #classworksubjectrefresponse }

| Field | Type | Required |
|---|---|---|
| `id` | string (uuid) | yes |
| `name` | string | yes |
| `short_name` | string | yes |

### ControlExamResponse { #controlexamresponse }

| Field | Type | Required |
|---|---|---|
| `date` | string (date) or null | yes |
| `mark` | integer or null | yes |
| `room` | string or null | yes |
| `starts_at` | string (date-time) or null | yes |
| `state` | `upcoming`, `taken` | yes |
| `status` | `planned`, `tentative`, `cancelled` | yes |
| `subject` | [AssessmentSubject](#assessmentsubject) | yes |

### ControlPeriodItem { #controlperioditem }

| Field | Type | Required |
|---|---|---|
| `control` | `midterm_1`, `midterm_2`, `final` | yes |
| `end` | string (date) | yes |
| `exams` | list of [ControlExamResponse](#controlexamresponse) | yes |
| `kind` | `midterm`, `final`, `other` | yes |
| `start` | string (date) | yes |

### ControlPeriodListResponse { #controlperiodlistresponse }

| Field | Type | Required |
|---|---|---|
| `items` | list of [ControlPeriodItem](#controlperioditem) | yes |

### ControlPeriodResponse { #controlperiodresponse }

| Field | Type | Required |
|---|---|---|
| `end` | string (date) | yes |
| `start` | string (date) | yes |

### CurriculumDirectionResponse { #curriculumdirectionresponse }

| Field | Type | Required |
|---|---|---|
| `code` | string or null | yes |
| `emis_id` | integer or null | yes |
| `name` | string or null | yes |

### CurriculumExtraResponse { #curriculumextraresponse }

| Field | Type | Required |
|---|---|---|
| `name` | [CurriculumNameResponse](#curriculumnameresponse) | yes |
| `study_hours` | integer or null | yes |

### CurriculumNameResponse { #curriculumnameresponse }

| Field | Type | Required |
|---|---|---|
| `en` | string | yes |
| `ru` | string | yes |
| `uz` | string | yes |

### CurriculumRatingScaleResponse { #curriculumratingscaleresponse }

| Field | Type | Required |
|---|---|---|
| `max` | integer or null | yes |
| `min` | integer or null | yes |

### CurriculumResponse { #curriculumresponse }

| Field | Type | Required |
|---|---|---|
| `current_semester` | integer or null | yes |
| `direction` | [CurriculumDirectionResponse](#curriculumdirectionresponse) or null | yes |
| `edu_form` | string or null | yes |
| `emis_curriculum_id` | integer | yes |
| `exams` | list of [CurriculumExtraResponse](#curriculumextraresponse) | yes |
| `fetched_at` | string (date-time) | yes |
| `language_code` | string or null | yes |
| `name` | string | yes |
| `rating_scale` | [CurriculumRatingScaleResponse](#curriculumratingscaleresponse) or null | yes |
| `semesters` | list of [CurriculumSemesterResponse](#curriculumsemesterresponse) | yes |
| `speciality` | [CurriculumNameResponse](#curriculumnameresponse) or null | yes |
| `vocational_subjects` | list of [CurriculumExtraResponse](#curriculumextraresponse) | yes |

### CurriculumSemesterResponse { #curriculumsemesterresponse }

| Field | Type | Required |
|---|---|---|
| `ends_on` | string (date) or null | yes |
| `is_current` | boolean | yes |
| `number` | integer | yes |
| `starts_on` | string (date) or null | yes |
| `subjects` | list of [CurriculumSubjectResponse](#curriculumsubjectresponse) | yes |

### CurriculumSubjectResponse { #curriculumsubjectresponse }

| Field | Type | Required |
|---|---|---|
| `class_hours` | integer or null | yes |
| `emis_subject_id` | integer | yes |
| `independent_hours` | integer or null | yes |
| `is_separated` | boolean | yes |
| `name` | [CurriculumNameResponse](#curriculumnameresponse) | yes |
| `study_hours` | integer or null | yes |
| `subject_id` | string (uuid) or null | yes |
| `subject_type_id` | integer or null | yes |

### DayBlockOccurrenceResponse { #dayblockoccurrenceresponse }

| Field | Type | Required |
|---|---|---|
| `date` | string (date) | yes |
| `ends_at` | string (time) | yes |
| `id` | string (uuid) | yes |
| `kind` | `lunch`, `second_lunch`, `break`, `assembly`, `other` | yes |
| `name` | string | yes |
| `starts_at` | string (time) | yes |

### DayGradesResponse { #daygradesresponse }

| Field | Type | Required |
|---|---|---|
| `date` | string (date) | yes |
| `lessons` | list of [DayLessonMarks](#daylessonmarks) | yes |
| `unmatched` | list of [MarkItem](#markitem) | yes |

### DayLessonMarks { #daylessonmarks }

| Field | Type | Required |
|---|---|---|
| `lesson` | [LessonItem](#lessonitem) | yes |
| `marks` | list of [MarkItem](#markitem) | yes |

### DayLessonResponse { #daylessonresponse }

| Field | Type | Required |
|---|---|---|
| `attendance_submitted` | boolean | yes |
| `audience` | list of [ClassworkAudienceItemResponse](#classworkaudienceitemresponse) | yes |
| `changes` | object or null | yes |
| `date` | string (date) | yes |
| `ends_at` | string (date-time) | yes |
| `has_homework` | boolean | yes |
| `id` | string (uuid) | yes |
| `is_overridden` | boolean | yes |
| `kind` | `lecture`, `practice`, `midterm`, `final`, `other` | no |
| `period` | integer | yes |
| `room` | [ClassworkRoomRefLiteResponse](#classworkroomrefliteresponse) or null | yes |
| `starts_at` | string (date-time) | yes |
| `state` | `done`, `now`, `next`, `later`, `cancelled` | yes |
| `status` | `scheduled`, `cancelled` | yes |
| `subject` | [ClassworkSubjectRefResponse](#classworksubjectrefresponse) | yes |
| `teacher` | [ClassworkPersonRefResponse](#classworkpersonrefresponse) or null | yes |
| `topic` | string or null | yes |
| `topic_source` | `emis`, `manual` or null | no |

### ExcuseListOut { #excuselistout }

| Field | Type | Required |
|---|---|---|
| `items` | list of [ExcuseOut](#excuseout) | yes |
| `next_cursor` | string or null | yes |

### ExcuseMessageIn { #excusemessagein }

| Field | Type | Required |
|---|---|---|
| `body` | string, max length 2000 or null | no |
| `file_ids` | list of string (uuid) | no |

### ExcuseMessageOut { #excusemessageout }

| Field | Type | Required |
|---|---|---|
| `attachments` | list of [AttachmentOut](#attachmentout) | yes |
| `author_id` | string (uuid) | yes |
| `author_name` | string | yes |
| `body` | string | yes |
| `created_at` | string (date-time) | yes |
| `id` | string (uuid) | yes |

### ExcuseOut { #excuseout }

| Field | Type | Required |
|---|---|---|
| `created_at` | string (date-time) | yes |
| `created_by` | string (uuid) | yes |
| `decided_at` | string (date-time) or null | yes |
| `decided_by` | string (uuid) or null | yes |
| `decision_comment` | string or null | yes |
| `ends_on` | string (date) or null | yes |
| `id` | string (uuid) | yes |
| `lesson_ids` | list of string (uuid) | yes |
| `origin` | `request`, `curator` | yes |
| `reason` | string | yes |
| `starts_on` | string (date) | yes |
| `status` | `pending`, `approved`, `rejected`, `cancelled` | yes |
| `student_id` | string (uuid) | yes |
| `student_name` | string | yes |
| `subject_ids` | list of string (uuid) | yes |
| `template` | [ExcuseTemplateOut](#excusetemplateout) or null | yes |
| `thread` | list of [ExcuseMessageOut](#excusemessageout) | yes |
| `updated_at` | string (date-time) | yes |

### ExcuseRefResponse { #excuserefresponse }

| Field | Type | Required |
|---|---|---|
| `id` | string (uuid) or null | yes |
| `origin` | `request`, `curator`, `teacher` | yes |
| `template_code` | string | yes |

### ExcuseRequestIn { #excuserequestin }

| Field | Type | Required |
|---|---|---|
| `ends_on` | string (date) or null | no |
| `file_ids` | list of string (uuid) | no |
| `lesson_ids` | list of string (uuid) | no |
| `reason` | string, max length 2000 | no |
| `starts_on` | string (date) | yes |
| `subject_ids` | list of string (uuid) | no |
| `template_id` | string (uuid) | yes |

### ExcuseTemplateListOut { #excusetemplatelistout }

| Field | Type | Required |
|---|---|---|
| `items` | list of [ExcuseTemplateOut](#excusetemplateout) | yes |

### ExcuseTemplateOut { #excusetemplateout }

| Field | Type | Required |
|---|---|---|
| `code` | string | yes |
| `id` | string (uuid) | yes |
| `requires_document` | boolean | yes |
| `title` | object | yes |

### GradeRow { #graderow }

| Field | Type | Required |
|---|---|---|
| `emis_rating` | integer or null | yes |
| `final_avg` | number or null | yes |
| `gpa_with_temporary` | number or null | no |
| `lesson_avg` | number or null | yes |
| `marks_count` | integer | yes |
| `midterm_avg` | number or null | yes |
| `semester_mark` | number or null | yes |
| `subject` | [SubjectRef](#subjectref) | yes |

### GroupRankingItem { #grouprankingitem }

| Field | Type | Required |
|---|---|---|
| `course` | integer or null | yes |
| `group_id` | string (uuid) | yes |
| `group_name` | string | yes |
| `is_mine` | boolean | yes |
| `members_count` | integer | yes |
| `place` | integer | yes |
| `value` | number or null | yes |

### GroupRankingsResponse { #grouprankingsresponse }

| Field | Type | Required |
|---|---|---|
| `items` | list of [GroupRankingItem](#grouprankingitem) | yes |

### HomeworkDoneBody { #homeworkdonebody }

| Field | Type | Required |
|---|---|---|
| `done` | boolean | yes |

### HomeworkNoteBody { #homeworknotebody }

| Field | Type | Required |
|---|---|---|
| `note` | string or null | yes |

### HomeworkSubmissionBody { #homeworksubmissionbody }

| Field | Type | Required |
|---|---|---|
| `comment` | string or null | no |
| `file_ids` | list of string (uuid) | no |
| `text` | string or null | no |

### HomeworkSubmissionResponse { #homeworksubmissionresponse }

| Field | Type | Required |
|---|---|---|
| `comment` | string or null | yes |
| `files` | list of [SubmissionFileResponse](#submissionfileresponse) | yes |
| `grade` | integer or null | yes |
| `lesson_id` | string (uuid) | yes |
| `previous_comment` | string or null | yes |
| `review_status` | `pending`, `returned`, `graded` | yes |
| `reviewed_at` | string (date-time) or null | yes |
| `reviewer` | [ClassworkPersonRefResponse](#classworkpersonrefresponse) or null | yes |
| `status` | `submitted`, `late` | yes |
| `submitted_at` | string (date-time) | yes |
| `teacher_comment` | string or null | yes |
| `text` | string or null | yes |

### HonourAward { #honouraward }

| Field | Type | Required |
|---|---|---|
| `eligible` | boolean | yes |
| `kind` | `red_diploma`, `gold_medal`, `silver_medal` | yes |
| `rules` | list of [HonourRule](#honourrule) | yes |

### HonourBlocking { #honourblocking }

| Field | Type | Required |
|---|---|---|
| `semester` | integer | yes |
| `subject_id` | string (uuid) | yes |
| `subject_name` | string | yes |
| `type` | `semester`, `midterm`, `final` | yes |
| `value` | integer | yes |

### HonourRule { #honourrule }

| Field | Type | Required |
|---|---|---|
| `blocking` | list of [HonourBlocking](#honourblocking) | yes |
| `passed` | boolean | yes |
| `rule` | string | yes |

### HonoursResponse { #honoursresponse }

| Field | Type | Required |
|---|---|---|
| `awards` | list of [HonourAward](#honouraward) | yes |
| `school_certificate_serial` | string or null | yes |

### LessonItem { #lessonitem }

| Field | Type | Required |
|---|---|---|
| `attendance_submitted` | boolean | yes |
| `audience` | list of [AudienceItem](#audienceitem) | yes |
| `changes` | object or null | yes |
| `date` | string (date) | yes |
| `ends_at` | string (date-time) | yes |
| `has_homework` | boolean | yes |
| `id` | string (uuid) | yes |
| `is_overridden` | boolean | yes |
| `kind` | `lecture`, `practice`, `midterm`, `final`, `other` | no |
| `period` | integer | yes |
| `room` | [RoomRefLite](#roomreflite) or null | yes |
| `starts_at` | string (date-time) | yes |
| `status` | `scheduled`, `cancelled` | yes |
| `subject` | [SubjectRef](#subjectref) | yes |
| `teacher` | [PersonRef](#personref) or null | yes |
| `topic` | string or null | yes |
| `topic_source` | `emis`, `manual` or null | no |

### LessonResultRow { #lessonresultrow }

| Field | Type | Required |
|---|---|---|
| `attendance` | `present`, `absent`, `late` or null | yes |
| `lesson_id` | string (uuid) | yes |
| `mark` | integer or null | yes |

### LessonSubgroupResponse { #lessonsubgroupresponse }

| Field | Type | Required |
|---|---|---|
| `is_own_subgroup` | boolean | yes |
| `subgroup_id` | integer | yes |
| `subgroup_name` | string | yes |

### MarkItem { #markitem }

| Field | Type | Required |
|---|---|---|
| `date` | string (date) | yes |
| `lesson_id` | string (uuid) or null | yes |
| `semester` | integer | yes |
| `subject` | [SubjectRef](#subjectref) | yes |
| `type` | `lesson`, `midterm`, `final` | yes |
| `value` | integer | yes |

### MarkItemResponse { #markitemresponse }

| Field | Type | Required |
|---|---|---|
| `date` | string (date) | yes |
| `lesson_id` | string (uuid) or null | yes |
| `semester` | integer | yes |
| `subject` | [ClassworkSubjectRefResponse](#classworksubjectrefresponse) | yes |
| `type` | `lesson`, `midterm`, `final` | yes |
| `value` | integer | yes |

### MissedLessonResponse { #missedlessonresponse }

| Field | Type | Required |
|---|---|---|
| `excuse` | [ExcuseRefResponse](#excuserefresponse) or null | no |
| `excused` | boolean | yes |
| `lesson` | [ClassworkLessonItemResponse](#classworklessonitemresponse) | yes |

### MyTeacherResponse { #myteacherresponse }

| Field | Type | Required |
|---|---|---|
| `contacts` | [TeacherContacts](#teachercontacts) | yes |
| `current` | [TeacherLessonResponse](#teacherlessonresponse) or null | yes |
| `first_name` | string | yes |
| `id` | string (uuid) | yes |
| `last_name` | string | yes |
| `middle_name` | string or null | yes |
| `next` | [TeacherLessonResponse](#teacherlessonresponse) or null | yes |
| `photo_url` | string or null | yes |
| `subject_refs` | list of [TeacherSubjectRefResponse](#teachersubjectrefresponse) | yes |
| `subjects` | list of string | yes |
| `teaching_now` | boolean | yes |
| `upcoming` | list of [TeacherLessonResponse](#teacherlessonresponse) | yes |
| `week` | list of [TeacherLessonResponse](#teacherlessonresponse) | yes |

### MyWorkOffResponse { #myworkoffresponse }

| Field | Type | Required |
|---|---|---|
| `created_at` | string (date-time) | yes |
| `date` | string (date) | yes |
| `done_at` | string (date-time) or null | yes |
| `due_date` | string (date) or null | yes |
| `id` | string (uuid) | yes |
| `lesson_id` | string (uuid) | yes |
| `period` | integer | yes |
| `status` | `assigned`, `done` | yes |
| `subject_name` | string | yes |
| `teacher_name` | string or null | yes |
| `text` | string | yes |

### NowOrNextResponse { #nowornextresponse }

| Field | Type | Required |
|---|---|---|
| `attendance_submitted` | boolean | yes |
| `audience` | list of [ClassworkAudienceItemResponse](#classworkaudienceitemresponse) | yes |
| `changes` | object or null | yes |
| `date` | string (date) | yes |
| `ends_at` | string (date-time) | yes |
| `has_homework` | boolean | yes |
| `id` | string (uuid) | yes |
| `is_overridden` | boolean | yes |
| `kind` | `lecture`, `practice`, `midterm`, `final`, `other` | no |
| `materials_count` | integer | yes |
| `minutes_left` | integer or null | yes |
| `period` | integer | yes |
| `room` | [ClassworkRoomRefLiteResponse](#classworkroomrefliteresponse) or null | yes |
| `starts_at` | string (date-time) | yes |
| `status` | `scheduled`, `cancelled` | yes |
| `subject` | [ClassworkSubjectRefResponse](#classworksubjectrefresponse) | yes |
| `teacher` | [ClassworkPersonRefResponse](#classworkpersonrefresponse) or null | yes |
| `topic` | string or null | yes |
| `topic_source` | `emis`, `manual` or null | no |

### PersonRef { #personref }

| Field | Type | Required |
|---|---|---|
| `first_name` | string | yes |
| `id` | string (uuid) | yes |
| `last_name` | string | yes |
| `photo_url` | string or null | no |

### PlannerPair { #plannerpair }

| Field | Type | Required |
|---|---|---|
| `midterm` | integer | yes |
| `min_final` | integer or null | yes |

### PlannerPath { #plannerpath }

| Field | Type | Required |
|---|---|---|
| `extra_lesson_fives` | integer | yes |
| `final` | integer or null | yes |
| `midterm` | integer or null | yes |

### PlannerPrediction { #plannerprediction }

| Field | Type | Required |
|---|---|---|
| `final` | integer or null | yes |
| `midterm` | integer or null | yes |
| `value` | number or null | yes |

### PlannerRemaining { #plannerremaining }

| Field | Type | Required |
|---|---|---|
| `final` | integer | yes |
| `midterm` | integer | yes |

### PlannerStat { #plannerstat }

| Field | Type | Required |
|---|---|---|
| `average` | number or null | yes |
| `count` | integer | yes |

### PlannerTarget { #plannertarget }

| Field | Type | Required |
|---|---|---|
| `control` | `midterm`, `final` or null | yes |
| `grade` | `5`, `4`, `3` | yes |
| `min_both` | integer or null | yes |
| `min_value` | integer or null | yes |
| `pairs` | list of [PlannerPair](#plannerpair) | yes |
| `paths` | list of [PlannerPath](#plannerpath) | yes |
| `status` | `secured`, `needed`, `not_reachable`, `unknown` | yes |
| `threshold` | number | yes |

### PlannerWhatIf { #plannerwhatif }

| Field | Type | Required |
|---|---|---|
| `type` | `lesson`, `midterm`, `final` | yes |
| `value` | integer | yes |

### ProposalBody { #proposalbody }

| Field | Type | Required |
|---|---|---|
| `control` | `midterm_1`, `midterm_2`, `final` or null | no |
| `date` | string (date) | yes |
| `kind` | `midterm`, `final`, `other` | yes |
| `note` | string, max length 2000 or null | no |
| `room` | string, max length 120 or null | no |
| `starts_at` | string (date-time) or null | no |
| `subject_id` | string (uuid) | yes |
| `title` | string, max length 200 | no |

### RatingBookResponse { #ratingbookresponse }

| Field | Type | Required |
|---|---|---|
| `url` | string | yes |

### RecordBookResponse { #recordbookresponse }

| Field | Type | Required |
|---|---|---|
| `semesters` | list of [RecordBookSemester](#recordbooksemester) | yes |

### RecordBookSemester { #recordbooksemester }

| Field | Type | Required |
|---|---|---|
| `gpa` | number or null | yes |
| `semester` | integer | yes |
| `subjects` | list of [RecordBookSubject](#recordbooksubject) | yes |

### RecordBookSubject { #recordbooksubject }

| Field | Type | Required |
|---|---|---|
| `emis_rating` | integer or null | yes |
| `gpa_with_temporary` | number or null | no |
| `semester_mark` | number or null | yes |
| `subject` | [SubjectRef](#subjectref) | yes |

### ResourceItem { #resourceitem }

| Field | Type | Required |
|---|---|---|
| `author` | [PersonRef](#personref) | yes |
| `created_at` | string (date-time) or null | yes |
| `file` | object or null | yes |
| `hidden` | boolean | yes |
| `kind` | `url`, `file` | yes |
| `lesson_id` | string (uuid) | yes |
| `link_id` | string (uuid) | yes |
| `role` | `material`, `attachment`, `homework` | yes |
| `short_url` | string | yes |
| `source` | `user`, `emis` | no |
| `title` | string | yes |

### ResourceItemResponse { #resourceitemresponse }

| Field | Type | Required |
|---|---|---|
| `author` | [ClassworkPersonRefResponse](#classworkpersonrefresponse) | yes |
| `created_at` | string (date-time) or null | yes |
| `file` | object or null | yes |
| `hidden` | boolean | yes |
| `kind` | `url`, `file` | yes |
| `lesson_id` | string (uuid) | yes |
| `link_id` | string (uuid) | yes |
| `role` | `material`, `attachment`, `homework` | yes |
| `short_url` | string | yes |
| `source` | `user`, `emis` | no |
| `title` | string | yes |

### RoomRefLite { #roomreflite }

| Field | Type | Required |
|---|---|---|
| `id` | string (uuid) | yes |
| `name` | string or null | yes |
| `slug` | string or null | yes |

### ScheduleAudienceItemResponse { #scheduleaudienceitemresponse }

| Field | Type | Required |
|---|---|---|
| `group_id` | string (uuid) | yes |
| `group_name` | string | yes |
| `subgroup` | `1`, `2` or null | yes |

### SchedulePersonRefResponse { #schedulepersonrefresponse }

| Field | Type | Required |
|---|---|---|
| `first_name` | string | yes |
| `id` | string (uuid) | yes |
| `last_name` | string | yes |

### ScheduleRoomRefLiteResponse { #scheduleroomrefliteresponse }

| Field | Type | Required |
|---|---|---|
| `id` | string (uuid) | yes |
| `name` | string | yes |
| `slug` | string | yes |

### ScheduleSubjectRefResponse { #schedulesubjectrefresponse }

| Field | Type | Required |
|---|---|---|
| `id` | string (uuid) | yes |
| `name` | string | yes |
| `short_name` | string or null | yes |

### SemesterCardResponse { #semestercardresponse }

| Field | Type | Required |
|---|---|---|
| `absences` | integer | yes |
| `gpa` | number or null | yes |
| `gpa_change` | number or null | yes |
| `semester` | integer or null | yes |

### SemesterGradesResponse { #semestergradesresponse }

| Field | Type | Required |
|---|---|---|
| `gpa` | number or null | yes |
| `rows` | list of [GradeRow](#graderow) | yes |
| `semester` | integer | yes |
| `synced_at` | string (date-time) or null | yes |

### StudentAttendanceResponse { #studentattendanceresponse }

| Field | Type | Required |
|---|---|---|
| `days` | list of [AbsenceDayResponse](#absencedayresponse) | yes |
| `from` | string (date) | yes |
| `missed` | list of [MissedLessonResponse](#missedlessonresponse) | yes |
| `not_taken` | integer | yes |
| `summary` | list of [SubjectAttendanceResponse](#subjectattendanceresponse) | yes |
| `to` | string (date) | yes |

### StudentLessonItemResponse { #studentlessonitemresponse }

| Field | Type | Required |
|---|---|---|
| `absent_count` | integer or null | no |
| `attendance_submitted` | boolean | yes |
| `audience` | list of [ScheduleAudienceItemResponse](#scheduleaudienceitemresponse) | yes |
| `changes` | object or null | yes |
| `date` | string (date) | yes |
| `ends_at` | string (date-time) | yes |
| `excuse` | [ExcuseRefResponse](#excuserefresponse) or null | no |
| `excused` | boolean | no |
| `has_homework` | boolean | yes |
| `id` | string (uuid) | yes |
| `is_overridden` | boolean | yes |
| `kind` | `lecture`, `practice`, `midterm`, `final`, `other` | no |
| `late_count` | integer or null | no |
| `period` | integer | yes |
| `room` | [ScheduleRoomRefLiteResponse](#scheduleroomrefliteresponse) or null | yes |
| `starts_at` | string (date-time) | yes |
| `status` | `scheduled`, `cancelled` | yes |
| `subgroup` | [LessonSubgroupResponse](#lessonsubgroupresponse) or null | no |
| `subject` | [ScheduleSubjectRefResponse](#schedulesubjectrefresponse) | yes |
| `teacher` | [SchedulePersonRefResponse](#schedulepersonrefresponse) or null | yes |
| `topic` | string or null | yes |
| `topic_source` | `emis`, `manual` or null | no |

### StudentLessonResponse { #studentlessonresponse }

| Field | Type | Required |
|---|---|---|
| `attachments` | list of [ResourceItemResponse](#resourceitemresponse) | yes |
| `can_attach` | boolean | yes |
| `homework` | [ClassworkHomeworkItemResponse](#classworkhomeworkitemresponse) or null | yes |
| `homework_files` | list of [ResourceItemResponse](#resourceitemresponse) | no |
| `lesson` | [ClassworkLessonItemResponse](#classworklessonitemresponse) | yes |
| `materials` | list of [ResourceItemResponse](#resourceitemresponse) | yes |
| `my_attendance` | `present`, `late`, `absent`, `excused`, `not_taken` | yes |
| `my_mark` | list of [MarkItemResponse](#markitemresponse) | yes |

### StudentTodayResponse { #studenttodayresponse }

| Field | Type | Required |
|---|---|---|
| `due` | list of [ClassworkHomeworkItemResponse](#classworkhomeworkitemresponse) | yes |
| `lessons` | list of [DayLessonResponse](#daylessonresponse) | yes |
| `new_marks` | list of [MarkItemResponse](#markitemresponse) | yes |
| `next_study_day` | string (date) or null | yes |
| `now_or_next` | [NowOrNextResponse](#nowornextresponse) or null | yes |
| `semester` | [SemesterCardResponse](#semestercardresponse) | yes |
| `synced_at` | string (date-time) or null | yes |

### SubjectAttendanceResponse { #subjectattendanceresponse }

| Field | Type | Required |
|---|---|---|
| `absences` | integer | yes |
| `excused` | integer | yes |
| `lessons` | integer | yes |
| `rate` | number or null | yes |
| `subject` | [ClassworkSubjectRefResponse](#classworksubjectrefresponse) | yes |

### SubjectCardResponse { #subjectcardresponse }

| Field | Type | Required |
|---|---|---|
| `absences` | integer | yes |
| `attendance_source` | `emis`, `platform`, `mixed` | no |
| `emis_rating` | integer or null | yes |
| `gpa_with_temporary` | number or null | no |
| `lates` | integer | no |
| `next_lesson` | [LessonItem](#lessonitem) or null | yes |
| `semester_mark` | number or null | yes |
| `subject` | [SubjectRef](#subjectref) | yes |
| `teachers` | list of [PersonRef](#personref) | yes |

### SubjectDetailResponse { #subjectdetailresponse }

| Field | Type | Required |
|---|---|---|
| `absence_rate` | number or null | yes |
| `attendance_source` | `emis`, `platform`, `mixed` | no |
| `averages` | [Averages](#averages) | yes |
| `emis_rating` | integer or null | yes |
| `gpa_with_temporary` | number or null | no |
| `lessons` | list of [SubjectLesson](#subjectlesson) | yes |
| `marks` | list of [MarkItem](#markitem) | yes |
| `materials` | list of [ResourceItem](#resourceitem) | yes |
| `semester` | integer | yes |
| `semester_mark` | number or null | yes |
| `subject` | [SubjectRef](#subjectref) | yes |
| `teachers` | list of [PersonRef](#personref) | yes |

### SubjectLesson { #subjectlesson }

| Field | Type | Required |
|---|---|---|
| `attendance` | `present`, `late`, `absent`, `excused`, `not_taken` | yes |
| `attendance_source` | `emis`, `platform` | no |
| `attendance_submitted` | boolean | yes |
| `audience` | list of [AudienceItem](#audienceitem) | yes |
| `changes` | object or null | yes |
| `date` | string (date) | yes |
| `ends_at` | string (date-time) | yes |
| `has_homework` | boolean | yes |
| `homework_text` | string or null | yes |
| `id` | string (uuid) | yes |
| `is_overridden` | boolean | yes |
| `kind` | `lecture`, `practice`, `midterm`, `final`, `other` | no |
| `marks` | list of [MarkItem](#markitem) | yes |
| `period` | integer | yes |
| `room` | [RoomRefLite](#roomreflite) or null | yes |
| `starts_at` | string (date-time) | yes |
| `status` | `scheduled`, `cancelled` | yes |
| `subject` | [SubjectRef](#subjectref) | yes |
| `teacher` | [PersonRef](#personref) or null | yes |
| `topic` | string or null | yes |
| `topic_source` | `emis`, `manual` or null | no |

### SubjectLessonListResponse { #subjectlessonlistresponse }

| Field | Type | Required |
|---|---|---|
| `has_more_past` | boolean | yes |
| `items` | list of [SubjectLessonRow](#subjectlessonrow) | yes |

### SubjectLessonMark { #subjectlessonmark }

| Field | Type | Required |
|---|---|---|
| `type` | `lesson`, `midterm`, `final` | yes |
| `value` | integer | yes |

### SubjectLessonRow { #subjectlessonrow }

| Field | Type | Required |
|---|---|---|
| `attendance` | `present`, `absent`, `late` or null | yes |
| `date` | string (date) | yes |
| `kind` | `lecture`, `practice`, `midterm`, `final`, `other` | no |
| `lesson_id` | string (uuid) | yes |
| `marks` | list of [SubjectLessonMark](#subjectlessonmark) | yes |
| `materials_count` | integer | yes |
| `past` | boolean | yes |
| `starts_at` | string (date-time) | yes |
| `topic` | string or null | yes |

### SubjectPlannerResponse { #subjectplannerresponse }

| Field | Type | Required |
|---|---|---|
| `assumptions` | list of `rounding`, `controls_per_semester`, `same_mark_on_remaining`, `pending_as_lesson_average`, `no_lesson_marks`, `what_if` | yes |
| `components` | list of `lesson`, `midterm`, `final` | yes |
| `final` | [PlannerStat](#plannerstat) | yes |
| `lesson` | [PlannerStat](#plannerstat) | yes |
| `midterm` | [PlannerStat](#plannerstat) | yes |
| `missing` | list of `lesson`, `midterm`, `final` | yes |
| `pending` | list of `midterm`, `final` | yes |
| `predicted` | [PlannerPrediction](#plannerprediction) | yes |
| `remaining` | [PlannerRemaining](#plannerremaining) | yes |
| `semester` | integer | yes |
| `semester_mark` | number or null | yes |
| `subject` | [SubjectRef](#subjectref) | yes |
| `targets` | list of [PlannerTarget](#plannertarget) | yes |
| `what_if` | list of [PlannerWhatIf](#plannerwhatif) | yes |

### SubjectRef { #subjectref }

| Field | Type | Required |
|---|---|---|
| `id` | string (uuid) | yes |
| `name` | string | yes |
| `short_name` | string | yes |

### SubmissionFileResponse { #submissionfileresponse }

| Field | Type | Required |
|---|---|---|
| `content_type` | string | yes |
| `id` | string (uuid) | yes |
| `name` | string | yes |
| `size` | integer | yes |

### SubmissionSummaryResponse { #submissionsummaryresponse }

| Field | Type | Required |
|---|---|---|
| `file_count` | integer | yes |
| `grade` | integer or null | yes |
| `review_status` | `pending`, `returned`, `graded` | yes |
| `status` | `submitted`, `late` | yes |
| `submitted_at` | string (date-time) | yes |

### SyncStatusResponse { #syncstatusresponse }

| Field | Type | Required |
|---|---|---|
| `attempts` | integer | yes |
| `finished_at` | string (date-time) or null | yes |
| `last_error` | string or null | yes |
| `marks_count` | integer or null | yes |
| `max_attempts` | integer | no |
| `next_attempt_at` | string (date-time) or null | yes |
| `requested_at` | string (date-time) | yes |
| `status` | `pending`, `running`, `succeeded`, `failed` | yes |
| `subgroup` | integer or null | yes |
| `user_id` | string (uuid) | yes |

### TeacherContacts { #teachercontacts }

| Field | Type | Required |
|---|---|---|
| `email` | string (email) or null | no |
| `note` | string, max length 500 or null | no |
| `office` | string, max length 100 or null | no |
| `office_hours` | string, max length 200 or null | no |
| `phone` | string, max length 24 or null | no |
| `telegram` | string, max length 32 or null | no |

### TeacherLessonResponse { #teacherlessonresponse }

| Field | Type | Required |
|---|---|---|
| `date` | string (date) | yes |
| `ends_at` | string (date-time) | yes |
| `group` | string or null | yes |
| `lesson_id` | string (uuid) or null | yes |
| `room` | string or null | yes |
| `starts_at` | string (date-time) | yes |
| `subject` | string | yes |
| `subject_id` | string (uuid) | yes |
| `weekday` | integer | yes |

### TeacherSlotResponse { #teacherslotresponse }

| Field | Type | Required |
|---|---|---|
| `date` | string (date) | yes |
| `ends_at` | string (date-time) | yes |
| `group` | string or null | yes |
| `id` | string (uuid) | yes |
| `lesson_id` | string (uuid) or null | yes |
| `mine` | boolean | yes |
| `room` | string or null | yes |
| `starts_at` | string (date-time) | yes |
| `status` | string | yes |
| `subject_id` | string (uuid) | yes |
| `subject_name` | string | yes |

### TeacherSubjectRefResponse { #teachersubjectrefresponse }

| Field | Type | Required |
|---|---|---|
| `id` | string (uuid) | yes |
| `name` | string | yes |
