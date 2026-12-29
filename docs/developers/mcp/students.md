# Tools for students

A server shows your app a short list: a few common tools and `search_tools`, `describe_tool`, `run_read_tool`, `run_write_tool`. Every tool below is still available through them.

On the combined server `app`, tool names and scopes of the student, teacher, LMS and admission servers carry a prefix. Examples: `student_get_marks`, `student:marks:read`. The library server is not part of it.

## Students server: `https://mcp.ihsu.uz/student`

| Tool | Scope | Access | What it does |
|---|---|---|---|
| `get_schedule` | `schedule:read` | reads | List the student's own lessons in a date range (default: today + 6 days). |
| `get_my_subjects` | `schedule:read` | reads | List the student's subjects of a semester with their standing. |
| `get_subject_lessons` | `schedule:read` | reads | List the lessons of one subject for the student's own audience. |
| `find_feature` | `schedule:read` | reads | Find where a feature lives in the apps: titles and links of the pages. |
| `get_homework` | `homework:read` | reads | List the student's homework with its done state and personal notes. |
| `get_homework_submission` | `homework:read` | reads | The student's own submission: text, files, grade and teacher comment. |
| `get_marks` | `marks:read` | reads | List the student's own marks (lesson, midterm and final), by subject. |
| `get_results` | `marks:read` | reads | Show the student's semester results. |
| `get_gpa` | `marks:read` | reads | Show the student's GPA of a semester, as the platform calculates it. |
| `get_attendance` | `attendance:read` | reads | List the student's own absences. |
| `get_lesson_materials` | `materials:read` | reads | List the materials and attachments of one of the student's lessons. |
| `get_lesson_detail` | `materials:read` | reads | Show one of the student's lessons in full. |
| `list_files` | `files:read` | reads | List files the student may read, newest first. |
| `read_file` | `files:read` | reads | Read one page (up to 8 KB) of a file's extracted text. |
| `search_files` | `files:read` | reads | Search the text of files the student may read; returns ids with snippets. |
| `list_flashcard_sets` | `flashcards:read` | reads | List the student's flash card sets with card counts and today's due cards. |
| `get_flashcard_set` | `flashcards:read` | reads | Show one of the student's flash card sets with all its cards. |
| `create_flashcard_set` | `flashcards:write` | changes | Create a new flash card set for the student; it is marked as made via MCP. |
| `add_flashcards` | `flashcards:write` | changes | Add cards to one of the student's own flash card sets. |
| `update_flashcard` | `flashcards:write` | changes | Change the text of one card in the student's own sets. |
| `update_flashcard_set` | `flashcards:write` | changes | Change the study settings of one of the student's sets; the rest stays. |
| `batch_edit_flashcards` | `flashcards:write` | changes | Add, edit and delete cards of one set at once: all of it, or nothing. |
| `refresh_my_marks` | `sync:run` | changes | Ask EMIS for the student's latest marks, timetable and teachers. |
| `get_sync_status` | `sync:run` | reads | Show the student's EMIS sync: status, times and marks synced. |
| `get_my_teachers` | `teachers:read` | reads | List the teachers of the student's group, with subjects and next lesson. |
| `get_teacher_timetable` | `teachers:read` | reads | List the lessons of one of the student's teachers (default: 7 days). |
| `search_knowledge` | `knowledge:read` | reads | Search the school knowledge base: rules, procedures, staff and contacts. |
| `delete_flashcards` | `flashcards:delete` | changes | Delete cards of one of the student's sets, and their study progress. |
| `list_tests` | `tests:read` | reads | List the student's own tests, without their questions. |
| `get_test` | `tests:read` | reads | Show one of the student's own tests with its questions and answers. |
| `create_test` | `tests:write` | changes | Create a practice test from these questions; no AI budget is spent. |
| `batch_edit_test_questions` | `tests:write` | changes | Add, edit and delete questions of one of the student's tests at once. |
| `list_notebooks` | `notebooks:read` | reads | List the student's notebooks, pinned first, then most recently opened. |
| `get_notebook` | `notebooks:read` | reads | Show a notebook: its summary, sources and Studio outputs. |
| `search_notebooks` | `notebooks:read` | reads | Find passages in the sources of the student's notebooks. |
| `read_notebook_source` | `notebooks:read` | reads | Read one 8 KB page of a source's text. |
| `list_notebook_outputs` | `notebooks:read` | reads | List the Studio outputs of a notebook with their status. |
| `get_notebook_chat` | `notebooks:read` | reads | Read the student's chat in one of their notebooks, one page. |
| `get_notebook_notes` | `notebooks:read` | reads | Read the notes the student wrote in one of their notebooks, one page. |
| `list_chats` | `chats:read` | reads | List the student's AI chats, newest first, with titles and dates. |
| `get_chat` | `chats:read` | reads | Read one of the student's AI chats, oldest message first, one page. |
| `get_my_group` | `group:read` | reads | Show the student's own group: homeroom teacher, head student and members. |
| `get_rating_book` | `rating_book:read` | reads | Get a link to the student's own rating book, a PDF that EMIS builds. |
| `list_notifications` | `notifications:read` | reads | List your notifications. |
| `create_notebook` | `notebooks:write` | changes | Create an empty personal notebook for the student. |
| `add_notebook_sources` | `notebooks:write` | changes | Add the student's files or text as sources of their notebook; no web pages. |
| `generate_notebook_output` | `notebooks:write` | changes | Ask the Studio to generate an output; this spends the student's AI budget. |
| `search_library` | `library:read` | reads | Search the school library's books and materials the student may see. |
| `get_library_item` | `library:read` | reads | Show a library item and its files. |
| `read_library_text` | `library:read` | reads | Read one 8 KB page of a library item's text. |
| `list_my_courses` | `learning:read` | reads | List the LMS courses the student is enrolled in. |
| `get_course_curriculum` | `learning:read` | reads | Return sections and steps of an enrolled course with what is completed. |
| `get_course_step` | `learning:read` | reads | Read one lesson step of an enrolled course; viewing it changes nothing. |
| `get_course_media_link` | `learning:read` | reads | Return a link to a video or other media of an enrolled course. |
| `upload_file` | `files:write` | changes | Save a file to your files. |
| `submit_homework` | `homework:submit` | changes | Hand in (or replace) the student's submission for a lesson's homework. |
| `withdraw_homework_submission` | `homework:submit` | changes | Withdraw the student's submission for a lesson's homework. |
| `list_my_clubs` | `clubs:read` | reads | List the clubs the student is an active member of. |
| `list_club_events` | `clubs:read` | reads | List the events of a club; drafts appear only for its organizers. |
| `get_club_event` | `clubs:read` | reads | Read one club event. |
| `list_club_announcements` | `clubs:read` | reads | List a club's announcements; only for those who may send them. |
| `list_event_media` | `clubs:read` | reads | List the photos and videos of an event's album, a page at a time. |
| `create_club_event` | `clubs:write` | changes | Create a draft event of a club the student organizes. |
| `update_club_event` | `clubs:write` | changes | Edit the texts, capacity or RSVP policy of a draft or scheduled event. |
| `publish_club_event` | `clubs:write` | changes | Publish a draft event: members see it and reminders are planned. |
| `upload_club_media` | `clubs:write` | changes | Upload a photo or video for a club in two steps. |
| `set_event_cover` | `clubs:write` | changes | Use an uploaded photo of the club as the event cover. |
| `add_event_media` | `clubs:write` | changes | Put an uploaded photo or video into the event's album. |
| `send_club_announcement` | `clubs:write` | changes | Send an announcement to the club, now or at a set time, with photos. |
| `cancel_club_event` | `clubs:write` | changes | Cancel an event; participants are told. |
| `cancel_club_announcement` | `clubs:write` | changes | Withdraw a scheduled announcement that was not sent yet. |
| `delete_club_media` | `clubs:write` | changes | Delete a photo or video you uploaded, or any if you moderate the club. |
| `get_learning_record` | `progress:read` | reads | Summarize the student's learning: courses and, with marks:read, school. |
| `get_my_course_progress` | `progress:read` | reads | Show the mastery map of an enrolled course: sections, steps and points. |
| `list_my_attempts` | `progress:read` | reads | List the student's submitted test attempts in a course, newest first. |
| `get_my_attempt` | `progress:read` | reads | Show one submitted attempt: score, totals per question type, questions. |
| `list_my_ai_reviews` | `progress:read` | reads | List the student's AI reviews of submitted work, newest first. |
| `get_my_ai_review` | `progress:read` | reads | Show the final verdict of an AI review: summary, criteria, advice. |
| `list_my_certificates` | `progress:read` | reads | List the student's course certificates and school certificate entries. |
| `list_my_badges` | `progress:read` | reads | List the badges the student earned in courses and those still locked. |

