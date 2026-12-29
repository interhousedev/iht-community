# Library and flash cards

Generated from release 1.20.1. Base URL: `https://api.ihsu.uz`.

Send `Authorization: Bearer <TOKEN>`. `GET` needs `me:read`. Every other method needs `me:write`. Some routes also need a role, for example student.

## GET /v1/me/flashcard-sets { #get_v1_me_flashcard_sets }

List Sets.

Response `200`: list of [SetItemResponse](#setitemresponse)

## POST /v1/me/flashcard-sets { #post_v1_me_flashcard_sets }

Create Set.

Body (`application/json`): [CreateSetBody](#createsetbody)

Response `200`: [SetDetailResponse](#setdetailresponse)

## POST /v1/me/flashcard-sets/copy { #post_v1_me_flashcard_sets_copy }

Copy From Share.

Body (`application/json`): [CopyBody](#copybody)

Response `200`: [SetDetailResponse](#setdetailresponse)

## POST /v1/me/flashcard-sets/merge { #post_v1_me_flashcard_sets_merge }

Merge Sets.

Body (`application/json`): [MergeSetsBody](#mergesetsbody)

Response `200`: [MergedSetResponse](#mergedsetresponse)

## GET /v1/me/flashcard-sets/stats { #get_v1_me_flashcard_sets_stats }

Get Review Stats.

| Parameter | In | Type | Required |
|---|---|---|---|
| `set_id` | query | string (uuid) or null | no |
| `year` | query | integer, min 2000, max 2100 or null | no |

Response `200`: [ReviewStatsResponse](#reviewstatsresponse)

## DELETE /v1/me/flashcard-sets/{set_id} { #delete_v1_me_flashcard_sets_set_id }

Delete Set.

| Parameter | In | Type | Required |
|---|---|---|---|
| `set_id` | path | string (uuid) | yes |

Response `204`: no body.

## GET /v1/me/flashcard-sets/{set_id} { #get_v1_me_flashcard_sets_set_id }

Get Set.

| Parameter | In | Type | Required |
|---|---|---|---|
| `set_id` | path | string (uuid) | yes |

Response `200`: [SetDetailResponse](#setdetailresponse)

## PATCH /v1/me/flashcard-sets/{set_id} { #patch_v1_me_flashcard_sets_set_id }

Update Set.

| Parameter | In | Type | Required |
|---|---|---|---|
| `set_id` | path | string (uuid) | yes |

Body (`application/json`): [UpdateSetBody](#updatesetbody)

Response `200`: [SetDetailResponse](#setdetailresponse)

## GET /v1/me/flashcard-sets/{set_id}/card-stats { #get_v1_me_flashcard_sets_set_id_card_stats }

Get Card Stats.

| Parameter | In | Type | Required |
|---|---|---|---|
| `set_id` | path | string (uuid) | yes |

Response `200`: list of [CardStatsResponse](#cardstatsresponse)

## POST /v1/me/flashcard-sets/{set_id}/cards { #post_v1_me_flashcard_sets_set_id_cards }

Add Cards.

| Parameter | In | Type | Required |
|---|---|---|---|
| `set_id` | path | string (uuid) | yes |

Body (`application/json`): [AddCardsBody](#addcardsbody)

Response `200`: [SetDetailResponse](#setdetailresponse)

## PUT /v1/me/flashcard-sets/{set_id}/cards { #put_v1_me_flashcard_sets_set_id_cards }

Replace Cards.

| Parameter | In | Type | Required |
|---|---|---|---|
| `set_id` | path | string (uuid) | yes |

Body (`application/json`): [ReplaceCardsBody](#replacecardsbody)

Response `200`: [SetDetailResponse](#setdetailresponse)

## GET /v1/me/flashcard-sets/{set_id}/study { #get_v1_me_flashcard_sets_set_id_study }

Study Next.

| Parameter | In | Type | Required |
|---|---|---|---|
| `set_id` | path | string (uuid) | yes |

Response `200`: [StudyNextResponse](#studynextresponse)

## POST /v1/me/flashcard-sets/{set_id}/study/restart { #post_v1_me_flashcard_sets_set_id_study_restart }

Restart Study.

| Parameter | In | Type | Required |
|---|---|---|---|
| `set_id` | path | string (uuid) | yes |

Response `200`: [StudyNextResponse](#studynextresponse)

## DELETE /v1/me/flashcards/{card_id} { #delete_v1_me_flashcards_card_id }

Delete Card.

| Parameter | In | Type | Required |
|---|---|---|---|
| `card_id` | path | string (uuid) | yes |

Response `204`: no body.

## PATCH /v1/me/flashcards/{card_id} { #patch_v1_me_flashcards_card_id }

Update Card.

| Parameter | In | Type | Required |
|---|---|---|---|
| `card_id` | path | string (uuid) | yes |

Body (`application/json`): [UpdateCardBody](#updatecardbody)

Response `200`: [CardResponse](#cardresponse)

## POST /v1/me/flashcards/{card_id}/review { #post_v1_me_flashcards_card_id_review }

Review Card.

| Parameter | In | Type | Required |
|---|---|---|---|
| `card_id` | path | string (uuid) | yes |

Body (`application/json`): [ReviewBody](#reviewbody)

Response `200`: [StudyNextResponse](#studynextresponse)

## GET /v1/me/lessons/{lesson_id}/item-refs { #get_v1_me_lessons_lesson_id_item_refs }

Get Lesson Item Refs.

| Parameter | In | Type | Required |
|---|---|---|---|
| `lesson_id` | path | string (uuid) | yes |

Response `200`: list of [LessonItemRefResponse](#lessonitemrefresponse)

## GET /v1/me/library { #get_v1_me_library }

Get Me Library.

| Parameter | In | Type | Required |
|---|---|---|---|
| `Accept-Language` | header | string or null | no |

Response `200`: [MeLibraryResponse](#melibraryresponse)

## GET /v1/me/library/annotations { #get_v1_me_library_annotations }

List Annotations.

| Parameter | In | Type | Required |
|---|---|---|---|
| `item_id` | query | string (uuid) or null | no |
| `kind` | query | `highlight`, `note`, `bookmark` or null | no |
| `color` | query | `yellow`, `green`, `blue`, `pink` or null | no |
| `q` | query | string, max length 200 or null | no |
| `cursor` | query | string or null | no |
| `limit` | query | integer, min 1, max 100 | no |

Response `200`: [Page_AnnotationResponse_](#page_annotationresponse_)

## POST /v1/me/library/annotations { #post_v1_me_library_annotations }

Create Annotation.

Body (`application/json`): [AnnotationInput](#annotationinput)

Response `201`: [AnnotationResponse](#annotationresponse)

## GET /v1/me/library/annotations/export { #get_v1_me_library_annotations_export }

Export Annotations.

| Parameter | In | Type | Required |
|---|---|---|---|
| `item_id` | query | string (uuid) or null | no |

Response `200`: `application/json`

## POST /v1/me/library/annotations/sync { #post_v1_me_library_annotations_sync }

Sync Annotations.

Body (`application/json`): [AnnotationsSyncBody](#annotationssyncbody)

Response `200`: [AnnotationsSyncResponse](#annotationssyncresponse)

## DELETE /v1/me/library/annotations/{annotation_id} { #delete_v1_me_library_annotations_annotation_id }

Delete Annotation.

| Parameter | In | Type | Required |
|---|---|---|---|
| `annotation_id` | path | string (uuid) | yes |

Response `204`: no body.

## PATCH /v1/me/library/annotations/{annotation_id} { #patch_v1_me_library_annotations_annotation_id }

Update Annotation.

| Parameter | In | Type | Required |
|---|---|---|---|
| `annotation_id` | path | string (uuid) | yes |

Body (`application/json`): [AnnotationPatchBody](#annotationpatchbody)

Response `200`: [AnnotationResponse](#annotationresponse)

## GET /v1/me/library/markup/{item_id} { #get_v1_me_library_markup_item_id }

Get Markup.

| Parameter | In | Type | Required |
|---|---|---|---|
| `item_id` | path | string (uuid) | yes |

Response `200`: [MarkupResponse](#markupresponse)

## PUT /v1/me/library/markup/{item_id} { #put_v1_me_library_markup_item_id }

Save Markup.

| Parameter | In | Type | Required |
|---|---|---|---|
| `item_id` | path | string (uuid) | yes |

Body (`application/json`): [MarkupBody](#markupbody)

Response `200`: [MarkupResponse](#markupresponse)

## PUT /v1/me/library/progress/{item_id} { #put_v1_me_library_progress_item_id }

Save Progress.

| Parameter | In | Type | Required |
|---|---|---|---|
| `item_id` | path | string (uuid) | yes |

Body (`application/json`): [ProgressBody](#progressbody)

Response `204`: no body.

## GET /v1/me/library/shelf { #get_v1_me_library_shelf }

List Shelf.

| Parameter | In | Type | Required |
|---|---|---|---|
| `state` | query | `want`, `reading`, `done` or null | no |
| `cursor` | query | string or null | no |
| `limit` | query | integer, min 1, max 100 | no |
| `Accept-Language` | header | string or null | no |

Response `200`: [Page_ShelfEntryResponse_](#page_shelfentryresponse_)

## DELETE /v1/me/library/shelf/{item_id} { #delete_v1_me_library_shelf_item_id }

Remove Shelf Entry.

| Parameter | In | Type | Required |
|---|---|---|---|
| `item_id` | path | string (uuid) | yes |

Response `204`: no body.

## PUT /v1/me/library/shelf/{item_id} { #put_v1_me_library_shelf_item_id }

Put Shelf Entry.

| Parameter | In | Type | Required |
|---|---|---|---|
| `item_id` | path | string (uuid) | yes |
| `Accept-Language` | header | string or null | no |

Body (`application/json`): [ShelfBody](#shelfbody)

Response `200`: [ShelfEntryResponse](#shelfentryresponse)

## GET /v1/me/library/suggestions { #get_v1_me_library_suggestions }

List My Suggestions.

Response `200`: [MySuggestionsResponse](#mysuggestionsresponse)

## GET /v1/me/library/uploads { #get_v1_me_library_uploads }

List My Uploads.

| Parameter | In | Type | Required |
|---|---|---|---|
| `status` | query | `draft`, `pending_review`, `changes_requested`, `published`, `held`, `rejected`, `unpublished`, `gone` or null | no |
| `cursor` | query | string, max length 500 or null | no |
| `limit` | query | integer, min 1, max 100 | no |
| `Accept-Language` | header | string or null | no |

Response `200`: [Page_UploadRowResponse_](#page_uploadrowresponse_)

---

## Objects

### AddCardsBody { #addcardsbody }

| Field | Type | Required |
|---|---|---|
| `cards` | list of [CardBody](#cardbody) | yes |

### AnnotationInput { #annotationinput }

| Field | Type | Required |
|---|---|---|
| `client_id` | string (uuid) | yes |
| `color` | `yellow`, `green`, `blue`, `pink` | yes |
| `file_id` | string (uuid) | yes |
| `item_id` | string (uuid) | yes |
| `kind` | `highlight`, `note`, `bookmark` | yes |
| `locator` | object | yes |
| `note` | string or null | no |
| `quote` | string or null | no |

### AnnotationPatchBody { #annotationpatchbody }

| Field | Type | Required |
|---|---|---|
| `color` | `yellow`, `green`, `blue`, `pink` or null | no |
| `note` | string or null | no |

### AnnotationResponse { #annotationresponse }

| Field | Type | Required |
|---|---|---|
| `client_id` | string (uuid) | yes |
| `color` | `yellow`, `green`, `blue`, `pink` | yes |
| `file_id` | string (uuid) | yes |
| `id` | string (uuid) | yes |
| `item_id` | string (uuid) | yes |
| `kind` | `highlight`, `note`, `bookmark` | yes |
| `locator` | object | yes |
| `note` | string or null | yes |
| `quote` | string or null | yes |
| `updated_at` | string (date-time) | yes |

### AnnotationsSyncBody { #annotationssyncbody }

| Field | Type | Required |
|---|---|---|
| `deletes` | list of string (uuid) | no |
| `upserts` | list of [AnnotationInput](#annotationinput) | no |

### AnnotationsSyncResponse { #annotationssyncresponse }

| Field | Type | Required |
|---|---|---|
| `items` | list of [AnnotationResponse](#annotationresponse) | yes |

### CardBody { #cardbody }

| Field | Type | Required |
|---|---|---|
| `back` | string, min length 1, max length 2000 | yes |
| `front` | string, min length 1, max length 2000 | yes |
| `hardness` | `easy`, `medium`, `hard` | no |

### CardResponse { #cardresponse }

| Field | Type | Required |
|---|---|---|
| `back` | string | yes |
| `due_at` | string (date-time) or null | yes |
| `front` | string | yes |
| `hardness` | `easy`, `medium`, `hard` | yes |
| `id` | string (uuid) | yes |
| `position` | integer | yes |
| `state` | string | yes |

### CardStatsResponse { #cardstatsresponse }

| Field | Type | Required |
|---|---|---|
| `attempts` | integer | yes |
| `card_id` | string (uuid) | yes |
| `correct` | integer | yes |
| `front` | string | yes |
| `hardness` | `easy`, `medium`, `hard` | yes |
| `incorrect` | integer | yes |
| `last_studied_at` | string (date-time) or null | yes |

### CardWithIdBody { #cardwithidbody }

| Field | Type | Required |
|---|---|---|
| `back` | string, min length 1, max length 2000 | yes |
| `front` | string, min length 1, max length 2000 | yes |
| `hardness` | `easy`, `medium`, `hard` or null | no |
| `id` | string (uuid) or null | no |

### CopyBody { #copybody }

| Field | Type | Required |
|---|---|---|
| `share_slug` | string, min length 1, max length 64 | yes |

### CountsResponse { #countsresponse }

| Field | Type | Required |
|---|---|---|
| `learning` | integer | yes |
| `new` | integer | yes |
| `review` | integer | yes |

### CreateSetBody { #createsetbody }

| Field | Type | Required |
|---|---|---|
| `cards` | list of [CardBody](#cardbody) | yes |
| `description` | string, max length 1000 or null | no |
| `title` | string, min length 1, max length 200 | yes |

### DayCountResponse { #daycountresponse }

| Field | Type | Required |
|---|---|---|
| `count` | integer | yes |
| `date` | string (date) | yes |

### IntervalsResponse { #intervalsresponse }

| Field | Type | Required |
|---|---|---|
| `again` | string | yes |
| `easy` | string | yes |
| `hard` | string | yes |
| `medium` | string | yes |

### ItemRefTitle { #itemreftitle }

| Field | Type | Required |
|---|---|---|
| `id` | string (uuid) | yes |
| `title` | string | yes |

### LessonItemRefResponse { #lessonitemrefresponse }

| Field | Type | Required |
|---|---|---|
| `item` | [ItemRefTitle](#itemreftitle) | yes |
| `page_from` | integer or null | yes |
| `page_to` | integer or null | yes |
| `section_label` | string | yes |

### MarkupBody { #markupbody }

| Field | Type | Required |
|---|---|---|
| `file_id` | string (uuid) | yes |
| `pages` | object | no |

### MarkupResponse { #markupresponse }

| Field | Type | Required |
|---|---|---|
| `file_id` | string (uuid) or null | yes |
| `item_id` | string (uuid) | yes |
| `pages` | object | yes |
| `updated_at` | string (date-time) or null | yes |

### MarkupShapeSchema { #markupshapeschema }

| Field | Type | Required |
|---|---|---|
| `color` | string, max length 7 | yes |
| `id` | string, min length 1, max length 64 | yes |
| `points` | list of list of number | yes |
| `tool` | `pen`, `pencil`, `highlighter`, `rect`, `ellipse`, `line`, `arrow` | yes |
| `width` | number | yes |

### MeLibraryResponse { #melibraryresponse }

| Field | Type | Required |
|---|---|---|
| `continue` | list of object | yes |
| `offline` | [OfflineLimits](#offlinelimits) | yes |
| `shelf_counts` | object | yes |

### MergeSetsBody { #mergesetsbody }

| Field | Type | Required |
|---|---|---|
| `description` | string, max length 1000 or null | no |
| `set_ids` | list of string (uuid) | yes |
| `title` | string, min length 1, max length 200 | yes |

### MergedSetResponse { #mergedsetresponse }

| Field | Type | Required |
|---|---|---|
| `duplicates_skipped` | integer | yes |
| `set` | [SetDetailResponse](#setdetailresponse) | yes |

### MySuggestionResponse { #mysuggestionresponse }

| Field | Type | Required |
|---|---|---|
| `created_at` | string (date-time) | yes |
| `decided_at` | string (date-time) or null | yes |
| `id` | string (uuid) | yes |
| `item_id` | string (uuid) or null | yes |
| `reason` | string or null | yes |
| `status` | `new`, `accepted`, `declined` | yes |
| `title` | string | yes |

### MySuggestionsResponse { #mysuggestionsresponse }

| Field | Type | Required |
|---|---|---|
| `items` | list of [MySuggestionResponse](#mysuggestionresponse) | yes |

### OfflineLimits { #offlinelimits }

| Field | Type | Required |
|---|---|---|
| `max_bytes` | integer | yes |
| `max_items` | integer | yes |

### Page_AnnotationResponse_ { #page_annotationresponse_ }

| Field | Type | Required |
|---|---|---|
| `items` | list of [AnnotationResponse](#annotationresponse) | yes |
| `next_cursor` | string or null | no |

### Page_ShelfEntryResponse_ { #page_shelfentryresponse_ }

| Field | Type | Required |
|---|---|---|
| `items` | list of [ShelfEntryResponse](#shelfentryresponse) | yes |
| `next_cursor` | string or null | no |

### Page_UploadRowResponse_ { #page_uploadrowresponse_ }

| Field | Type | Required |
|---|---|---|
| `items` | list of [UploadRowResponse](#uploadrowresponse) | yes |
| `next_cursor` | string or null | no |

### ProgressBody { #progressbody }

| Field | Type | Required |
|---|---|---|
| `client_ts` | string (date-time) | yes |
| `file_id` | string (uuid) | yes |
| `locator` | object | yes |
| `percent` | number | yes |
| `seconds_read` | integer or null | no |

### ReplaceCardsBody { #replacecardsbody }

| Field | Type | Required |
|---|---|---|
| `cards` | list of [CardWithIdBody](#cardwithidbody) | yes |

### ReviewBody { #reviewbody }

| Field | Type | Required |
|---|---|---|
| `duration_ms` | integer, min 0.0, max 3600000.0 or null | no |
| `rating` | `again`, `hard`, `medium`, `easy` | yes |

### ReviewStatsResponse { #reviewstatsresponse }

| Field | Type | Required |
|---|---|---|
| `current_streak` | integer | yes |
| `daily_average` | number | yes |
| `days` | list of [DayCountResponse](#daycountresponse) | yes |
| `days_learned_percent` | number | yes |
| `days_studied` | integer | yes |
| `first_review_date` | string (date) or null | yes |
| `longest_streak` | integer | yes |
| `set_id` | string (uuid) or null | yes |
| `today_count` | integer | yes |
| `today_seconds` | integer | yes |
| `total_reviews` | integer | yes |
| `year` | integer | yes |

### SetDetailResponse { #setdetailresponse }

| Field | Type | Required |
|---|---|---|
| `card_count` | integer | yes |
| `cards` | list of [CardResponse](#cardresponse) | yes |
| `description` | string or null | yes |
| `due_count` | integer | yes |
| `due_today` | integer | yes |
| `id` | string (uuid) | yes |
| `learning_count` | integer | yes |
| `new_count` | integer | yes |
| `new_per_day` | integer | yes |
| `new_today` | integer | yes |
| `reviews_per_day` | integer | yes |
| `shuffle` | boolean | yes |
| `source` | `manual`, `ai`, `mcp`, `copied` | yes |
| `title` | string | yes |

### SetItemResponse { #setitemresponse }

| Field | Type | Required |
|---|---|---|
| `card_count` | integer | yes |
| `description` | string or null | yes |
| `due_count` | integer | yes |
| `due_today` | integer | yes |
| `id` | string (uuid) | yes |
| `learning_count` | integer | yes |
| `new_count` | integer | yes |
| `new_today` | integer | yes |
| `source` | `manual`, `ai`, `mcp`, `copied` | yes |
| `title` | string | yes |

### ShelfBody { #shelfbody }

| Field | Type | Required |
|---|---|---|
| `state` | `want`, `reading`, `done` | yes |

### ShelfEntryResponse { #shelfentryresponse }

| Field | Type | Required |
|---|---|---|
| `finished_at` | string (date-time) or null | yes |
| `item` | object | yes |
| `removed` | boolean | yes |
| `state` | `want`, `reading`, `done` | yes |
| `updated_at` | string (date-time) | yes |

### StudyCardResponse { #studycardresponse }

| Field | Type | Required |
|---|---|---|
| `back` | string | yes |
| `front` | string | yes |
| `id` | string (uuid) | yes |
| `state` | string | yes |

### StudyNextResponse { #studynextresponse }

| Field | Type | Required |
|---|---|---|
| `card` | [StudyCardResponse](#studycardresponse) or null | yes |
| `counts` | [CountsResponse](#countsresponse) | yes |
| `done_for_today` | boolean | yes |
| `intervals` | [IntervalsResponse](#intervalsresponse) or null | yes |
| `practice` | boolean | yes |
| `practice_remaining` | integer | yes |
| `set_id` | string (uuid) | yes |

### UpdateCardBody { #updatecardbody }

| Field | Type | Required |
|---|---|---|
| `back` | string, min length 1, max length 2000 or null | no |
| `front` | string, min length 1, max length 2000 or null | no |
| `hardness` | `easy`, `medium`, `hard` or null | no |

### UpdateSetBody { #updatesetbody }

| Field | Type | Required |
|---|---|---|
| `description` | string, max length 1000 or null | no |
| `new_per_day` | integer, min 1.0, max 200.0 or null | no |
| `reviews_per_day` | integer, min 1.0, max 2000.0 or null | no |
| `shuffle` | boolean or null | no |
| `title` | string, min length 1, max length 200 or null | no |

### UploadRowResponse { #uploadrowresponse }

| Field | Type | Required |
|---|---|---|
| `item` | object | yes |
| `queue_position` | integer or null | yes |
| `reason` | `withdrawn_by_owner`, `reported`, `superseded`, `account_closed`, `unpublished`, `takedown` or string or null | yes |
| `review_message` | string or null | yes |
| `status` | `draft`, `pending_review`, `changes_requested`, `published`, `held`, `rejected`, `unpublished`, `gone` | yes |
