# Tools for teachers

A server shows your app a short list: a few common tools and `search_tools`, `describe_tool`, `run_read_tool`, `run_write_tool`. Every tool below is still available through them.

On the combined server `app`, tool names and scopes of the student, teacher, LMS and admission servers carry a prefix. Examples: `student_get_marks`, `student:marks:read`. The library server is not part of it.

## Teachers server: `https://mcp.ihsu.uz/teacher`

Only your own groups and lessons. Marks you set here are temporary marks. They are not EMIS marks.

| Tool | Scope | Access | What it does |
|---|---|---|---|
| `get_today` | `schedule:read` | reads | Today for the teacher: current or next lesson, today's lessons, missed. |
| `get_timetable` | `schedule:read` | reads | List the lessons the teacher teaches (default: the next 7 days). |
| `get_lesson` | `schedule:read` | reads | One lesson of the teacher: topic, roster, attendance and homework. |
| `find_feature` | `schedule:read` | reads | Find the page of the platform that does what the teacher wants. |
| `list_my_groups` | `groups:read` | reads | List the groups the teacher curates and the journals they teach. |
| `get_group_roster` | `groups:read` | reads | A curated group with its students; other groups are refused. |
| `get_journal` | `journal:read` | reads | Students by lessons of a journal the teacher teaches. |
| `get_group_attendance` | `journal:read` | reads | The attendance report of a curated group. |
| `my_missing_attendance` | `journal:read` | reads | The teacher's own finished lessons without an attendance list. |
| `list_homework_lessons` | `homework:read` | reads | The homework board of a journal the teacher teaches, newest first. |
| `list_homework_submissions` | `homework:read` | reads | Who handed in the homework of one of the teacher's lessons. |
| `get_homework_submission` | `homework:read` | reads | One submission: the student's text, files with download links, review. |
| `get_homework_preferences` | `homework:read` | reads | The teacher's homework defaults: accept by default, notify on submission. |
| `set_homework` | `homework:write` | changes | Set (replace) the homework of one of the teacher's lessons. |
| `clear_homework` | `homework:write` | changes | Remove the homework of one of the teacher's lessons. |
| `set_homework_settings` | `homework:write` | changes | Change the homework switches of one of the teacher's lessons. |
| `set_homework_preferences` | `homework:write` | changes | Change the teacher's own homework defaults. |
| `list_temporary_marks` | `marks:read` | reads | Temporary marks the teacher gave (not yet in EMIS). |
| `get_student_record` | `marks:read` | reads | Semester marks and attendance of every student of a curated group. |
| `set_temporary_mark` | `marks:write` | changes | Give or replace a student's temporary mark in a lesson of the teacher. |
| `delete_temporary_mark` | `marks:write` | changes | Remove a student's temporary mark of one of the teacher's lessons. |
| `list_assessments` | `assessments:read` | reads | List the controls (ПК, ИК, tests) of the teacher's subjects and groups. |
| `create_assessment` | `assessments:write` | changes | Plan a control for whole groups; the teacher must teach them the subject. |
| `update_assessment` | `assessments:write` | changes | Change the sent fields of a control; omitted fields stay as they are. |
| `get_unfinished_work_report` | `workoffs:read` | reads | Absent or excused students of the teacher's lessons who still owe work. |
| `generate_questions` | `materials:generate` | reads | Generate questions with answers on a topic or from a pasted text. |
| `generate_handout` | `materials:generate` | reads | Write a handout (Markdown) on a topic. |
| `check_student_work` | `materials:generate` | reads | Check a pasted student work against the assignment; a draft for the teacher. |
| `check_ai_authorship` | `materials:generate` | reads | Estimate whether a text was written by a model; a hint, never proof. |
| `list_plan_templates` | `lesson-plans:read` | reads | The teacher's lesson plan templates. |
| `register_plan_template` | `lesson-plans:write` | changes | Store a lesson plan template: pass `template` text or a .docx `file_id`. |
| `generate_lesson_plan` | `lesson-plans:write` | changes | Generate a lesson plan (Markdown) and keep it for the teacher. |
| `upload_file` | `files:write` | changes | Save a file to your files. |
| `list_notifications` | `notifications:read` | reads | List your notifications. |
| `review_homework_submission` | `homework:review` | changes | Grade or return a submission; the student is notified. |
| `clear_homework_review` | `homework:review` | changes | Remove the grade and comment; the submission is pending again. |
| `list_bank_topics` | `question-bank:read` | reads | Topics of the subject's bank with the number of questions you see. |
| `list_curriculum_topics` | `question-bank:read` | reads | The EMIS curriculum topics of the subject, in plan order. |
| `list_bank_questions` | `question-bank:read` | reads | One page of the questions you see, optionally of one topic. |
| `draw_bank_questions` | `question-bank:read` | reads | A random set of questions of a topic without repeats. |
| `create_bank_questions` | `question-bank:write` | changes | Store questions in a topic; ones you already see are skipped. |
| `update_bank_question` | `question-bank:write` | changes | Rewrite a question you own (an administrator may edit any). |
| `set_bank_question_visibility` | `question-bank:write` | changes | Share a question you own with the subject's teachers, or take it back. |
| `delete_bank_question` | `question-bank:write` | changes | Remove a question you own (an administrator may remove any). |
| `get_course_certificate_settings` | `certificates:read` | reads | Certificate settings of a course: on/off, passing %, tiers, template. |
| `list_certificate_templates` | `certificates:read` | reads | Certificate designs of a course with their field layout and QR style. |
| `list_course_certificates` | `certificates:read` | reads | Issued certificates of a course, revoked ones included. |
| `update_course_certificate_settings` | `certificates:write` | changes | Replace the certificate settings: tiers low to high, template, partners. |
| `create_certificate_template` | `certificates:write` | changes | Create a template with a blank page and a starting layout. |
| `update_certificate_template` | `certificates:write` | changes | Replace the name, field layout and QR style of a template. |
| `issue_course_certificates` | `certificates:write` | changes | Issue certificates to every eligible learner now; a repeat adds none. |
| `revoke_course_certificate` | `certificates:write` | changes | Revoke a certificate; its public verify page then shows it as revoked. |

