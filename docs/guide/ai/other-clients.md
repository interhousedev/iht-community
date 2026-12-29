# Other MCP apps

Any app that speaks MCP over HTTP can connect. Read [how it works](index.md) first.

## Sign in with IHT ID

1. In your app, add a server and choose the **Streamable HTTP** transport.
2. Paste a server URL, for example `https://mcp.ihsu.uz/app`.
3. Sign in with your IHT ID.
4. Untick what you do not need. All boxes start ticked. Press **Allow**.

## Use a token

Use this only if your app cannot sign in and takes a header instead.

1. Open IHT ID, then **Connectors**, and choose **New connector**.

    ![The list of AI apps to choose from](../../assets/guide/connector-new.webp)

2. Choose **Custom MCP client**. Under **Static token**, choose **Create token**.
3. Choose the **Server**, the **Scopes**, a **Name** and **Expires after**. Choose only what you need.
4. Press **Create connector**.
5. Copy the token. It is shown only once. Put it in the app's settings, never into a chat.

A connection lasts up to 365 days. To disconnect, press **Revoke** on the **Connectors** page. **Key activity** shows what was called.

AI answers can be wrong. Check important facts in my.iht.

## Common problems

- **I lost the token.** Revoke the connector and create a new one.
- **Sign-in fails with a redirect error.** On the **Connect an AI app** screen, choose **Custom MCP client** and create your own client with the exact redirect URI your app shows.
- **Too many requests.** Wait a minute and try again.

For more detail, see [MCP for developers](../../developers/mcp/index.md).