`delete_flashcards` needs its own scope. `files:read.all` adds more of your files to `list_files`, `search_files` and `read_file`. `generate_notebook_output` spends your AI budget.

## Admission server: `https://mcp.ihsu.uz/admission`

These are the tools for applicants. The server also needs you to accept the admission documents in the admission cabinet (admission.iht).

| Tool | Scope | Access | What it does |
|---|---|---|---|
| `get_application` | `application:read` | reads | The whole application in one read. |
| `get_today` | `application:read` | reads | Today's view: season, next steps, streak, readiness, nearest deadlines. |
| `get_profile` | `application:read` | reads | The profile answers with their `lock_version` (needed by update_profile). |
| `list_activities` | `application:read` | reads | The student's activities and honors, with metrics and latest reviews. |
| `list_honor_suggestions` | `application:read` | reads | Platform certificates of the student that could become honors. |
| `list_certificate_proofs` | `application:read` | reads | The proofs (links, files, texts) attached to one activity or honor. |
| `list_test_scores` | `application:read` | reads | Test entries with the best result and superscore of each test. |
| `list_tasks` | `application:read` | reads | The student's tasks, optionally of one status. |
| `get_readiness` | `application:read` | reads | The readiness percentage and what each component still misses. |
| `list_checklist` | `application:read` | reads | The document checklist; per-university items name their university. |
| `get_school_grades` | `application:read` | reads | The school grades the admission programme serves. |
| `get_my_university_list` | `application:read` | reads | The student's university list with rounds, deadlines and status. |
| `update_profile` | `application:write` | changes | Save one or more profile answers; a stale `lock_version` is refused. |
| `add_activity` | `application:write` | changes | Add an activity or honor at the end of its list. |
| `update_activity` | `application:write` | changes | Change fields of one activity or honor; omitted fields stay. |
| `delete_activity` | `application:write` | changes | Delete one activity or honor with its metrics, interview and reviews. |
| `add_test_score` | `application:write` | changes | Add a planned, registered or taken test sitting (at most 100). |
| `update_test_score` | `application:write` | changes | Replace one test entry (all fields); this clears its verification. |
| `delete_test_score` | `application:write` | changes | Remove one test entry. |
| `link_activity_opportunity` | `application:write` | changes | Mark an activity as done through a catalog opportunity (verified link). |
| `list_documents` | `documents:read` | reads | The student's documents with their review status and versions. |
| `read_document` | `documents:read` | reads | A short-lived download link (5 minutes) for one of the documents. |
| `upload_document` | `documents:write` | changes | Upload a new document (PDF, JPEG or PNG within the admin-set size). |
| `add_certificate_proof` | `documents:write` | changes | Attach a proof to an activity or honor: a link, a text or a file. |
| `get_goal_plan` | `plans:read` | reads | The student's milestones in order, with their `lock_version`. |
| `get_opportunity_plan` | `plans:read` | reads | The saved opportunities: catalog entries and the student's own finds. |
| `add_milestone` | `plans:write` | changes | Add a milestone at the end of the goal plan (at most 12). |
| `update_milestone` | `plans:write` | changes | Change the given fields of one milestone; others stay. |
| `delete_milestone` | `plans:write` | changes | Delete one milestone of the goal plan. |
| `suggest_goal_plan` | `plans:write` | changes | Up to six proposed milestones; nothing is saved (use add_milestone). |
| `plan_opportunity` | `plans:write` | changes | Save (or move) a catalog opportunity in the plan (at most 60 entries). |
| `unplan_opportunity` | `plans:write` | changes | Remove a catalog opportunity from the plan. |
| `generate_opportunity_plan` | `plans:write` | changes | Schedule the saved opportunities by grade and term with the school's AI. |
| `add_external_opportunity` | `plans:write` | changes | Save a program found outside the catalog to the student's plan. |
| `update_external_opportunity` | `plans:write` | changes | Replace all fields of one of the student's own finds. |
| `remove_external_opportunity` | `plans:write` | changes | Remove one of the student's own finds from the plan. |
| `search_universities` | `catalog:read` | reads | Universities of the catalog by name, country or field of study. |
| `get_university` | `catalog:read` | reads | One university with its cited facts, deadlines and aid profile. |
| `search_opportunities` | `catalog:read` | reads | Published opportunities: summer programs, competitions, courses, more. |
| `get_opportunity` | `catalog:read` | reads | One published opportunity with all its details. |
| `get_country` | `catalog:read` | reads | Study facts of one country: costs, visas, work rights, language. |
| `list_consents` | `consents:read` | reads | The student's purpose consents; without the AI purpose AI tools stop. |
| `list_memory_notes` | `memory:read` | reads | The notes saved for the admission assistant, newest first. |
| `write_memory_note` | `memory:write` | changes | Save a note for the admission assistant; it reads it as context. |
| `delete_memory_note` | `memory:write` | changes | Delete one of the caller's memory notes. |
| `get_calendar` | `calendar:read` | reads | Dated events of the student's plans between two days (at most 400). |
| `export_calendar_ics` | `calendar:read` | reads | An `.ics` file (text) of chosen events, or of all events in a range. |
| `get_calendar_feed` | `calendar:read` | reads | Whether the student has a live calendar subscription; never its URL. |
| `create_calendar_feed` | `calendar:write` | changes | Create the subscription URL; only when no live feed exists. |
| `replace_calendar_feed` | `calendar:write` | changes | Issue a new subscription URL; the old one stops working at once. |
| `revoke_calendar_feed` | `calendar:write` | changes | Stop the subscription; calendars that use it get no more updates. |

