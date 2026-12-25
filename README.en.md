# List WeChat Official Account articles by account ID

[简体中文](README.zh-CN.md) · [OneFeedAPI](README.md)

## Turn a WeChat Official Account response into a reading list

From the repository root, run this offline check with Python 3. No key or network access is needed.

```sh
python3 report.py --input sample.json
```

Two rows share ID 01. The first contains the article URL and the second repeats the ID. The report keeps one article. For a weekly digest, retain the source account ID with each file so separate publishers stay distinct.

For a spreadsheet, open [sample.json](sample.json) in the [Chrome exporter](https://github.com/onefeedapi/social-data-exporter) and save CSV. The extension exports the original fields after ID deduplication. Python computes the report above.

[API parameters and pricing](https://onefeedapi.com/apis/wechat_mp/accounts/articles/list/) · Apify listings (availability varies) · [Official Account articles](https://apify.com/onefeedapi/wechat-official-account-articles)

Merge dated exports with the [RSS tool](https://github.com/onefeedapi/wechat-feed-reader). When titles change, use this [revision check](https://github.com/onefeedapi/creator-desk/tree/main/wechat-reissue) to keep distinct URLs.


Start with a publisher ID for a weekly reading list. The two records in the example share article ID 01, so the output has one entry. Leave its publication date unknown when the source omits it.

<!-- task-install -->

## Compare WeChat sharing rates

[Review instructions](https://github.com/onefeedapi/skills/tree/main/wechat-article-engagement)

```sh
npx skills add onefeedapi/skills --skill wechat-article-engagement
```

Use saved figures only. A has 30 shares on 2,000 reads and B has 16 on 800. B leads 20 to 15 per thousand. Check snapshot times before interpreting the gap.

<details>
<summary>Other tasks — choose one command</summary>

[wechat-editorial-questions](https://github.com/onefeedapi/skills/tree/main/wechat-editorial-questions)

`npx skills add onefeedapi/skills --skill wechat-editorial-questions`

[wechat-reader-corrections](https://github.com/onefeedapi/skills/tree/main/wechat-reader-corrections)

`npx skills add onefeedapi/skills --skill wechat-reader-corrections`

</details>

<!-- /task-install -->

## [WeChat Official Account RSS](https://onefeedapi.com/apis/wechat_mp/accounts/articles/list/?utm_source=github&utm_medium=referral&utm_campaign=wechat-api&utm_content=rss)

Use the original account ID. Each article URL becomes an RSS guid, so two articles with the same headline survive. This creates a local snapshot. Start a new run to refresh it. Nothing is hosted or scheduled. Four sample records across two pages produce three rows.

```sh
cd examples/rss
python3 runner.py --steps 1
python3 runner.py
python3 -m unittest -q
```

Offline by default. See ~/.onefeedapi-examples/wechat-api-rss/demo. To opt in, set ONEFEED_API_KEY and replace id in a copy of input.json named own.json. Cap per page $0.02. Repeat the same command to resume. Expired cursors stop the export.

`python3 runner.py --live --run batch01 --input own.json --budget 0.04 --steps 2`

## Try the example and check the result

Run from the repository root.
```sh
python3 report.py
```
First record from the [input fixture](sample.json).
```json
{
  "id": "01",
  "title": "春季读书单",
  "url": "https://example.org/a"
}
```
Computed report excerpt
```json
{
  "id": "01",
  "title": "春季读书单",
  "published_at": null,
  "url": "https://example.org/a"
}
```

## Endpoint reference

- [WeChat Official Account articles](https://onefeedapi.com/apis/wechat_mp/accounts/articles/list/?utm_source=github&utm_medium=referral&utm_campaign=wechat-api&utm_content=reference_en)

Use only public data you are authorized to process. Sample records are fictional. Live calls may incur charges. Review the price and set a budget before requesting another page.

[Sign up for trial credit](https://onefeedapi.com/en/console/?utm_source=github&utm_medium=referral&utm_campaign=wechat-api&utm_content=guide_en&capability=wechat_mp.accounts.articles.list) · [Pricing](https://onefeedapi.com/pricing/?utm_source=github&utm_medium=referral&utm_campaign=wechat-api&utm_content=guide_en)
