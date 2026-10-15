# Instagram analytics tools (research, 2026-10-15)

Question: before building a full analytics setup (reel insights, account daily data, demographics, drop-off,
later a dashboard), is there anything to adopt or learn from? Stars and dates from the GitHub API on 2026-10-15.
Earlier MCP survey: `docs/research/instagram-tools.md` section 2.

## Verdict

**Build our own. Adopt nothing.** No skill, MCP server or dashboard is both maintained and better than what we
have. Borrow three ideas: the sibling skill's fetch list and diagnosis order, the snapshot schema of
macacodev-instagram-analytics, and the overlap-window idea of tap-instagram-user.

## 1. Claude skills and MCP servers

- **Skills:** no analytics skill in anthropics/skills. Marketplace skills (claudemarketplaces.com, claudskills.com)
  are scrapers of other accounts through Apify (bradautomates instagram-research, postplusai benchmark), Composio
  wrappers (sickn33 instagram-automation), or generic "engagement rate" prompts (borghei social-media-analyzer,
  clawfu social-analytics). None reads our own reel insights, skip rate or watch time. Nothing to adopt.
- **MCP servers (all MIT, Graph API):** jlbadano/ig-mcp 197 stars, idle since 2026-02; mcpware/instagram-mcp 56
  (same codebase, Page-based, likes/reach/"impressions" only); oliverames/meta-mcp-server 55, 200+ tools;
  BilalTariq01/instagram-analytics-mcp 6, idle since 2026-02. They expose raw calls, store no history, and do not
  compute anything. A tool call per metric is worse than one script. Not worth it.
- **Meta's own Instagram Business MCP:** still pre-release, publishing focus (see instagram-tools.md 1.4).

## 2. Open-source fetchers and dashboards (official API)

| Repo | Stars | License | Worth |
|---|---|---|---|
| PedroseleT/macacodev-instagram-analytics | 1 | none | Best design to learn from: SQLite tables `media_snapshots`, `media_insight_values`, `account_insight_values`, `audience_snapshots`, `data_quality` (which metric was available, from where). Ideas only, no license. |
| plinxore/tap-instagram-user | 2 | Apache-2.0 | Singer tap: one stream per metric and breakdown, raw JSON kept, `days_to_subtract` re-fetches recent days because Meta revises them. |
| skeeven/Instagram-Analytics-Dashboard | 0 | none | Streamlit, daily snapshots, cloud DB. Simple. |
| krishshhah/instagram-reels-dashboard | 1 | none | React plus Python, reach/likes/saves only. |
| Airbyte source-instagram | 22k (monorepo) | ELv2 | Not open source by our rule; heavy. |

All are tiny or toy projects. Nothing mature exists.

## 3. How reels are read (derived metrics)

Mosseri (Jan 2025, via secondary sources): watch time, likes per reach, sends per reach are the main signals;
sends weigh most for non-follower reach. Useful derived set:

- Hook: `reels_skip_rate` (share skipped in first 3 s).
- Completion %: avg watch time / reel length.
- Rewatch ratio: views / reach (plays per person); total watch time / reach = seconds watched per person.
- Shares, saves, likes, comments per 1,000 reach.
- Non-follower %: account `views`/`reach` by `follow_type` on the post day.
- Follow conversion: follows gained per 1,000 reach (account level; `follows` is not given per reel).

Vendor benchmarks (share rate 0.5 to 2%, completion by length) disagree with each other; compare only with our
own earlier reels.

## 4. Gaps in our setup

`scripts/ig_insights.py` (Facebook Login, v26.0) misses:

1. `reels_skip_rate` and `reposts` (both listed for REELS in Meta's media insights reference).
2. `crossposted_views`, `facebook_views`, `total_views` (Facebook Login only; errors if not shared to Facebook).
3. Account daily data by `follow_type`, profile views, follows, demographics, `online_followers`: the sibling
   `personal-brand` reel-analytics fetch.md has all of these; ours has none.
4. History: it writes a markdown reading, no raw JSON snapshot. Meta keeps account data about 30 days, so daily
   snapshots are the only way to keep curves.
5. Drop-off mapped to beats (sibling step 2: avg watch time against words.json).

Nobody has the true retention curve or traffic sources: the API does not expose them (app screenshots only).
