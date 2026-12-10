"""Cortex XDR cheat sheet with a focus on API integrations.

    python3 src/cheatsheets/xdr_api.py   -> assets/docs/cortex-xdr-api-cheatsheet.pdf

Public sources only: the Cortex XDR product docs and the Cortex XDR 6.x API reference on cortex-docs.paloaltonetworks.com.
The endpoint appendix is generated from xdr_api_catalog.json, an index (method, path, summary, license, docs page) of the
public API reference.
"""
import html
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from unit42_mdr import CSS as BASE_CSS, ROOT, Y, N, table, to_pdf  # noqa: E402

D = "https://cortex-docs.paloaltonetworks.com/"
A = D + "xdr-api/"
X = D + "cortex-xdr/"
CATALOG = json.loads((pathlib.Path(__file__).parent / "xdr_api_catalog.json").read_text())["operations"]

CSS = BASE_CSS + """
code, pre { font-family: Menlo, Consolas, monospace; font-size: 7.6pt; }
code { background: #eef2f6; padding: 0 2px; border-radius: 2px; }
pre { background: #0f1b2a; color: #e6edf3; padding: 6px 8px; border-radius: 4px; white-space: pre-wrap; margin: 4px 0 8px;
      break-inside: avoid; }
.cat { font-size: 6.9pt; }
.cat td, .cat th { padding: 1.5px 4px; }
.cat td.m { font-weight: 700; width: 44px; }
.cat td.p { font-family: Menlo, Consolas, monospace; font-size: 6.5pt; word-break: break-all; width: 46%; }
.cat td.l { color: #555; width: 18%; }
.grp { font-size: 9pt; margin: 8px 0 2px; color: #0b4f8a; break-after: avoid; }
.grp a { color: #0b4f8a; font-weight: 400; font-size: 7pt; margin-left: 6px; }
.k { font-weight: 700; color: #0b4f8a; }
"""

SOURCES = [
    ("Get started with Cortex XDR 6.x APIs", A + "readme"),
    ("Create a new API key", A + "create-a-new-api-key"),
    ("Get your Cortex XDR API key ID", A + "get-your-cortex-api-key-id"),
    ("Get your FQDN", A + "get-your-fqdn"),
    ("Make your first API call", A + "make-your-first-api-call"),
    ("Understand Cortex XDR licenses (API)", A + "understand-cortex-xdr-licenses"),
    ("API release notes", A + "api-release-notes"),
    ("Run XQL query APIs", A + "cortex-platform/run-xql-query-apis"),
    ("XQL query API", A + "cortex-platform/xql-query"),
    ("Endpoint Management API", A + "cortex-platform/endpoint-management"),
    ("Response Action API", A + "cortex-platform/response-action"),
    ("Cases APIs", A + "cases-apis/cases"),
    ("Issues APIs", A + "issues-apis/issues"),
    ("External Application Management API", A + "external-application-management/external-applications"),
    ("Broker VM tenant-side API overview", A + "broker-vm-tenant-side/broker-vm-tenant-overview"),
    ("Broker VM on-appliance API overview", A + "broker-vm-on-appliance/broker-vm-appliance-overview"),
    ("Managed Services (MTH/MDR reports) API", A + "managed-services/reports"),
    ("Cortex XDR license plan", X + "learn-about-cortex-xdr/cortex-xdr-license-plan"),
    ("Manage API keys", X + "configure-cortex-xdr/manage-api-keys"),
    ("Data ingestion methods", X + "insights-and-tips-cortex-xdr/data-and-platform-administration/data-ingestion-methods"),
    ("Set up an HTTP log collector to receive logs", X + "configure-cortex-xdr/cortex-xdr-data-sources/vendor-specific-data-sources/http-log-collector/set-up-an-http-log-collector-to-receive-logs"),
    ("Compute units usage", X + "configure-cortex-xdr/data-management/manage-compute-units/compute-units-usage"),
    ("Connectors", X + "configure-cortex-xdr/cortex-xdr-data-sources/connectors"),
    ("Cortex Marketplace", X + "configure-cortex-xdr/marketplace/cortex-marketplace"),
    ("What is an engine?", X + "detect-investigate-and-respond-to-threats/investigate-and-respond-to-cases/automation/engines/what-is-an-engine"),
    ("About the Cortex MCP server", X + "configure-cortex-xdr/configure-and-deploy-cortex-xdr/cortex-mcp-server"),
    ("Install the Cortex MCP server", X + "configure-cortex-xdr/configure-and-deploy-cortex-xdr/cortex-mcp-server/install-the-cortex-mcp-sever"),
    ("Use the Cortex MCP server", X + "configure-cortex-xdr/configure-and-deploy-cortex-xdr/cortex-mcp-server/use-the-cortex-mcp-server"),
    ("Create custom Cortex MCP server tools", X + "configure-cortex-xdr/configure-and-deploy-cortex-xdr/cortex-mcp-server/create-custom-cortex-mcp-server-tools"),
    ("Forward logs and data from Cortex XDR to external services", X + "onboard-cortex-xdr/post-deployment-steps/set-up-your-environment/data-and-log-forwarding/forward-logs-and-data-from-cortex-xdr-to-external-services"),
    ("Forward notifications to webhook", X + "onboard-cortex-xdr/post-deployment-steps/set-up-your-environment/data-and-log-forwarding/forward-logs-and-data-from-cortex-xdr-to-external-services/configure-external-applications-for-forwarding/forward-notifications-to-webhook"),
    ("Event forwarding and data portability", X + "insights-and-tips-cortex-xdr/data-and-platform-administration/event-forwarding-and-data-portability"),
    ("Cortex Developer Docs Marketplace (content packs)", "https://cortex.marketplace.pan.dev/marketplace/"),
]
IDX = {t: n for n, (t, _) in enumerate(SOURCES, 1)}


