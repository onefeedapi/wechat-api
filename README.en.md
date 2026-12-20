# List WeChat Official Account articles by account ID

[简体中文](README.zh-CN.md) · [OneFeedAPI](README.md)

Start with a publisher ID for a weekly reading list. The two records in the example share article ID 01, so the output has one entry. Leave its publication date unknown when the source omits it.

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

[Sign up for trial credit](https://onefeedapi.com/en/console/?utm_source=github&utm_medium=referral&utm_campaign=wechat-api&utm_content=guide_en) · [Pricing](https://onefeedapi.com/pricing/?utm_source=github&utm_medium=referral&utm_campaign=wechat-api&utm_content=guide_en)
