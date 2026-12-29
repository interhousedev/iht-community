# For developers

You can use your own data from your own code. You can:

- Read your marks, timetable, homework and files with a [personal token](authentication.md).
- Change some of your own things, for example mark homework as done or hand it in.
- Subscribe to your lessons as a calendar.
- Connect an AI app through [MCP](mcp/index.md).

A token or an AI app never gets more than your own account can do.

## Addresses

| What | Address |
|---|---|
| API | `https://api.ihsu.uz` |
| MCP servers | `https://mcp.ihsu.uz/<server>` |
| IHT ID (tokens, connectors) | `https://id.ihsu.uz` |

The API is JSON over HTTPS. Start with the [API guide](api.md). The operations for scripts are in the [API reference](reference/index.md).

## Dates and time

- The school works in Tashkent time (`Asia/Tashkent`, UTC+5).
- Dates are written `YYYY-MM-DD`.
- Times are ISO 8601 with `Z` or an offset. Convert them before you show them.

## Errors

Errors are `application/problem+json`:

```json
{
  "type": "common/rate-limited",
  "title": "...",
  "status": 429,
  "message_key": "error-rate-limited",
  "params": {}
}
```

Check `type` in your code. `title` is a text for people and can change.

| Status | `type` | Meaning |
|---|---|---|
| 403 | `id/token-scope` | The token does not reach this route, or has no `me:write` for it. |
| 403 | `legal/acceptance-required` | You have not accepted the current legal documents. |
| 422 | `common/request-validation` | The request is wrong. See `errors`. |
| 429 | `common/rate-limited` | Too many requests. |
| 503 | `common/maintenance` | Maintenance. Writes are refused, reads work. |

## Rate limits

A personal token has no quota of its own. The limits of your account apply. Some routes have their own limits. On `429` or `503`, wait for the number of seconds in the `Retry-After` header if there is one. Otherwise wait longer after each failure.

Limits for MCP are on the [MCP page](mcp/index.md#limits).

## Be careful

- Use your own account only.
- Do not collect other people's data. Many users are minors.
- Do not run load tests or scanners against the platform.