def c(*titles):
    return "".join(f"<sup class=cite>[{IDX[t]}]</sup>" for t in titles)


def esc(s):
    return html.escape(s, quote=False)


def appendix():
    out = ['<h2 class="pb">Appendix: every documented Cortex XDR 6.x API operation</h2>',
           f'<p>{len(CATALOG)} operations from the public API reference, grouped as the reference groups them. '
           'Most classic endpoints are <code>POST</code> under <code>/public_api/v1/</code> with a JSON body; newer platform '
           'services (IAM, notifications, external applications) use REST verbs under <code>/platform/</code>. "License" '
           'shows the requirement stated on the API page (blank where the page states none). Follow the group link for '
           'request and response schemas.</p>']
    groups = {}
    for r in CATALOG:
        groups.setdefault(r["group"], []).append(r)
    for g, rows in groups.items():
        out.append(f'<div class="grp"><strong>{esc(g)}</strong> ({len(rows)})<a href="{rows[0]["page"]}">API reference →</a></div>')
        body = "".join(
            f'<tr><td class=m>{r["method"]}</td><td class=p>{esc(r["path"])}</td>'
            f'<td>{esc((r["tag"] + ": ") if r["tag"] and r["tag"] != g else "")}{esc(r["summary"])}</td>'
            f'<td class=l>{esc(r["license"])}</td></tr>' for r in rows)
        out.append(f'<table class="cat"><thead><tr><th>Method</th><th>Path</th><th>What it does</th><th>License</th>'
                   f'</tr></thead><tbody>{body}</tbody></table>')
    return "".join(out)


