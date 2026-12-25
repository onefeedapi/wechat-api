# 微信公众号历史文章列表 API · List WeChat Official Account articles by account ID

[中文教程](README.zh-CN.md) · [English guide](README.en.md)

[Export sample.json to CSV in Chrome · 离线导出表格](https://github.com/onefeedapi/social-data-exporter)

把不同日期导出的清单交给 [RSS 工具](https://github.com/onefeedapi/wechat-feed-reader)合并。遇到标题变更或同名文章，按[修订核对样例](https://github.com/onefeedapi/creator-desk/tree/main/wechat-reissue)保留不同原文链接。

Merge dated exports with the [RSS tool](https://github.com/onefeedapi/wechat-feed-reader). When titles change, use this [revision check](https://github.com/onefeedapi/creator-desk/tree/main/wechat-reissue) to keep distinct URLs.


[免费注册并领取试用额度](https://onefeedapi.com/console/?utm_source=github&utm_medium=referral&utm_campaign=wechat-api&utm_content=readme_zh&capability=wechat_mp.accounts.articles.list) · [查看定价](https://onefeedapi.com/zh/pricing/?utm_source=github&utm_medium=referral&utm_campaign=wechat-api&utm_content=readme_zh) · [Sign up for trial credit](https://onefeedapi.com/en/console/?utm_source=github&utm_medium=referral&utm_campaign=wechat-api&utm_content=readme_en&capability=wechat_mp.accounts.articles.list) · [Pricing](https://onefeedapi.com/pricing/?utm_source=github&utm_medium=referral&utm_campaign=wechat-api&utm_content=readme_en)

Build a reading list from one public account. 按文章 ID 去重，缺失 ID 时用原文链接。请使用公众号编号，示例编号为占位值。

[中文接口说明](https://onefeedapi.com/zh/apis/wechat_mp/accounts/articles/list/?utm_source=github&utm_medium=referral&utm_campaign=wechat-api) · [API reference](https://onefeedapi.com/apis/wechat_mp/accounts/articles/list/?utm_source=github&utm_medium=referral&utm_campaign=wechat-api)

<!-- task-install -->

## 公众号分享率的分母 · Compare WeChat sharing rates

[查看技能说明 · Review instructions](https://github.com/onefeedapi/skills/tree/main/wechat-article-engagement)

```sh
npx skills add onefeedapi/skills --skill wechat-article-engagement
```

仅用样本。文章 A 有 2000 阅读、30 分享，B 有 800 阅读、16 分享。按每千次阅读的分享数排序，再说明缺少采样时间的影响。

Use saved figures only. A has 30 shares on 2,000 reads and B has 16 on 800. B leads 20 to 15 per thousand. Check snapshot times before interpreting the gap.

<details>
<summary>其他任务 · Choose one command</summary>

[公众号精选留言追问整理 · wechat-editorial-questions](https://github.com/onefeedapi/skills/tree/main/wechat-editorial-questions)

`npx skills add onefeedapi/skills --skill wechat-editorial-questions`

[公众号精选留言勘误 · wechat-reader-corrections](https://github.com/onefeedapi/skills/tree/main/wechat-reader-corrections)

`npx skills add onefeedapi/skills --skill wechat-reader-corrections`

</details>

<!-- /task-install -->

## [公众号历史文章转 RSS](https://onefeedapi.com/zh/apis/wechat_mp/accounts/articles/list/?utm_source=github&utm_medium=referral&utm_campaign=wechat-api&utm_content=rss)

填公众号原始 ID。用文章链接作为 RSS 的 guid，重名文章保留。每次生成的是本地快照，换一个运行名才会取新数据，示例不会自动发布或定时请求。 示例两页 4 条输入去重后输出 3 条。

```sh
cd examples/rss
python3 runner.py --steps 1
python3 runner.py
python3 -m unittest -q
```

默认离线，结果在用户目录 .onefeedapi-examples/wechat-api-rss/demo。真实采集需自行设置 ONEFEED_API_KEY，复制 input.json 为 own.json 并替换 id。每页上限 $0.02，两页最多 $0.04。用相同命令续取，游标过期会停止。

`python3 runner.py --live --run batch01 --input own.json --budget 0.04 --steps 2`

## 本地运行 · Offline demo

Python 3.9+ · No key or installation required. All demo records are synthetic.

```sh
git clone https://github.com/onefeedapi/wechat-api.git
cd wechat-api
python3 report.py
python3 -m unittest
```

<details><summary>示例输出 · Sample output</summary>

```json
{
  "source": "demo",
  "items_received": 2,
  "report": [
    {
      "id": "01",
      "title": "春季读书单",
      "published_at": null,
      "url": "https://example.org/a"
    }
  ],
  "has_more": false,
  "billing": null
}
```
</details>

Use `python3 report.py --input private/page.json` to analyze a saved OneFeedAPI page locally. Keep customer data outside version control. Missing values remain unknown.

## 实时查询 · One paid page

`GET /v1/wechat_mp/accounts/articles/list` · `wechat_mp.accounts.articles.list`

```json
{
  "id": "YOUR_PUBLIC_ACCOUNT_ID",
  "tab": "articles"
}
```

Install the [Python SDK](https://github.com/onefeedapi/onefeedapi-python) and set ONEFEED_API_KEY in your local secret manager. Check [current pricing](https://onefeedapi.com/pricing/?utm_source=github&utm_medium=referral&utm_campaign=wechat-api) first. Replace the example input with a public account ID.

```sh
python3 -m pip install onefeedapi
python3 report.py --live "YOUR_PUBLIC_ACCOUNT_ID" --max-price 0.02
```

仅显式使用 `--live` 才发起查询。每次运行只取一页，不会自动翻页或重试。上限单位为美元。失败请求不扣费，成功返回空列表可能计费，请核对回执。单页样本不能代表全平台。

Each live run creates a new request. Successful empty pages may use credits. Failed requests are free. Check the receipt before running again. Never share credentials or raw customer records in issues.

**[公众号文章去重](https://onefeedapi.com/zh/apis/wechat_mp/accounts/articles/list/?utm_source=github&utm_medium=referral&utm_campaign=wechat-api&utm_content=field_note)**

同一篇文章可能在翻页时再次出现。先按文章 ID 查重，缺失时再用原文链接，避免误删标题相同的不同文章。

Use the source link as a fallback identity when article IDs are missing.

## [公众号文章归档](https://onefeedapi.com/zh/guides/wechat-official-account-articles/?utm_source=github&utm_medium=referral&utm_campaign=wechat-api&utm_content=wechat-article-archive) · [WeChat article archive](https://onefeedapi.com/guides/wechat-official-account-articles/?utm_source=github&utm_medium=referral&utm_campaign=wechat-api&utm_content=wechat-article-archive)

示例 · 清单有三条链接 A、B、A，只有 A 有正文。按链接去重应保留两行，B 标记缺正文，不能把两次 A 算成两篇。

Example · For links A, B, A with text only for A, keep two index rows. Flag B for recovery and export one complete article.

[查看技能 · Review skill](https://github.com/onefeedapi/skills/tree/main/wechat-article-archive/SKILL.md)

`npx skills add onefeedapi/skills --skill wechat-article-archive`

[在 Apify 预览费用 · Preview costs on Apify](https://apify.com/onefeedapi/wechat-official-account-articles)
