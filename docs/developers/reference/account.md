# Account and files

Generated from release 1.20.1. Base URL: `https://api.ihsu.uz`.

Send `Authorization: Bearer <TOKEN>`. `GET` needs `me:read`. Every other method needs `me:write`. Some routes also need a role, for example student.

## POST /v1/me/calendar-token { #post_v1_me_calendar_token }

Create Calendar Token.

Response `200`: [CalendarTokenResponse](#calendartokenresponse)

## GET /v1/me/dashboard { #get_v1_me_dashboard }

Get Dashboard.

Response `200`: [DashboardResponse](#dashboardresponse)

## PUT /v1/me/dashboard { #put_v1_me_dashboard }

Put Dashboard.

Body (`application/json`): [SaveDashboardRequest](#savedashboardrequest)

Response `200`: [DashboardResponse](#dashboardresponse)

## GET /v1/me/files { #get_v1_me_files }

List My Files.

| Parameter | In | Type | Required |
|---|---|---|---|
| `purpose` | query | `ai_upload`, `link`, `mail`, `library_book`, `library_cover`, `library_material`, `lms_video`, `user_photo`, `certificate`, `feedback`, `admission_document`, `lms_ai_review`, `lms_captions`, `club_media` or null | no |
| `cursor` | query | string or null | no |
| `limit` | query | integer, min 1, max 100 | no |
| `q` | query | string, max length 100 or null | no |
| `type` | query | `pdf`, `doc`, `sheet`, `slides`, `text`, `image`, `video` or null | no |
| `sort` | query | `recent`, `older` | no |
| `page` | query | integer, min 1 or null | no |
| `page_size` | query | integer, min 1, max 100 or null | no |

Response `200`: [Page_FileItem_](#page_fileitem_)

## GET /v1/me/legal/pending { #get_v1_me_legal_pending }

Get Pending.

| Parameter | In | Type | Required |
|---|---|---|---|
| `locale` | query | string or null | no |

Response `200`: [PendingOut](#pendingout)

## GET /v1/me/links { #get_v1_me_links }

List My Links.

| Parameter | In | Type | Required |
|---|---|---|---|
| `kind` | query | `url`, `file`, `chat`, `flashcard_set`, `artifact`, `message` or null | no |
| `target_id` | query | string (uuid) or null | no |
| `cursor` | query | string or null | no |
| `limit` | query | integer, min 1, max 100 | no |

Response `200`: [LinkPageResponse](#linkpageresponse)

## GET /v1/me/onboarding { #get_v1_me_onboarding }

Get Onboarding.

Response `200`: [OnboardingOut](#onboardingout)

## POST /v1/me/onboarding/certificates/done { #post_v1_me_onboarding_certificates_done }

Certificates Done.

Response `200`: [OnboardingOut](#onboardingout)

## POST /v1/me/onboarding/certificates/refresh-emis { #post_v1_me_onboarding_certificates_refresh_emis }

Refresh Emis.

Response `200`: [RefreshEmisOut](#refreshemisout)

## DELETE /v1/me/photo { #delete_v1_me_photo }

Delete My Profile Photo.

Response `200`: [MePhotoResponse](#mephotoresponse)

## PUT /v1/me/photo { #put_v1_me_photo }

Put My Profile Photo.

Body (`multipart/form-data`): [Body_me_put_photo](#body_me_put_photo)

Response `200`: [MePhotoResponse](#mephotoresponse)

## GET /v1/me/profile { #get_v1_me_profile }

Get Profile.

Response `200`: [StudentProfileResponse](#studentprofileresponse)

## GET /v1/me/search { #get_v1_me_search }

Search.

| Parameter | In | Type | Required |
|---|---|---|---|
| `q` | query | string, min length 2, max length 100 | yes |

Response `200`: [SearchResultsResponse](#searchresultsresponse)

## GET /v1/me/shared-files { #get_v1_me_shared_files }

List Shared Files.

Response `200`: [SharedFilesResponse](#sharedfilesresponse)

## GET /v1/me/storage { #get_v1_me_storage }

Get Storage.

Response `200`: [StorageResponse](#storageresponse)

---

## Objects

### Body_me_put_photo { #body_me_put_photo }

| Field | Type | Required |
|---|---|---|
| `file` | string | yes |

### CalendarTokenResponse { #calendartokenresponse }

| Field | Type | Required |
|---|---|---|
| `url` | string | yes |

### CertificateEntryResponse { #certificateentryresponse }

| Field | Type | Required |
|---|---|---|
| `created_at` | string (date-time) | yes |
| `custom_values` | object | yes |
| `expires_at` | string (date) or null | yes |
| `files` | list of [CertificateFileResponse](#certificatefileresponse) | yes |
| `id` | string (uuid) | yes |
| `issued_at` | string (date) or null | yes |
| `source` | `manual`, `emis` | yes |
| `type_id` | string (uuid) | yes |

### CertificateFileResponse { #certificatefileresponse }

| Field | Type | Required |
|---|---|---|
| `content_type` | string | yes |
| `id` | string (uuid) | yes |
| `name` | string | yes |
| `size` | integer | yes |

### CompositionAudienceItemResponse { #compositionaudienceitemresponse }

| Field | Type | Required |
|---|---|---|
| `group_id` | string (uuid) | yes |
| `group_name` | string | yes |
| `subgroup` | `1`, `2` or null | yes |

### CompositionHomeworkItemResponse { #compositionhomeworkitemresponse }

| Field | Type | Required |
|---|---|---|
| `done_at` | string (date-time) or null | yes |
| `due_date` | string (date) or null | yes |
| `given_on` | string (date) | yes |
| `lesson_id` | string (uuid) | yes |
| `note` | string or null | yes |
| `subject` | [CompositionSubjectRefResponse](#compositionsubjectrefresponse) | yes |
| `teacher` | [CompositionPersonRefResponse](#compositionpersonrefresponse) or null | yes |
| `text` | string | yes |
| `updated` | boolean | yes |

### CompositionLessonItemResponse { #compositionlessonitemresponse }

| Field | Type | Required |
|---|---|---|
| `attendance_submitted` | boolean | yes |
| `audience` | list of [CompositionAudienceItemResponse](#compositionaudienceitemresponse) | yes |
| `changes` | object or null | yes |
| `date` | string (date) | yes |
| `ends_at` | string (date-time) | yes |
| `has_homework` | boolean | yes |
| `id` | string (uuid) | yes |
| `is_overridden` | boolean | yes |
| `kind` | `lecture`, `practice`, `midterm`, `final`, `other` | no |
| `period` | integer | yes |
| `room` | [CompositionRoomRefLiteResponse](#compositionroomrefliteresponse) or null | yes |
| `starts_at` | string (date-time) | yes |
| `status` | `scheduled`, `cancelled` | yes |
| `subject` | [CompositionSubjectRefResponse](#compositionsubjectrefresponse) | yes |
| `teacher` | [CompositionPersonRefResponse](#compositionpersonrefresponse) or null | yes |
| `topic` | string or null | yes |
| `topic_source` | `emis`, `manual` or null | no |

### CompositionPersonRefResponse { #compositionpersonrefresponse }

| Field | Type | Required |
|---|---|---|
| `first_name` | string | yes |
| `id` | string (uuid) | yes |
| `last_name` | string | yes |

### CompositionRoomRefLiteResponse { #compositionroomrefliteresponse }

| Field | Type | Required |
|---|---|---|
| `id` | string (uuid) | yes |
| `name` | string or null | yes |
| `slug` | string or null | yes |

### CompositionSubjectRefResponse { #compositionsubjectrefresponse }

| Field | Type | Required |
|---|---|---|
| `id` | string (uuid) | yes |
| `name` | string | yes |
| `short_name` | string | yes |

### DashboardResponse { #dashboardresponse }

| Field | Type | Required |
|---|---|---|
| `version` | integer | yes |
| `widgets` | list of [WidgetResponse](#widgetresponse) | yes |

### FileItemResponse { #fileitemresponse }

| Field | Type | Required |
|---|---|---|
| `assistant_ready` | boolean | yes |
| `byte_size` | integer | yes |
| `content_type` | string | yes |
| `created_at` | string (date-time) | yes |
| `expires_on` | string (date) or null | yes |
| `id` | string (uuid) | yes |
| `name` | string | yes |
| `purpose` | `ai_upload`, `link`, `mail`, `library_book`, `library_cover`, `library_material`, `lms_video`, `user_photo`, `certificate`, `feedback`, `admission_document`, `lms_ai_review`, `lms_captions`, `club_media` | yes |
| `reject_reason` | string or null | yes |
| `status` | `pending`, `processing`, `ready`, `rejected`, `deleted` | yes |
| `text_bytes` | integer or null | yes |
| `used_by` | list of [UsedByResponse](#usedbyresponse) | yes |

### FilesFileItem { #filesfileitem }

| Field | Type | Required |
|---|---|---|
| `assistant_ready` | boolean | yes |
| `byte_size` | integer | yes |
| `content_type` | string | yes |
| `created_at` | string (date-time) | yes |
| `expires_on` | string (date) or null | yes |
| `id` | string (uuid) | yes |
| `name` | string | yes |
| `purpose` | `ai_upload`, `link`, `mail`, `library_book`, `library_cover`, `library_material`, `lms_video`, `user_photo`, `certificate`, `feedback`, `admission_document`, `lms_ai_review`, `lms_captions`, `club_media` | yes |
| `reject_reason` | string or null | yes |
| `status` | `pending`, `processing`, `ready`, `rejected`, `deleted` | yes |
| `text_bytes` | integer or null | yes |
| `used_by` | list of [UsedByItem](#usedbyitem) | yes |

### FlashcardSetItemResponse { #flashcardsetitemresponse }

| Field | Type | Required |
|---|---|---|
| `card_count` | integer | yes |
| `description` | string or null | yes |
| `due_today` | integer | yes |
| `id` | string (uuid) | yes |
| `new_today` | integer | yes |
| `source` | `manual`, `ai`, `mcp`, `copied` | yes |
| `title` | string | yes |

### GroupRefResponse { #grouprefresponse }

| Field | Type | Required |
|---|---|---|
| `id` | string (uuid) | yes |
| `name` | string | yes |

### LibrarySearchItemResponse { #librarysearchitemresponse }

| Field | Type | Required |
|---|---|---|
| `author_label` | string | yes |
| `id` | string (uuid) | yes |
| `kind` | string | yes |
| `slug` | string or null | yes |
| `title` | string | yes |

### LinkItem { #linkitem }

| Field | Type | Required |
|---|---|---|
| `created_at` | string (date-time) | yes |
| `disabled` | boolean | yes |
| `expires_at` | string (date-time) or null | yes |
| `file` | [LinksFileItem](#linksfileitem) or null | yes |
| `hits` | integer | yes |
| `id` | string (uuid) | yes |
| `kind` | `url`, `file`, `chat`, `flashcard_set`, `artifact`, `message` | yes |
| `lesson_id` | string (uuid) or null | yes |
| `revoked_at` | string (date-time) or null | yes |
| `share_mode` | `snapshot`, `live` or null | yes |
| `slug` | string | yes |
| `target_id` | string (uuid) or null | yes |
| `target_url` | string or null | yes |
| `title` | string or null | yes |
| `url` | string | yes |

### LinkPageResponse { #linkpageresponse }

| Field | Type | Required |
|---|---|---|
| `items` | list of [LinkItem](#linkitem) | yes |
| `next_cursor` | string or null | yes |

### LinksFileItem { #linksfileitem }

| Field | Type | Required |
|---|---|---|
| `assistant_ready` | boolean | yes |
| `byte_size` | integer | yes |
| `content_type` | string | yes |
| `created_at` | string (date-time) | yes |
| `expires_on` | string (date) or null | yes |
| `id` | string (uuid) | yes |
| `name` | string | yes |
| `purpose` | string | yes |
| `reject_reason` | string or null | yes |
| `status` | string | yes |
| `text_bytes` | integer or null | yes |
| `used_by` | list of [UsedBy](#usedby) | yes |

### MarkSearchItemResponse { #marksearchitemresponse }

| Field | Type | Required |
|---|---|---|
| `date` | string (date) | yes |
| `lesson_id` | string (uuid) or null | yes |
| `subject` | [CompositionSubjectRefResponse](#compositionsubjectrefresponse) | yes |
| `type` | string | yes |
| `value` | integer | yes |

### MePhotoResponse { #mephotoresponse }

| Field | Type | Required |
|---|---|---|
| `photo_source` | `upload`, `face` or null | no |
| `photo_url` | string or null | yes |

### NotebookSearchItemResponse { #notebooksearchitemresponse }

| Field | Type | Required |
|---|---|---|
| `emoji` | string or null | yes |
| `id` | string (uuid) | yes |
| `matched_sources` | list of string | yes |
| `source_count` | integer | yes |
| `title` | string | yes |

### OnboardingOut { #onboardingout }

| Field | Type | Required |
|---|---|---|
| `required` | boolean | yes |
| `steps` | list of [OnboardingStepOut](#onboardingstepout) | yes |

### OnboardingStepOut { #onboardingstepout }

| Field | Type | Required |
|---|---|---|
| `done` | boolean | yes |
| `key` | `selfie`, `certificates` | yes |
| `required` | boolean | yes |
| `skippable` | boolean | yes |

### Page_FileItem_ { #page_fileitem_ }

| Field | Type | Required |
|---|---|---|
| `items` | list of [FilesFileItem](#filesfileitem) | yes |
| `next_cursor` | string or null | no |

### PendingItemOut { #pendingitemout }

| Field | Type | Required |
|---|---|---|
| `announcement` | string or null | yes |
| `app_scope` | `global`, `id`, `sp`, `staff`, `admin`, `lms`, `library`, `share`, `landing`, `admission` | yes |
| `body_markdown` | string | yes |
| `kind` | `privacy`, `terms`, `biometric`, `ai`, `admission_privacy`, `admission_terms`, `admission_disclaimer` | yes |
| `locale` | string | yes |
| `previously_accepted_version` | integer or null | yes |
| `published_at` | string (date-time) or null | yes |
| `title` | string | yes |
| `version` | integer | yes |

### PendingOut { #pendingout }

| Field | Type | Required |
|---|---|---|
| `items` | list of [PendingItemOut](#pendingitemout) | yes |

### RefreshEmisOut { #refreshemisout }

| Field | Type | Required |
|---|---|---|
| `entries` | list of [CertificateEntryResponse](#certificateentryresponse) | yes |

### SaveDashboardRequest { #savedashboardrequest }

| Field | Type | Required |
|---|---|---|
| `version` | integer, min 0.0 | yes |
| `widgets` | list of [Widget](#widget) | yes |

### SchedulePersonRefResponse { #schedulepersonrefresponse }

| Field | Type | Required |
|---|---|---|
| `first_name` | string | yes |
| `id` | string (uuid) | yes |
| `last_name` | string | yes |

### SearchResultsResponse { #searchresultsresponse }

| Field | Type | Required |
|---|---|---|
| `files` | list of [FileItemResponse](#fileitemresponse) | yes |
| `flashcard_sets` | list of [FlashcardSetItemResponse](#flashcardsetitemresponse) | yes |
| `homework` | list of [CompositionHomeworkItemResponse](#compositionhomeworkitemresponse) | yes |
| `lessons` | list of [CompositionLessonItemResponse](#compositionlessonitemresponse) | yes |
| `library_items` | list of [LibrarySearchItemResponse](#librarysearchitemresponse) | yes |
| `marks` | list of [MarkSearchItemResponse](#marksearchitemresponse) | yes |
| `notebooks` | list of [NotebookSearchItemResponse](#notebooksearchitemresponse) | yes |
| `subjects` | list of [CompositionSubjectRefResponse](#compositionsubjectrefresponse) | yes |

### SharedFileItem { #sharedfileitem }

| Field | Type | Required |
|---|---|---|
| `byte_size` | integer | yes |
| `content_type` | string | yes |
| `created_at` | string (date-time) | yes |
| `id` | string (uuid) | yes |
| `name` | string | yes |
| `owner_name` | string | yes |

### SharedFilesResponse { #sharedfilesresponse }

| Field | Type | Required |
|---|---|---|
| `items` | list of [SharedFileItem](#sharedfileitem) | yes |

### StorageResponse { #storageresponse }

| Field | Type | Required |
|---|---|---|
| `expires_on` | string (date) or null | yes |
| `quota_bytes` | integer | yes |
| `term_id` | string (uuid) or null | yes |
| `used_bytes` | integer | yes |

### StudentProfileResponse { #studentprofileresponse }

| Field | Type | Required |
|---|---|---|
| `curator` | [SchedulePersonRefResponse](#schedulepersonrefresponse) or null | yes |
| `current_semester` | integer or null | yes |
| `emis_status` | string or null | yes |
| `first_name` | string | yes |
| `group` | [GroupRefResponse](#grouprefresponse) or null | yes |
| `head_student` | [SchedulePersonRefResponse](#schedulepersonrefresponse) or null | yes |
| `last_name` | string | yes |
| `login` | string or null | yes |
| `mailbox` | string or null | yes |
| `subgroup` | `1`, `2` or null | yes |
| `synced_at` | string (date-time) or null | yes |
| `user_id` | string (uuid) | yes |

### UsedBy { #usedby }

| Field | Type | Required |
|---|---|---|
| `id` | string (uuid) | yes |
| `kind` | `link`, `lesson`, `chat`, `notebook`, `excuse` | yes |
| `label` | string | yes |

### UsedByItem { #usedbyitem }

| Field | Type | Required |
|---|---|---|
| `id` | string (uuid) | yes |
| `kind` | `link`, `lesson`, `chat`, `notebook`, `excuse` | yes |
| `label` | string | yes |

### UsedByResponse { #usedbyresponse }

| Field | Type | Required |
|---|---|---|
| `id` | string (uuid) | yes |
| `kind` | `link`, `lesson`, `chat`, `notebook`, `excuse` | yes |
| `label` | string | yes |

### Widget { #widget }

| Field | Type | Required |
|---|---|---|
| `color` | string or null | no |
| `config` | object | no |
| `id` | string (uuid) | yes |
| `kind` | `timetable`, `homework`, `marks`, `exams`, `flashcards_due`, `notebook_prompt`, `attendance`, `clock_next_lesson`, `upcoming_controls`, `next_lesson`, `today_lessons`, `semester_summary`, `announcements`, `new_marks`, `alerts`, `get_started`, `library_loans`, `notebook_recents`, `flashcard_sets`, `opportunities`, `admission_deadlines`, `achievements` | yes |
| `size` | `1x1`, `1x2`, `2x1`, `2x2`, `2x4`, `4x1`, `4x2` | yes |
| `x` | integer | yes |
| `y` | integer | yes |

### WidgetResponse { #widgetresponse }

| Field | Type | Required |
|---|---|---|
| `color` | string or null | no |
| `config` | object | no |
| `id` | string (uuid) | yes |
| `kind` | `timetable`, `homework`, `marks`, `exams`, `flashcards_due`, `notebook_prompt`, `attendance`, `clock_next_lesson`, `upcoming_controls`, `next_lesson`, `today_lessons`, `semester_summary`, `announcements`, `new_marks`, `alerts`, `get_started`, `library_loans`, `notebook_recents`, `flashcard_sets`, `opportunities`, `admission_deadlines`, `achievements` | yes |
| `size` | `1x1`, `1x2`, `2x1`, `2x2`, `2x4`, `4x1`, `4x2` | yes |
| `text_color` | string or null | yes |
| `x` | integer | yes |
| `y` | integer | yes |
