# Preparing a shareable review

A shareable report is a separate, audience-specific explanation.
It can accompany a full, focused or changes-only review.
It does not authorise distributing the report or changing the product.

1. Work from the evidence privately.
   Confirm the audience and public product label from the request.
   If unclear, assume a public audience and describe components generically.
   Do not save private working notes unless the user asks.
2. Write a fresh summary from approved facts.
   Preserve the decision, target markets, affected features, material uncertainties, prioritised actions, pass conditions and date.
   Distinguish observed behaviour from supplied claims and unavailable checks.
   Use broad evidence labels and public primary sources where needed.
   Use plain language such as “phone app” or “local test” when the internal name would disclose details.
3. Omit personal names and contact information, local or source paths, private domains, repositories, revision IDs, tickets, internal names, customer data, identifiers, precise locations, credentials, configuration, diagnostic dumps, unreleased plans and proprietary implementation details.
   Exclude tracking parameters, non-public URLs, hidden markup, comments, metadata and screenshots.
   Use only reviewed public HTTPS links with no query strings, or give the public source title when a safe link is unavailable.
   Never include the private register, links to it, private finding IDs or a reversible redaction key.
4. Review the entire result, including filename, link targets, tables, titles and any closing chat message.
   For a saved version, prepare a private temporary draft and run the local check below before copying it to an unused destination.
   Reword any questionable details and rerun.
   For chat, apply the same review before responding.
   If a detail cannot safely be shared, retain the affected decision and describe the missing evidence generically.

```sh
python3 -B scripts/check_shareable.py draft.md
```

The optional `--terms-file` argument accepts a local UTF-8 file with one owner-supplied restricted phrase per line.
Do not look for credentials or create lists of private data for this purpose.
The checker reports line numbers and categories only.
It flags some common disclosures and cannot determine whether an ordinary name, business fact or phrase is confidential.
Manually review the result even when the checker passes.
For a shareable summary validate continuity on the private analysis, in memory if necessary.
Label the result as a shareable summary, omit the internal register and never use the summary to close previous actions.