def build():
    p = []
    p.append(f"""
<h1>Cortex XDR cheat sheet: platform, licensing and API integrations</h1>
<p class="sub">Built from the public Cortex XDR documentation and the Cortex XDR 6.x API reference; checked December 2026.
Numbers in brackets point to the sources at the end. An appendix lists every documented API operation. Details change
between releases, so check the linked page before building against it.</p>

<h2>1. Cortex XDR in one page</h2>
<div class="cols"><div>
<p>Cortex XDR is a cloud-delivered (SaaS) detection and response platform. The console, analytics and storage run in Palo
Alto Networks' cloud; on-premises you deploy only lightweight components that collect data or run actions.{c("Data ingestion methods")}</p>
""")
    p.append(table(["License", "Use it for"], [
        ["<strong>XDR Pro EP</strong>", "On-premises hosts: detection, investigation and response, cases, analytics"],
        ["<strong>XDR EP Cloud</strong>", "Cloud VMs and all containerized workloads"],
        ["<strong>XDR ONE</strong>", "Everything in Pro plus Agentic Endpoint Security (AES)"],
    ], center_from=9))
    p.append(f"""<p>License status lives under <em>Settings → Cortex License</em>. Each API page states which license or add-on it
needs; calling an API you aren't licensed for returns HTTP 402.{c("Cortex XDR license plan", "Understand Cortex XDR licenses (API)")}</p>
</div><div>
<h3>Add-ons that matter for integrations{c("Cortex XDR license plan")}</h3>
<ul>
<li><strong>Data Collection:</strong> third-party log ingestion (required for the HTTP Log Collector).</li>
<li><strong>Extended Compute Units:</strong> more XQL query capacity for APIs and cold storage.</li>
<li><strong>GB / Endpoint Event Forwarding:</strong> export parsed logs or raw agent telemetry.</li>
<li><strong>Forensics, Host Insights, ITDR, Cloud Posture Management, Cloud Runtime Security, Application
Security, Attack Surface Management, Exposure Management, XTI, Advanced Email Security, DLP:</strong> each unlocks its own API group (see the appendix's License column).</li>
</ul>
<h3>Agent types by license{c("Cortex XDR license plan")}</h3>
<p><strong>Standard</strong> with every license; <strong>Cloud Optimized</strong> needs XDR Pro, XDR ONE or Cloud Runtime
Security; <strong>Targeted</strong> needs AES or XDR ONE.</p>
</div></div>

<h2>2. Every way to integrate with Cortex XDR</h2>
""")
    p.append(table(["Path", "Direction", "What it's for", "Key facts"], [
        [f"<strong>Public REST API</strong>{c('Get started with Cortex XDR 6.x APIs')}", "In and out",
         "Pull cases, issues, endpoints, assets and audit logs; push IOCs, rules and lookups; run response actions and XQL",
         f"{len(CATALOG)} documented operations; API key + key ID; RBAC and scope per key"],
        [f"<strong>HTTP Log Collector</strong>{c('Set up an HTTP log collector to receive logs')}", "In",
         "Any source that can POST logs over HTTPS", "Raw, JSON, CEF or LEEF; gzip optional; up to 80,000 events/s; Data Collection add-on"],
        [f"<strong>Broker VM applets</strong>{c('Data ingestion methods', 'Broker VM tenant-side API overview')}", "In",
         "On-prem sources that can't reach the cloud", "Syslog (CEF, LEEF, raw), Windows Event Collector, database, CSV, FTP, Kafka, NetFlow; manageable by API"],
        [f"<strong>XDR Collector</strong>{c('Data ingestion methods')}", "In", "Host logs without the full agent",
         "Windows event logs and Linux log files (Filebeat/Winlogbeat-based profiles)"],
        [f"<strong>Connectors and native collectors</strong>{c('Connectors', 'Data ingestion methods')}", "In (and actions)",
         "SaaS, identity and cloud sources", "Microsoft 365, Okta, Entra ID, Zscaler, Google Workspace; S3, Event Hub, Pub/Sub; vault credentials"],
        [f"<strong>Marketplace integrations + engines</strong>{c('Cortex Marketplace', 'What is an engine?')}", "Both",
         "Alerts, enrichment and two-way actions with EDR, email, vuln management, ITSM", "Content packs (integrations, playbooks, scripts); engines run them inside your network over outbound TCP 443"],
        [f"<strong>Notification forwarding</strong>{c('Forward logs and data from Cortex XDR to external services')}", "Out",
         "Push issues, cases and audit logs", "Email, Slack, syslog, Splunk, Amazon SQS, Amazon S3, webhook, AWS Security Hub"],
        [f"<strong>Event Forwarding add-on</strong>{c('Event forwarding and data portability')}", "Out",
         "Bulk export to a SIEM or data lake", "Gzipped line-delimited JSON in a temporary Google Cloud Storage bucket (14 days); optional Pub/Sub notices"],
        [f"<strong>Cortex MCP server</strong>{c('About the Cortex MCP server')}", "Both", "Drive Cortex from an AI assistant",
         "Runs locally (Docker or Python 3.13+); uses the public APIs and their quotas; custom tools in OpenAPI or Python"],
    ], center_from=9))

    p.append(f"""
<h2>3. API fundamentals</h2>
<div class="cols"><div>
<h3>Credentials{c("Create a new API key", "Get your Cortex XDR API key ID", "Get your FQDN", "Manage API keys")}</h3>
<ol style="padding-left:16px;margin:2px 0 6px">
<li><em>Settings → Configurations → Integrations → API Keys → New Key.</em></li>
<li>Pick a <strong>security level</strong>: <strong>Standard</strong> (the key is sent as-is; works with cURL) or
<strong>Advanced</strong> (the key is hashed with a nonce and timestamp to stop replay attacks; needs a script).</li>
<li>Pick a <strong>role</strong> (predefined or custom). Optionally add a comment, an <strong>expiration date</strong> and,
when Scope-Based Access Control is on, a <strong>scope</strong> (assets, cases and issues, endpoints).</li>
<li>Copy the key; it's shown only once. The table's <strong>ID</strong> column is the key ID.</li>
<li><strong>Copy API URL</strong> gives the tenant FQDN; <strong>View Examples</strong> copies a Python sample.</li>
</ol>
<h3>Request shape</h3>
<ul>
<li>Base URL: <code>https://api-{{fqdn}}/public_api/v1/&lt;api&gt;/&lt;call&gt;</code>.{c("Make your first API call")}</li>
<li>Headers: <code>x-xdr-auth-id: &lt;key ID&gt;</code>, <code>Authorization: &lt;key&gt;</code>,
<code>Content-Type: application/json</code>. Advanced keys add <code>x-xdr-timestamp</code> and <code>x-xdr-nonce</code>.</li>
<li>Most calls are <code>POST</code> with <code>{{"request_data": {{...}}}}</code>: <code>filters</code> (field, operator,
value), <code>search_from</code>/<code>search_to</code> for paging, and <code>sort</code>.{c("Endpoint Management API", "Cases APIs")}</li>
<li>Filters combine with AND only; <code>get_endpoint</code> returns at most 100 results per call.{c("Endpoint Management API")}</li>
<li>Newer services use REST verbs under <code>/platform/…</code> (IAM, alert notification rules, external applications).{c("API release notes")}</li>
</ul>
</div><div>
<h3>Status codes{c("Endpoint Management API")}</h3>
""")
    p.append(table(["Code", "Meaning"], [
        ["200", "Success"],
        ["400", "Bad request (invalid JSON or parameters)"],
        ["401", "Authentication failed: wrong key, key ID, or Advanced-key hash"],
        ["402", "The tenant lacks the license this API needs"],
        ["403", "The key's role lacks the RBAC permission"],
        ["500", "Internal or communication error"],
    ], center_from=9))
    p.append(f"""
<h3>Advanced-key signing (Python){c("Make your first API call")}</h3>
<pre>nonce = "".join(secrets.choice(ascii_letters + digits) for _ in range(64))
ts = int(datetime.now(timezone.utc).timestamp()) * 1000
h = {{"x-xdr-timestamp": str(ts), "x-xdr-nonce": nonce,
     "x-xdr-auth-id": str(key_id),
     "Authorization": sha256(f"{{key}}{{nonce}}{{ts}}".encode()).hexdigest()}}
requests.post(f"https://api-{{fqdn}}/public_api/v1/endpoints/get_endpoint",
              headers=h, json={{"request_data": {{}}}})</pre>
<h3>Standard key (cURL)</h3>
<pre>curl -X POST https://api-{{fqdn}}/public_api/v1/issue/search \\
  -H "x-xdr-auth-id: $KEY_ID" -H "Authorization: $KEY" \\
  -H "Content-Type: application/json" -d '{{"request_data":{{}}}}'</pre>
<p><strong>Rate limits:</strong> the reference doesn't publish a general per-key rate limit. The stated limits are per API:
for example, up to four XQL queries in parallel and the daily compute-unit quota.{c("XQL query API", "Compute units usage")}</p>
</div></div>

<h2>4. Running XQL over the API{c("Run XQL query APIs", "XQL query API", "Compute units usage")}</h2>
<div class="cols"><div>
<ol style="padding-left:16px;margin:2px 0 6px">
<li><code>xql/start_xql_query</code>: send the query, a timeframe and (for MSSPs) tenants; returns an execution ID.</li>
<li><code>xql/get_query_results</code>: poll with the ID; returns up to 1,000 rows (JSON or CSV) and the query's cost.</li>
<li><code>xql/get_query_results_stream</code>: fetch larger result sets with the stream ID.</li>
<li><code>xql/get_quota</code>: check remaining quota before heavy jobs.</li>
</ol>
<p>Any key role can run XQL. Up to <strong>four queries run in parallel</strong>. For MSSP child tenants, <code>sort</code>
isn't guaranteed.</p>
</div><div>
<ul>
<li><strong>Quota:</strong> XQL API and cold-storage queries consume <strong>compute units (CU)</strong> from a free
daily quota sized to the license; a query without enough quota fails.</li>
<li>New tenants get a 30-day trial with 1/12 of the annual CU. You can set a daily consumption limit, and the
<strong>Extended Compute Units</strong> add-on adds 1 CU per day for a year. Unused CU don't roll over.</li>
<li>Track cost per query under <em>Settings → Configurations → Data Management → Compute Unit Consumption</em>.</li>
<li>The MCP server's XQL calls draw on the same quota.{c("Install the Cortex MCP server")}</li>
</ul>
</div></div>

<h2>5. Integration recipes and the calls behind them</h2>
""")
    p.append(table(["Goal", "Calls", "Notes"], [
        [f"<strong>SOAR / ITSM ticket sync</strong>{c('Cases APIs', 'Issues APIs')}",
         "<code>case/search</code>, <code>issue/search</code>, <code>case/artifacts/{id}</code>, <code>case/timeline/{id}</code>, "
         "<code>case/update/{id}</code>, <code>issue/{id}</code>, <code>entries/insert</code>",
         "Poll with a time filter (for example last update time) and sort; write status, assignee and War Room notes back"],
        [f"<strong>Push notifications instead of polling</strong>{c('External Application Management API', 'Forward notifications to webhook')}",
         "<code>/platform/integration/v1/external-application</code>, <code>/platform/notifications/v1/rule</code>",
         "Create webhook, Splunk, SQS, S3, syslog or AWS Security Hub targets and forwarding rules as code; webhooks need egress allowed in Cortex Gateway and use Cortex's own JSON payload"],
        [f"<strong>Automated containment</strong>{c('Response Action API')}",
         "<code>endpoints/isolate</code>, <code>unisolate</code>, <code>scan</code>, <code>abort_scan</code>, "
         "<code>endpoints/quarantine</code>, <code>restore</code>, <code>file_retrieval</code>, "
         "<code>hash_exceptions/blocklist</code>, <code>allowlist</code>",
         "Actions are asynchronous: poll <code>actions/get_action_status</code> with the returned action ID"],
        [f"<strong>Run scripts on endpoints</strong>{c('Endpoint Management API')}",
         "<code>scripts/get_scripts</code>, <code>run_script</code>, <code>run_snippet_code_script</code>, "
         "<code>get_script_execution_status</code>, <code>get_script_execution_results</code>",
         "Use library scripts or a Python snippet; results and files come back per endpoint"],
        [f"<strong>Threat intel in</strong>{c('Get started with Cortex XDR 6.x APIs')}",
         "<code>indicators/insert_jsons</code>, <code>insert_csv</code>, <code>bioc/insert</code>, "
         "<code>correlations/insert</code>, <code>yara/insert</code>",
         "Feed IOCs from a TIP; manage BIOCs, correlation and YARA rules as code"],
        [f"<strong>Enrichment tables</strong>{c('XQL query API')}",
         "<code>xql/add_dataset</code>, <code>xql/lookups/add_data</code>, <code>get_data</code>, <code>remove_data</code>",
         "Keep CMDB, VIP or allowlist data in lookup datasets that queries and rules join on"],
        [f"<strong>Inventory sync</strong>{c('Endpoint Management API')}",
         "<code>endpoints/get_endpoint</code>, <code>assets</code>, <code>assets/{id}</code>, <code>tags/agents/assign</code>",
         "Feed a CMDB; tag endpoints from outside systems; pages of 100 endpoints"],
        [f"<strong>SIEM / audit</strong>{c('Get started with Cortex XDR 6.x APIs')}",
         "<code>audits/management_logs</code>, <code>audits/agents_reports</code>, XQL API",
         "Or forward audit logs over syslog without code"],
        [f"<strong>Fleet and agent operations</strong>{c('Endpoint Management API')}",
         "<code>distributions/create</code>, <code>get_dist_url</code>, <code>endpoints/upgrade</code>, "
         "<code>configurations/agent/*</code>",
         "Build installers in a pipeline, schedule upgrades, manage auto-upgrade and content settings"],
        [f"<strong>Managed services workflow</strong>{c('Managed Services (MTH/MDR reports) API')}",
         "<code>mth/child/get_all_reports</code>, <code>report/update/status</code>, <code>add_comment</code>",
         "Sync Unit 42 MTH/MDR reports into your ticketing system"],
        [f"<strong>Broker VM as code</strong>{c('Broker VM tenant-side API overview', 'Broker VM on-appliance API overview')}",
         "Tenant: <code>brokers/registration_token</code>, <code>applets/…/activate</code>; appliance: <code>auth/token</code>, <code>register</code>, <code>network/*</code>",
         "The appliance API issues a 10-minute bearer token; register a broker and configure proxy, NTP and certificates without the UI"],
    ], center_from=9))

    p.append(f"""
<h2>6. Ingest and export details</h2>
<div class="cols"><div>
<h3>HTTP Log Collector{c("Set up an HTTP log collector to receive logs")}</h3>
<ul>
<li>Create it in <em>Settings → Data Sources &amp; Integrations → + Add New → HTTP</em>; choose compression, log format
(Raw, JSON, CEF, LEEF), vendor and product, and an optional multiline regex; <strong>Save &amp; Generate Token</strong>.</li>
<li>Send <code>POST https://api-{{tenant}}/logs/v1/event</code> with <code>Authorization: &lt;token&gt;</code>; separate events
with new lines.</li>
<li>Data lands in a <code>&lt;vendor&gt;_&lt;product&gt;_raw</code> dataset for XQL and correlation rules.</li>
</ul>
<h3>Marketplace, connectors and engines{c("Cortex Marketplace", "Connectors", "What is an engine?")}</h3>
<ul>
<li>Content packs (integrations, playbooks, scripts) from Palo Alto Networks and partners; browse in <em>Settings →
Configurations → Marketplace</em> or at cortex.marketplace.pan.dev.</li>
<li><strong>Connectors</strong> bundle a vendor's log collection and actions into one wizard, with credentials kept in the
vault (<em>Settings → Configurations → Integrations → Credentials</em>).</li>
<li>An <strong>engine</strong> runs integrations and playbook actions on a machine inside your network; it always initiates
the connection to the tenant (TCP 443).</li>
</ul>
</div><div>
<h3>Outbound forwarding{c("Forward logs and data from Cortex XDR to external services")}</h3>
""")
    p.append(table(["Data", "Email", "Slack", "Syslog", "Splunk, SQS, S3, webhook", "AWS Security Hub"], [
        ["Issues", Y, Y, Y, Y, Y],
        ["Cases", Y, Y, N, Y, N],
        ["Agent audit logs", Y, N, Y, N, N],
        ["Management audit logs", Y, N, Y, N, N],
    ]))
    p.append(f"""
<h3>Cortex MCP server{c("About the Cortex MCP server", "Install the Cortex MCP server", "Use the Cortex MCP server", "Create custom Cortex MCP server tools")}</h3>
<ul>
<li>Download from <em>Settings → Configurations → Integrations → Cortex MCP Server</em>; run in Docker or a Python 3.13+
Poetry environment; works with any MCP client.</li>
<li>Needs the API URL, a key and key ID. Use a Standard key with the least privilege: the default link pre-fills the
Viewer role and an expiry.</li>
<li>Built-in tools (read-only) include <code>get_cases</code>, <code>get_issues</code>, <code>get_assets</code>,
<code>get_filtered_endpoints</code> and <code>get_assessment_profile_results</code>; <code>update</code> pulls new ones.</li>
<li>Add your own tools as OpenAPI YAML in <code>custom_components/openapi</code> or Python modules (subclass
<code>BaseModule</code>); custom tools can write, such as isolating an endpoint.</li>
</ul>
</div></div>

<h2>7. What's new in the 6.x API{c("API release notes")}</h2>
<ul>
<li><strong>6.0:</strong> YARA rules and on-demand YARA scans; AWS Security Hub as a forwarding target; issue exclusion rules;
create and delete SSO users; analytics (ABIOC) severity overrides; case search by resolution SLA; vulnerability findings
paging up to 10,000.</li>
<li><strong>5.2:</strong> case timeline read and write; endpoint tag creation; CIEM access queries; Broker VM APIs split into
tenant-side and on-appliance specs.</li>
</ul>
""")
    src = "".join(f'<li><a href="{u}">{t}</a><br><span class="u">{u}</span></li>' for t, u in SOURCES)
    p.append(f'<h2>Sources (public)</h2><ol class="src">{src}</ol>')
    p.append('<p class="foot">An independent summary of public Palo Alto Networks documentation, written in our own words. '
             'It is not an official Palo Alto Networks document.</p>')
    p.append(appendix())
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Cortex XDR API cheat sheet</title>'
            f'<style>{CSS}</style></head><body>{"".join(p)}</body></html>')


if __name__ == "__main__":
    to_pdf(build(), ROOT / "assets/docs/cortex-xdr-api-cheatsheet.pdf")
