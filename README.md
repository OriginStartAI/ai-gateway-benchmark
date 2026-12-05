# AI Gateway Benchmark

<!-- originstart-community-credit:start -->
## Join the community · Claim $5 in GPT API credit

[<img src="assets/community-gpt-credit.png" alt="Join the OriginStart community and claim $5 in GPT API credit" width="320">](https://originstartai.com/community?utm_source=github&utm_medium=repo&utm_campaign=community_gpt_credit_20261205&utm_content=ai-gateway-benchmark_readme)

**[Join Discord or Telegram and claim your code](https://originstartai.com/community?utm_source=github&utm_medium=repo&utm_campaign=community_gpt_credit_20261205&utm_content=ai-gateway-benchmark_readme)** · [How claiming works](docs/community-gpt-api-credit.md)

Join one official community, request your personal code, then sign in to OriginStart and redeem it. One claim per OriginStart account across Discord and Telegram. The $5 API usage credit is valid for 30 days after redemption; it is not cash or a ChatGPT subscription.

Read the benchmark methodology and use a small authorized test workload. No performance results are claimed by this community offer.
<!-- originstart-community-credit:end -->

Transparent benchmark templates for measuring an OpenAI-compatible AI gateway.

This repository helps developers measure:

- request success rate,
- P50 / P95 latency,
- first-token latency for streaming,
- error categories,
- cost assumptions,
- weekly trend snapshots.

The first version is public-safe and does not include private provider keys, internal routing details, or private infrastructure addresses.

## Quickstart

```powershell
Copy-Item .env.example .env
python .\scripts\benchmark_chat.py --runs 3
```

## Environment

```env
OPENAI_BASE_URL=https://your-gateway.com/v1
OPENAI_API_KEY=sk-example-xxx
OPENAI_MODEL=example-model
```

## Output

The script prints JSON Lines so results can be appended to `data/manual-runs.jsonl`.

```json
{"ok":true,"latency_ms":1234,"status_code":200,"model":"example-model"}
```

## Public Reporting Rules

- Publish aggregate numbers only.
- Do not publish raw prompts containing private data.
- Do not publish real API keys.
- Do not publish private provider URLs, server IPs, or routing internals.
- If a run fails, keep the failure visible and explain the likely cause.

## Suggested Weekly Metrics

| Metric | Why it matters |
|---|---|
| Success rate | Shows basic reliability. |
| P50 latency | Shows typical user experience. |
| P95 latency | Shows tail behavior. |
| Error categories | Shows whether failures are user, provider, or gateway issues. |
| First-token latency | Shows streaming responsiveness. |

## License

MIT
