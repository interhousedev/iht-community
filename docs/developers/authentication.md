# Authentication

There are two ways in.

| You want | Use |
|---|---|
| A script of your own | A personal token |
| An AI app such as ChatGPT or Claude | OAuth through IHT ID |

## Personal tokens

A token acts as you. Anyone who has it can read your marks and files list, and with `me:write` can act in your name. Treat it like a password.

| | |
|---|---|
| Starts with | `ihsp_pat_` |
| Scopes | `me:read` (`GET` and `HEAD`), `me:write` (all other methods) |
| Reaches | Routes under `/v1/me/` only |
| Lifetime | 30, 90 or 365 days |

### Create

1. Open [id.ihsu.uz/personal-tokens](https://id.ihsu.uz/personal-tokens/) and sign in.
2. Choose **New token**.
3. Give it a name, pick the scopes and the lifetime. Choose `me:read` only, unless your script must change something.
4. Enter the code we send you to confirm.
5. Copy the token now. It is shown only once.

### Use

Send it in the `Authorization` header:

```bash
export IHT_TOKEN='<TOKEN>'
curl https://api.ihsu.uz/v1/me/profile -H "Authorization: Bearer $IHT_TOKEN"
```

This route is for students.

Keep the token in an environment variable or a secret store. Never put it in code, in a public repository, in a chat or in an issue.

### Revoke

Open the same page and choose **Revoke**. It works at once. If a token may have leaked, revoke it first, then make a new one.

### Legal documents

A token is refused with `403 legal/acceptance-required` until you have accepted the current documents. Open the web app and accept them.

### Admission tokens

The admission cabinet can also create a token for its own AI tools, under **Advanced**. Its scopes start with `admission:`. Such a token lasts at most 90 days.

## OAuth for AI apps

AI apps sign in with OAuth 2.0 and PKCE through IHT ID. You never give the app your password.

1. Open [IHT ID](https://id.ihsu.uz) and go to **Connectors**.
2. Choose your app: ChatGPT, Gemini, Claude or a custom MCP client. You get the exact steps and the server address.
3. Add the address in the app. Many apps register themselves. If yours does not, IHT ID can create the client values for you. A client secret is shown once.
4. Sign in and choose the permissions on the consent screen.

Automatic registration works only for redirect addresses that IHT ID allows. For your own app, choose the custom client and create a client with your redirect address: `https`, or `http` on your own computer.

### Connector tokens

Some clients cannot do OAuth and take a fixed header instead. Create a connector on the **Connectors** page. You choose one server, its scopes and a lifetime of 30, 90 or 365 days. The token works only with MCP, not with the HTTP API.

```json
{"url": "https://mcp.ihsu.uz/student", "headers": {"Authorization": "Bearer <TOKEN>"}}
```
