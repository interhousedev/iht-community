# API reference

The reference covers two things:

- Routes under `/v1/me/` that are useful for your own scripts. Sensitive account routes are left out: use the web apps for them.
- A few public routes that need no token: your calendar feed, public clubs, public courses, legal documents and the maintenance notice.

Other routes of the platform are not for outside integrations and are not listed.

- [Marks, timetable, homework](school.md)
- [Library and flash cards](study.md)
- [Account and files](account.md)
- [Public routes](public.md)

The same list as a machine-readable file: [openapi.json](../openapi.json) (OpenAPI 3). You can generate a client from it.

It was made from release 1.20.1 of the platform. Some routes work only for one role, for example students.
