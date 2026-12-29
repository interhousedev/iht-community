# Public routes

Generated from release 1.20.1. Base URL: `https://api.ihsu.uz`.

These routes need no token.

## GET /ical/{token}.ics { #get_ical_token_ics }

Get Calendar Feed.

| Parameter | In | Type | Required |
|---|---|---|---|
| `token` | path | string | yes |

Response `200`: `text/calendar`

## GET /v1/legal/documents { #get_v1_legal_documents }

List Documents.

| Parameter | In | Type | Required |
|---|---|---|---|
| `app_scope` | query | `global`, `id`, `sp`, `staff`, `admin`, `lms`, `library`, `share`, `landing`, `admission` | no |
| `locale` | query | string or null | no |

Response `200`: [LegalDocumentListOut](#legaldocumentlistout)

## GET /v1/legal/documents/{kind} { #get_v1_legal_documents_kind }

Get Document.

| Parameter | In | Type | Required |
|---|---|---|---|
| `kind` | path | `privacy`, `terms`, `biometric`, `ai`, `admission_privacy`, `admission_terms`, `admission_disclaimer` | yes |
| `app_scope` | query | `global`, `id`, `sp`, `staff`, `admin`, `lms`, `library`, `share`, `landing`, `admission` | no |
| `locale` | query | string or null | no |

Response `200`: [LegalDocumentOut](#legaldocumentout)

## GET /v1/lms/public/courses { #get_v1_lms_public_courses }

List Public Courses.

| Parameter | In | Type | Required |
|---|---|---|---|
| `query` | query | string, max length 100 or null | no |

Response `200`: list of [LearningCourseCardView](#learningcoursecardview)

## GET /v1/lms/public/courses/{course_id}/steps/{step_id} { #get_v1_lms_public_courses_course_id_steps_step_id }

Get Public Step.

| Parameter | In | Type | Required |
|---|---|---|---|
| `course_id` | path | string (uuid) | yes |
| `step_id` | path | string (uuid) | yes |
| `lang` | query | string, max length 8 or null | no |

Response `200`: [LearningStepView](#learningstepview)

## GET /v1/lms/public/courses/{slug} { #get_v1_lms_public_courses_slug }

Get Public Course.

| Parameter | In | Type | Required |
|---|---|---|---|
| `slug` | path | string | yes |
| `lang` | query | string, max length 8 or null | no |

Response `200`: [LearningGuestCoursePageView](#learningguestcoursepageview)

## GET /v1/lms/public/courses/{slug}/landing { #get_v1_lms_public_courses_slug_landing }

Get Public Course Landing.

| Parameter | In | Type | Required |
|---|---|---|---|
| `slug` | path | string | yes |
| `lang` | query | string, max length 8 or null | no |

Response `200`: [LearningLandingView](#learninglandingview)

## GET /v1/public/clubs { #get_v1_public_clubs }

List Clubs.

Response `200`: [PublicClubListOut](#publicclublistout)

## GET /v1/public/clubs/{slug} { #get_v1_public_clubs_slug }

Get Club.

| Parameter | In | Type | Required |
|---|---|---|---|
| `slug` | path | string | yes |

Response `200`: [PublicClubPageOut](#publicclubpageout)

## GET /v1/public/maintenance { #get_v1_public_maintenance }

Get Maintenance.

Response `200`: [MaintenanceResponse](#maintenanceresponse)

---

## Objects

### LearningAiReviewBlockView { #learningaireviewblockview }

| Field | Type | Required |
|---|---|---|
| `accepted_types` | list of `pdf`, `docx`, `pptx`, `image`, `text` | no |
| `criteria` | list of [LearningAiReviewCriterionView](#learningaireviewcriterionview) | no |
| `id` | string | yes |
| `instructions_public` | string | no |
| `max_submissions` | integer | yes |
| `output_template` | `review_table`, `rubric_checklist`, `strengths_cards`, `image_gallery` | yes |
| `passed` | boolean or null | no |
| `title` | string | no |
| `type` | `ai_review` | yes |

### LearningAiReviewCriterionView { #learningaireviewcriterionview }

| Field | Type | Required |
|---|---|---|
| `max_score` | number | yes |
| `name` | string | yes |

### LearningAttemptResultView { #learningattemptresultview }

| Field | Type | Required |
|---|---|---|
| `id` | string (uuid) | yes |
| `max_score` | number | yes |
| `passed` | boolean | yes |
| `review` | list of [LearningReviewItemView](#learningreviewitemview) or null | yes |
| `score` | number | yes |
| `submitted_at` | string (date-time) | yes |

### LearningBlockResultView { #learningblockresultview }

| Field | Type | Required |
|---|---|---|
| `completed` | boolean | no |
| `max_score` | number | no |
| `score` | number | no |
| `verified` | boolean | no |

### LearningCaptionTrackView { #learningcaptiontrackview }

| Field | Type | Required |
|---|---|---|
| `default` | boolean | no |
| `label` | string | yes |
| `lang` | `uz`, `ru`, `en` | yes |

### LearningCodeBlockView { #learningcodeblockview }

| Field | Type | Required |
|---|---|---|
| `graded` | boolean | no |
| `grading` | `browser`, `isolated` | no |
| `id` | string | yes |
| `instructions` | string | no |
| `json_schema` | object or null | no |
| `languages` | list of `javascript`, `sql`, `python`, `c`, `cpp`, `r`, `haskell`, `web`, `validate` | no |
| `memory_mb` | integer | yes |
| `passed` | boolean | no |
| `result` | [LearningBlockResultView](#learningblockresultview) or null | no |
| `runtime` | `javascript`, `sql`, `python`, `c`, `cpp`, `r`, `haskell`, `web`, `validate` | yes |
| `starter` | string | no |
| `stdin_sample` | string | no |
| `tests` | list of [LearningCodeTestView](#learningcodetestview) | no |
| `time_limit_ms` | integer | yes |
| `type` | `code` | yes |
| `validate_format` | `yaml`, `json`, `toml`, `ini` or null | no |
| `variants` | object | no |
| `web_files` | [LearningWebFilesView](#learningwebfilesview) or null | no |

### LearningCodeTestView { #learningcodetestview }

| Field | Type | Required |
|---|---|---|
| `code` | string | no |
| `expected_stdout` | string | no |
| `hidden` | boolean | no |
| `id` | string | yes |
| `name` | string | no |
| `stdin` | string | no |

### LearningCodeVariantView { #learningcodevariantview }

| Field | Type | Required |
|---|---|---|
| `starter_code` | string | no |
| `tests` | list of [LearningCodeTestView](#learningcodetestview) | no |

### LearningContactView { #learningcontactview }

| Field | Type | Required |
|---|---|---|
| `name` | string | yes |
| `telegram` | string or null | no |

### LearningCourseCardView { #learningcoursecardview }

| Field | Type | Required |
|---|---|---|
| `accent_color` | string or null | no |
| `access` | `public`, `signed_in`, `students`, `chosen` | no |
| `can_enrol` | boolean | no |
| `cover_file_id` | string (uuid) or null | no |
| `cover_url` | string or null | yes |
| `description` | string | yes |
| `enrolled` | boolean | no |
| `first_step_id` | string (uuid) or null | no |
| `id` | string (uuid) | yes |
| `locked` | boolean | no |
| `progress_pct` | integer or null | yes |
| `slug` | string | yes |
| `steps_count` | integer | yes |
| `summary` | string | no |
| `title` | string | yes |
| `updated_at` | string (date-time) or null | yes |
| `visibility` | `public`, `invite` | yes |

### LearningExamBlockView { #learningexamblockview }

| Field | Type | Required |
|---|---|---|
| `allow_back` | boolean | no |
| `break_sec` | integer | no |
| `calculator` | `none`, `scientific`, `graphing`, `desmos` | yes |
| `directions` | string | no |
| `id` | string | yes |
| `kind` | `sat`, `ap`, `custom` | yes |
| `max_attempts` | integer | no |
| `passed` | boolean | no |
| `reference_sheet` | string | no |
| `result` | [LearningBlockResultView](#learningblockresultview) or null | no |
| `results` | `full`, `score`, `none` | no |
| `scaling` | [LearningExamScalingView](#learningexamscalingview) or null | no |
| `sections` | list of [LearningExamSectionView](#learningexamsectionview) | no |
| `shuffle_options` | boolean | no |
| `shuffle_questions` | boolean | no |
| `template_params` | object | no |
| `title` | string | no |
| `type` | `exam` | yes |

### LearningExamModuleView { #learningexammoduleview }

| Field | Type | Required |
|---|---|---|
| `id` | string | yes |
| `questions_count` | integer | yes |
| `time_limit_sec` | integer | yes |
| `title` | string | no |

### LearningExamScalingView { #learningexamscalingview }

| Field | Type | Required |
|---|---|---|
| `max_score` | integer | yes |
| `min_score` | integer | yes |

### LearningExamSectionView { #learningexamsectionview }

| Field | Type | Required |
|---|---|---|
| `adaptive` | boolean | no |
| `id` | string | yes |
| `modules` | list of [LearningExamModuleView](#learningexammoduleview) | no |
| `title` | string | no |

### LearningFlashcardsBlockView { #learningflashcardsblockview }

| Field | Type | Required |
|---|---|---|
| `cards_count` | integer | yes |
| `due` | integer | yes |
| `id` | string | yes |
| `passed` | boolean | no |
| `type` | `flashcards` | yes |

### LearningGuestCoursePageView { #learningguestcoursepageview }

| Field | Type | Required |
|---|---|---|
| `accent_color` | string or null | no |
| `access` | `public`, `signed_in`, `students`, `chosen` | no |
| `can_edit` | boolean | yes |
| `can_enrol` | boolean | no |
| `changed_since_last_visit` | list of string (uuid) | yes |
| `contact` | [LearningContactView](#learningcontactview) or null | no |
| `continue_step_id` | string (uuid) or null | no |
| `cover_file_id` | string (uuid) or null | no |
| `cover_url` | string or null | yes |
| `description` | string | yes |
| `enrolled` | boolean | yes |
| `enrolled_via` | string or null | no |
| `first_step_id` | string (uuid) or null | no |
| `id` | string (uuid) | yes |
| `languages` | list of string | no |
| `locked` | boolean | no |
| `outline` | list of [LearningOutlineSectionView](#learningoutlinesectionview) | yes |
| `points_earned` | number or null | no |
| `points_total` | number | no |
| `progress_pct` | integer or null | yes |
| `slug` | string | yes |
| `staff` | list of [LearningGuestStaffItemView](#learninggueststaffitemview) | yes |
| `steps_completed` | integer or null | no |
| `steps_count` | integer | yes |
| `summary` | string | no |
| `title` | string | yes |
| `updated_at` | string (date-time) or null | yes |
| `visibility` | `public`, `invite` | yes |

### LearningGuestStaffItemView { #learninggueststaffitemview }

| Field | Type | Required |
|---|---|---|
| `name` | string | yes |
| `position` | integer | yes |

### LearningH5PBlockView { #learningh5pblockview }

| Field | Type | Required |
|---|---|---|
| `id` | string | yes |
| `main_library` | string | no |
| `package_id` | string | yes |
| `passed` | boolean | no |
| `passing_score_pct` | number | no |
| `result` | [LearningBlockResultView](#learningblockresultview) or null | no |
| `title` | string | no |
| `type` | `h5p` | yes |

### LearningHtmlBlockView { #learninghtmlblockview }

| Field | Type | Required |
|---|---|---|
| `allow_fullscreen` | boolean | no |
| `allowed_sources` | list of string | no |
| `embed_url` | string | no |
| `entry` | string | no |
| `frame_origin` | string | no |
| `graded` | boolean | no |
| `height_px` | integer | yes |
| `id` | string | yes |
| `open_url` | string | no |
| `package_id` | string | no |
| `passed` | boolean | no |
| `result` | [LearningBlockResultView](#learningblockresultview) or null | no |
| `source` | `upload`, `embed` | no |
| `title` | string | no |
| `type` | `html` | yes |

### LearningInteractionAnswerView { #learninginteractionanswerview }

| Field | Type | Required |
|---|---|---|
| `correct` | boolean | yes |
| `option_ids` | list of string | yes |

### LearningInteractionOptionView { #learninginteractionoptionview }

| Field | Type | Required |
|---|---|---|
| `id` | string | yes |
| `text` | string | yes |

### LearningInteractionView { #learninginteractionview }

| Field | Type | Required |
|---|---|---|
| `at_sec` | number | yes |
| `id` | string | yes |
| `kind` | `question`, `note`, `link` | yes |
| `multiple` | boolean | no |
| `options` | list of [LearningInteractionOptionView](#learninginteractionoptionview) | no |
| `pause` | boolean | no |
| `points` | number | no |
| `required` | boolean | no |
| `text` | string | no |
| `url` | string | no |

### LearningInteractiveVideoBlockView { #learninginteractivevideoblockview }

| Field | Type | Required |
|---|---|---|
| `answers` | object | no |
| `caption` | string | no |
| `captions` | list of [LearningVideoCaptionView](#learningvideocaptionview) | no |
| `file_id` | string or null | no |
| `id` | string | yes |
| `interactions` | list of [LearningInteractionView](#learninginteractionview) | no |
| `passed` | boolean | no |
| `result` | [LearningBlockResultView](#learningblockresultview) or null | no |
| `source` | `link`, `upload` | yes |
| `transcripts` | list of [LearningVideoTranscriptView](#learningvideotranscriptview) | no |
| `type` | `interactive_video` | yes |
| `url` | string | yes |

### LearningLandingAuthorView { #learninglandingauthorview }

| Field | Type | Required |
|---|---|---|
| `role` | string | yes |
| `user` | [LearningPersonRefView](#learningpersonrefview) | yes |

### LearningLandingBadgeView { #learninglandingbadgeview }

| Field | Type | Required |
|---|---|---|
| `description` | string | yes |
| `id` | string (uuid) | yes |
| `image_url` | string or null | yes |
| `requirement` | string | yes |
| `title` | string | yes |

### LearningLandingEnrolmentView { #learninglandingenrolmentview }

| Field | Type | Required |
|---|---|---|
| `can_enrol` | boolean | yes |
| `ends_at` | string (date-time) or null | yes |
| `enrolled` | boolean | yes |
| `open` | boolean | yes |
| `starts_at` | string (date-time) or null | yes |

### LearningLandingSectionView { #learninglandingsectionview }

| Field | Type | Required |
|---|---|---|
| `steps` | list of [LearningLandingStepView](#learninglandingstepview) | yes |
| `title` | string | yes |

### LearningLandingStepView { #learninglandingstepview }

| Field | Type | Required |
|---|---|---|
| `title` | string | yes |

### LearningLandingTierView { #learninglandingtierview }

| Field | Type | Required |
|---|---|---|
| `key` | string | yes |
| `label` | string | yes |
| `min_pct` | integer or null | yes |
| `require_optional` | boolean | yes |

### LearningLandingView { #learninglandingview }

| Field | Type | Required |
|---|---|---|
| `accent_color` | string or null | yes |
| `audience` | list of string | yes |
| `authors` | list of [LearningLandingAuthorView](#learninglandingauthorview) | yes |
| `badges` | list of [LearningLandingBadgeView](#learninglandingbadgeview) | no |
| `banner_file_id` | string (uuid) or null | yes |
| `banner_url` | string or null | yes |
| `certificate_tiers` | list of [LearningLandingTierView](#learninglandingtierview) | no |
| `cover_file_id` | string (uuid) or null | yes |
| `cover_url` | string or null | yes |
| `description` | string | yes |
| `duration_weeks` | integer or null | yes |
| `enrolment` | [LearningLandingEnrolmentView](#learninglandingenrolmentview) | yes |
| `friendly_name` | string or null | yes |
| `id` | string (uuid) | yes |
| `language` | string | yes |
| `level` | string or null | yes |
| `outcomes` | list of string | yes |
| `preview` | boolean | yes |
| `publish_state` | string | yes |
| `requirements` | list of string | yes |
| `slug` | string | yes |
| `summary` | string | yes |
| `syllabus` | list of [LearningLandingSectionView](#learninglandingsectionview) | yes |
| `tags` | list of string | yes |
| `title` | string | yes |
| `workload_hours_per_week` | integer or null | yes |

### LearningOutlineSectionView { #learningoutlinesectionview }

| Field | Type | Required |
|---|---|---|
| `id` | string | yes |
| `steps` | list of [LearningOutlineStepView](#learningoutlinestepview) | yes |
| `title` | string | yes |

### LearningOutlineStepView { #learningoutlinestepview }

| Field | Type | Required |
|---|---|---|
| `access` | `public`, `signed_in`, `students`, `chosen` | no |
| `badge` | `new`, `changed` or null | no |
| `completed` | boolean or null | no |
| `estimated_minutes` | integer or null | no |
| `kind` | string or null | no |
| `lock_reason` | `access`, `mastery` or null | no |
| `locked` | boolean | no |
| `points_earned` | number or null | no |
| `points_total` | number | no |
| `step_id` | string (uuid) | yes |
| `title` | string | yes |

### LearningPersonRefView { #learningpersonrefview }

| Field | Type | Required |
|---|---|---|
| `first_name` | string | yes |
| `id` | string (uuid) | yes |
| `last_name` | string | yes |

### LearningQuizBlockView { #learningquizblockview }

| Field | Type | Required |
|---|---|---|
| `best` | [LearningAttemptResultView](#learningattemptresultview) or null | yes |
| `id` | string | yes |
| `last_attempt_id` | string (uuid) or null | no |
| `open_attempt_id` | string (uuid) or null | yes |
| `passed` | boolean | no |
| `points_earned` | number | no |
| `points_total` | number | no |
| `rules` | [LearningQuizRulesView](#learningquizrulesview) | yes |
| `type` | `test` | yes |

### LearningQuizRulesView { #learningquizrulesview }

| Field | Type | Required |
|---|---|---|
| `attempts_left` | integer or null | yes |
| `passing_score_pct` | number | yes |
| `questions` | integer | yes |
| `time_limit_sec` | integer or null | yes |

### LearningReviewItemView { #learningreviewitemview }

| Field | Type | Required |
|---|---|---|
| `correct` | boolean | yes |
| `correct_answer` | object or null | no |
| `explanation` | string or null | no |
| `question_id` | string | yes |

### LearningStepView { #learningstepview }

| Field | Type | Required |
|---|---|---|
| `blocks` | list of [LearningTextBlockView](#learningtextblockview) or [LearningVideoBlockView](#learningvideoblockview) or [LearningQuizBlockView](#learningquizblockview) or [LearningFlashcardsBlockView](#learningflashcardsblockview) or [LearningH5PBlockView](#learningh5pblockview) or [LearningInteractiveVideoBlockView](#learninginteractivevideoblockview) or [LearningExamBlockView](#learningexamblockview) or [LearningCodeBlockView](#learningcodeblockview) or [LearningHtmlBlockView](#learninghtmlblockview) or [LearningAiReviewBlockView](#learningaireviewblockview) | yes |
| `blocks_passed` | integer | no |
| `blocks_total` | integer | no |
| `completed` | boolean | yes |
| `points_earned` | number | no |
| `points_total` | number | no |
| `preview` | boolean | yes |
| `revision_id` | string (uuid) | yes |
| `step_id` | string (uuid) | yes |
| `title` | string | yes |

### LearningTextBlockView { #learningtextblockview }

| Field | Type | Required |
|---|---|---|
| `html` | string | yes |
| `id` | string | yes |
| `passed` | boolean | no |
| `type` | `text` | yes |

### LearningVideoBlockView { #learningvideoblockview }

| Field | Type | Required |
|---|---|---|
| `caption` | string | no |
| `captions` | list of [LearningCaptionTrackView](#learningcaptiontrackview) | no |
| `file_id` | string or null | no |
| `id` | string | yes |
| `passed` | boolean | no |
| `source` | `link`, `upload` | yes |
| `type` | `video` | yes |
| `url` | string | yes |

### LearningVideoCaptionView { #learningvideocaptionview }

| Field | Type | Required |
|---|---|---|
| `default` | boolean | no |
| `file_id` | string or null | no |
| `label` | string | yes |
| `lang` | `uz`, `ru`, `en` | yes |
| `url` | string | no |

### LearningVideoTranscriptView { #learningvideotranscriptview }

| Field | Type | Required |
|---|---|---|
| `file_id` | string or null | no |
| `lang` | `uz`, `ru`, `en` | yes |
| `text` | string | no |

### LearningWebFilesView { #learningwebfilesview }

| Field | Type | Required |
|---|---|---|
| `css` | string | no |
| `html` | string | no |
| `js` | string | no |

### LegalDocumentListOut { #legaldocumentlistout }

| Field | Type | Required |
|---|---|---|
| `items` | list of [LegalDocumentOut](#legaldocumentout) | yes |

### LegalDocumentOut { #legaldocumentout }

| Field | Type | Required |
|---|---|---|
| `announcement` | string or null | yes |
| `app_scope` | `global`, `id`, `sp`, `staff`, `admin`, `lms`, `library`, `share`, `landing`, `admission` | yes |
| `body_markdown` | string | yes |
| `kind` | `privacy`, `terms`, `biometric`, `ai`, `admission_privacy`, `admission_terms`, `admission_disclaimer` | yes |
| `locale` | string | yes |
| `published_at` | string (date-time) or null | yes |
| `title` | string | yes |
| `version` | integer | yes |

### MaintenanceResponse { #maintenanceresponse }

| Field | Type | Required |
|---|---|---|
| `active` | boolean | yes |
| `moved` | boolean | yes |
| `since` | string (date-time) or null | yes |
| `target_url` | string or null | yes |

### PublicClubListOut { #publicclublistout }

| Field | Type | Required |
|---|---|---|
| `captcha_site_key` | string | yes |
| `items` | list of [PublicClubOut](#publicclubout) | yes |

### PublicClubOut { #publicclubout }

| Field | Type | Required |
|---|---|---|
| `contact_enabled` | boolean | yes |
| `description` | string | yes |
| `id` | string | yes |
| `join_policy` | string | yes |
| `logo_url` | string or null | yes |
| `name` | any | yes |
| `slug` | string | yes |

### PublicClubPageOut { #publicclubpageout }

| Field | Type | Required |
|---|---|---|
| `captcha_site_key` | string | yes |
| `contact_enabled` | boolean | yes |
| `description` | string | yes |
| `id` | string | yes |
| `join_policy` | string | yes |
| `logo_url` | string or null | yes |
| `name` | any | yes |
| `slug` | string | yes |
| `team` | list of [PublicTeamMemberOut](#publicteammemberout) | yes |

### PublicTeamMemberOut { #publicteammemberout }

| Field | Type | Required |
|---|---|---|
| `bio` | any | yes |
| `name` | string | yes |
| `photo_url` | string or null | yes |
| `position` | any | yes |