## Library server: `https://mcp.ihsu.uz/library`

Every signed-in person can use it. You see only what you may see in library.iht.

| Tool | Scope | Access | What it does |
|---|---|---|---|
| `get_library_overview` | `books:read` | reads | Library subjects with their number of items. |
| `get_book` | `books:read` | reads | One catalogue item: description, files, topics, tags and what you can do. |
| `list_subjects` | `books:read` | reads | Library subjects with the number of visible items. |
| `list_topics` | `books:read` | reads | Topics (with sub-topics) of the library, optionally of one subject. |
| `list_collections` | `books:read` | reads | Published collections of books. |
| `get_collection` | `books:read` | reads | A collection and the books in it. |
| `get_file_link` | `books:read` | reads | A temporary link to a book file, if you may read or download it. |
| `list_reading_lists` | `books:read` | reads | Reading lists you can see, with progress on the essential items. |
| `get_reading_list` | `books:read` | reads | A reading list with its books, importance, page ranges and read state. |
| `my_shelf` | `books:read` | reads | Your reading shelf (want, reading, done) with book cards. |
| `list_annotations` | `books:read` | reads | Your own highlights, notes and bookmarks, newest first. |
| `suggest_books` | `books:read` | reads | Suggest books similar to a book, a wish or a subject, with the reason. |
| `search_books` | `books:search` | reads | Search the library catalogue by words and filters; hits carry snippets. |
| `search_in_book` | `books:search` | reads | Find a phrase inside one book; returns pages with surrounding text. |
| `search_authors` | `books:search` | reads | Names of library authors matching the typed text, best first. |
| `search_tags` | `books:search` | reads | Existing tags matching the text, with how many books carry each. |
| `semantic_search` | `books:search` | reads | Find book passages close in meaning to the question; hits carry pages. |
| `read_pages` | `pages:read` | reads | Text of book pages (up to 50 pages and ~40k characters per call). |
| `render_page` | `pages:read` | reads | A PNG image of one PDF page (temporary url), for figures and layouts. |
| `put_shelf_entry` | `shelf:write` | changes | Put a book on your shelf or move it to want, reading or done. |
| `remove_shelf_entry` | `shelf:write` | changes | Take a book off your shelf. |
| `save_progress` | `shelf:write` | changes | Save where you stopped reading: a page for PDF, cfi and progress for EPUB. |

## LMS server: `https://mcp.ihsu.uz/lms`

This server is for people who edit courses. A student can connect, but the tools work only on courses you may edit. To follow your own courses, use the students server with `learning:read` and `progress:read`. The tools are listed in [Tools for teachers](teachers.md#lms-server-httpsmcpihsuuzlms).
