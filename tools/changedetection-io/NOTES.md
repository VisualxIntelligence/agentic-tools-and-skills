# changedetection.io — notes

**Source:** [dgtlmoon/changedetection.io](https://github.com/dgtlmoon/changedetection.io) @ `daaacc4` (13 December 2026). Apache-2.0 (with a `NOTICE`), © dgtlmoon. Read 13 December 2026. **Nothing copied:** self-host with Docker or pip, or use the hosted service.

## What it does

Watches web pages and alerts when they change (text, prices, restocks, selected elements, JavaScript pages through a browser), with diffs, history, screenshots and notifications through Apprise. It has a **built-in MCP server** (see [changedetection.io/MCP](https://changedetection.io/MCP)).

**MCP tools** (from `changedetectionio/blueprint/mcp/tools.py`):

| Reads | Writes |
|---|---|
| `list_watches`, `get_watch`, `list_tags`, `get_changes`, `get_diff`, `get_snapshot`, `list_snapshots`, `find_change`, `line_timeline`, `get_history`, `get_screenshot`, `get_network_log`, `get_system_info`, `list_notifications`, `notification_services` | `create_watch`, `import_watches`, `update_watch`, `recheck_watches`, `pause_watches`, `add_tags`, `remove_tags`, `create_tag`, `update_tag`, `add_notification`, `send_test_notification`, `delete_watch`, `clear_history`, `delete_tag`, `remove_notification` |

Access goes through tokens with per-area permissions, a read-only mode, and scoping to tags.

## When to use it

- Monitoring sources for a newsroom: official statements, regulator pages, price lists, procurement portals (the vault this came from sells a "bid radar" over 30–100 tender portals).
- Asking Claude "what changed on these pages this week, and does it matter?" over the change history.
- **Not for** extracting whole sites; use [`skills/scrapling-official`](../../skills/scrapling-official/NOTES.md) or [`tools/firecrawl`](../firecrawl/NOTES.md).

## Setup

Run it with Docker (upstream `docker-compose.yml`) or `pip install changedetection.io`, then create an MCP token in its settings, read-only unless the agent should add or delete watches. Connect your client as the [MCP page](https://changedetection.io/MCP) describes.

- **Data:** pages are fetched from your server; nothing leaves it except your notifications.
- Respect each site's terms and keep check intervals modest.

**Not tested here.** README and the MCP tool module read; nothing installed.