The `materials:generate` and `lesson-plans:write` tools use the platform AI and count against your AI limits.

## LMS server: `https://mcp.ihsu.uz/lms`

For people who can edit courses. A tool works only on courses you may edit. You can limit a token to chosen courses. New content is a draft. Students see it only after `publish`.

| Tool | Scope | Access | What it does |
|---|---|---|---|
| `list_courses` | `lms.courses.read` | reads | List the courses the user can edit (and this connector may use). |
| `get_course` | `lms.courses.read` | reads | Show a course draft: title, sections, steps and their change badges. |
| `get_step` | `lms.courses.read` | reads | Show the draft content of one step: its blocks, questions and cards. |
| `list_block_types` | `lms.courses.read` | reads | List every kind of block a step can hold, with its fields and an example. |
| `list_pending_changes` | `lms.courses.read` | reads | List the unpublished changes of a course (added, changed, removed steps). |
| `list_versions` | `lms.courses.read` | reads | List the published versions of a course with who published them and when. |
| `list_attempts` | `lms.courses.read` | reads | List the most recent test attempts of a course (student, score, result). |
| `find_feature` | `lms.courses.read` | reads | Find where a feature lives in the apps: titles and links of the pages. |
| `get_settings` | `lms.courses.read` | reads | Read course settings: visibility, cover and invite data. |
| `list_staff` | `lms.courses.read` | reads | List course staff (user id, login, role label, permissions). |
| `list_students` | `lms.courses.read` | reads | List enrolled students of a course with their progress. |
| `course_progress` | `lms.courses.read` | reads | Summarise a course: students with progress and the latest attempts. |
| `get_attempt` | `lms.courses.read` | reads | Read one test attempt with the answers and the score. |
| `list_ai_review_submissions` | `lms.courses.read` | reads | List the students' AI-review submissions of a block with each verdict. |
| `read_external_source` | `lms.courses.read` | reads | Read a file of a public GitHub repository or Google Drive link as text. |
| `get_translations` | `lms.courses.read` | reads | List every source field with its translation and state. |
| `get_block_variants` | `lms.courses.read` | reads | List the blocks of the step draft with their whole-block variant. |
| `list_badge_templates` | `lms.courses.read` | reads | List the badge templates with their tunable parameters and scope. |
| `list_course_badges` | `lms.courses.read` | reads | List the badges of a course with their rules and award counts. |
| `create_course` | `lms.courses.write` | changes | Create an empty course (draft only; students see nothing until publishing). |
| `update_course` | `lms.courses.write` | changes | Change the title and/or description of a course draft (not published). |
| `publish` | `lms.courses.write` | changes | Publish the draft as a new version; students then see it. |
| `restore_version` | `lms.courses.write` | changes | Copy an earlier published version into the draft. |
| `update_settings` | `lms.courses.write` | changes | Change visibility, cover and languages; omitted fields stay as they are. |
| `add_staff` | `lms.courses.write` | changes | Add a platform user (found by login) to the course staff. |
| `remove_staff` | `lms.courses.write` | changes | Remove a member from the course staff. |
| `set_access` | `lms.courses.write` | changes | Set who may open a course or a lesson; the owner or an LMS admin only. |
| `override_score` | `lms.courses.write` | changes | Set the score of an attempt by hand (the student sees the comment). |
| `save_translations` | `lms.courses.write` | changes | Store translations (they count as reviewed); saving again overwrites. |
| `review_translations` | `lms.courses.write` | changes | Mark AI-drafted translations as reviewed. |
| `draft_translations` | `lms.courses.write` | changes | Queue an AI draft of missing and stale fields; returns the job id. |
| `save_block_variant` | `lms.courses.write` | changes | Store a whole-block translation; saving again replaces it. |
| `delete_block_variant` | `lms.courses.write` | changes | Delete a block variant; the block falls back to field translations. |
| `review_block_variant` | `lms.courses.write` | changes | Mark a block variant reviewed. |
| `draft_course_badge` | `lms.courses.write` | changes | Suggest a badge rule and names from a wish; nothing is stored. |
| `create_course_badge` | `lms.courses.write` | changes | Create a course badge with its design and rule (awards follow the rule). |
| `update_course_badge` | `lms.courses.write` | changes | Replace a badge's texts, design and rule; awards already given stay. |
| `delete_course_badge` | `lms.courses.write` | changes | Delete a course badge and all its awards. |
| `delete_course` | `lms.courses.delete` | changes | Delete a course: it is archived and closed to students. |
| `create_module` | `lms.modules.write` | changes | Add a module (a section of the outline) at the end of a course draft. |
| `update_module` | `lms.modules.write` | changes | Rename a module of a course draft. |
| `delete_module` | `lms.modules.write` | changes | Remove an EMPTY module from a course draft (delete its steps first). |
| `create_section` | `lms.modules.write` | changes | Add a new section at the end of a course draft. |
| `create_step` | `lms.modules.write` | changes | Add a new empty step at the end of a section of a course draft. |
| `update_step` | `lms.modules.write` | changes | Rename a step and/or replace its blocks in the draft. |
| `delete_step` | `lms.modules.write` | changes | Take a step out of the course draft outline (its history is kept). |
| `add_block` | `lms.modules.write` | changes | Add a block of any type to a step draft. |
| `add_question` | `lms.modules.write` | changes | Append one question to an existing test block of a step draft. |
| `move_section` | `lms.modules.write` | changes | Move a section to another position in the course draft. |
| `move_step` | `lms.modules.write` | changes | Move a step to a position inside any section (same or another). |
| `move_block` | `lms.modules.write` | changes | Move a content block inside a step to a new 0-based position. |
| `move_question` | `lms.modules.write` | changes | Move a question inside a test block to a new 0-based position. |
| `update_block` | `lms.modules.write` | changes | Replace a block of a step draft with new content (same position). |
| `update_blocks` | `lms.modules.write` | changes | Apply many block edits to one step draft in a single save. |
| `delete_block` | `lms.modules.write` | changes | Delete one block from a step draft. |
| `update_question` | `lms.modules.write` | changes | Replace one question of a test block with a new question. |
| `delete_question` | `lms.modules.write` | changes | Delete one question from a test block of a step draft. |
| `build_course` | `lms.modules.write` | changes | Create sections, steps and their blocks of a course in one call. |
| `generate_course_draft` | `lms.modules.write` | changes | Draft a course outline with the platform AI; optionally build it. |
| `generate_lesson` | `lms.modules.write` | changes | Draft the blocks of one lesson with the platform AI; optionally save. |
| `upload_asset` | `lms.modules.write` | changes | Upload an asset for a lesson and get its file_id. |
| `set_code_tests` | `lms.modules.write` | changes | Replace the tests of a code block in a step draft (ids are kept). |
| `set_video_checkpoints` | `lms.modules.write` | changes | Replace the checkpoints of an interactive video in a step draft. |
| `delete_section` | `lms.modules.write` | changes | Remove an EMPTY section from a course draft; returns the draft outline. |
| `add_question_blocks_from_bank` | `lms.modules.write` | changes | Turn questions into ONE test block of a step draft, as the web editor does. |

## Library server: `https://mcp.ihsu.uz/library`

The same tools as for students. See [Tools for students](students.md#library-server-httpsmcpihsuuzlibrary).
