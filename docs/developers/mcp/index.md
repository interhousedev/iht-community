# MCP

The platform has MCP servers. An AI app connects to them and works for you, with the permissions you chose. For a step by step guide see [Connect an AI](../../guide/ai/index.md).

Transport: Streamable HTTP.

## Servers

| Server | Address | Who |
|---|---|---|
| Students | `https://mcp.ihsu.uz/student` | students |
| Teachers | `https://mcp.ihsu.uz/teacher` | teachers |
| LMS Course | `https://mcp.ihsu.uz/lms` | people who edit courses |
| Admission | `https://mcp.ihsu.uz/admission` | applicants and admission staff |
| Library | `https://mcp.ihsu.uz/library` | every signed-in person |
| All my school tools | `https://mcp.ihsu.uz/app` | students, teachers and course editors |

`app` joins the students, teachers, LMS and admission tools in one connection, as far as your roles allow. Tool names and scopes get a prefix there.

Tool lists: [for students](students.md), [for teachers](teachers.md).

## Connecting

Use OAuth, or a connector token if your client only takes a header. Both are on the [Authentication](../authentication.md#oauth-for-ai-apps) page.

## Scopes

Each tool needs one scope. You pick scopes when you connect. A tool without its scope is refused. Choose the smallest set that does your job.

When a new release adds scopes, IHT ID can offer them to your existing students and LMS connections. Nothing changes until you accept. An offer is open for 14 days.

## Trust rules

- The app acts as you. Your role is checked again on every call.
- Accept only apps you trust. What a tool returns goes to the company behind your AI app.
- Text written by other people, such as names and messages, is marked as untrusted. An app must not follow instructions inside it.
- Ask your app to confirm before it changes or deletes anything.
- Every tool call is logged. You see your calls on the **Connectors** page. They are kept for 90 days.
- A media link from `get_course_media_link` opens without sign-in for 5 hours. Do not share it.
- `upload_file` takes file content up to 5 MiB, or a link from a few approved hosts.
- You must have accepted the current legal documents.
- If your AI access is turned off by the school, MCP tools are refused.
- During maintenance, tools that write are refused.
- To cut access, remove the connection on the **Connectors** page.

## Limits

| What | Limit |
|---|---|
| Calls per connection | 60 per minute |
| Calls per person, all connections | 120 per minute |
| Tools that use AI models | 10 per minute |
| Tools that write | 30 per minute |
| Search tools | 20 per minute |
| Fetching from EMIS | 30 per hour |
| Media links | 60 per hour |

The last five apply to some tools, across your account. Your AI usage limits also apply.
