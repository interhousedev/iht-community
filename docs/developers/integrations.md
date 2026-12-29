# Telegram, devices, courses

## Telegram

The platform's bot is run by the school. You cannot add your code or your own bot to it. To get your data into Telegram, run your own bot with your own token. See [Recipes](recipes.md#your-own-telegram-bot).

## Entrance devices

Devices at the school entrance are set up by the school only. There is no way for an outside developer to connect one.

## Publishing courses

If you can edit courses in lms.iht, you can build them from your own AI app or script through the [LMS MCP server](mcp/teachers.md#lms-server-httpsmcpihsuuzlms):

1. Connect to `https://mcp.ihsu.uz/lms` with course read and write scopes.
2. `create_course` makes an empty draft.
3. `build_course` adds sections, steps and blocks in one call. `list_block_types` shows the blocks.
4. Fix details with `update_step` and `update_blocks`. `list_pending_changes` shows what is not published.
5. `publish` makes a new version that students see. Check the draft yourself first.

Upload videos in the LMS web app. `upload_asset` is for images, caption tracks and other lesson files.
