# 微信公众号历史文章列表 API · List WeChat Official Account articles by account ID

[中文教程](README.zh-CN.md) · [English guide](README.en.md)

[免费注册并领取试用额度](https://onefeedapi.com/console/?utm_source=github&utm_medium=referral&utm_campaign=wechat-api&utm_content=readme_zh) · [查看定价](https://onefeedapi.com/zh/pricing/?utm_source=github&utm_medium=referral&utm_campaign=wechat-api&utm_content=readme_zh) · [Sign up for trial credit](https://onefeedapi.com/en/console/?utm_source=github&utm_medium=referral&utm_campaign=wechat-api&utm_content=readme_en) · [Pricing](https://onefeedapi.com/pricing/?utm_source=github&utm_medium=referral&utm_campaign=wechat-api&utm_content=readme_en)

Build a reading list from one public account. 按文章 ID 去重，缺失 ID 时用原文链接。请使用公众号编号，示例编号为占位值。

[中文接口说明](https://onefeedapi.com/zh/apis/wechat_mp/accounts/articles/list/?utm_source=github&utm_medium=referral&utm_campaign=wechat-api) · [API reference](https://onefeedapi.com/apis/wechat_mp/accounts/articles/list/?utm_source=github&utm_medium=referral&utm_campaign=wechat-api)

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

仅显式使用 `--live` 才发起查询。每次运行只取一页，不会自动翻页或重试。上限单位为美元。空结果或部分异常也可能收费，请核对回执。单页样本不能代表全平台。

Each live run creates a new request. Empty pages and some errors can incur charges. Check the receipt before running again. Never share credentials or raw customer records in issues.

**[公众号文章去重](https://onefeedapi.com/zh/apis/wechat_mp/accounts/articles/list/?utm_source=github&utm_medium=referral&utm_campaign=wechat-api&utm_content=field_note)**

同一篇文章可能在翻页时再次出现。先按文章 ID 查重，缺失时再用原文链接，避免误删标题相同的不同文章。

Use the source link as a fallback identity when article IDs are missing.
