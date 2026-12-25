# 微信公众号历史文章列表 API

[English](README.en.md) · [OneFeedAPI](README.md)

[Export sample.json to CSV in Chrome · 离线导出表格](https://github.com/onefeedapi/social-data-exporter)

把不同日期导出的清单交给 [RSS 工具](https://github.com/onefeedapi/wechat-feed-reader)合并。遇到标题变更或同名文章，按[修订核对样例](https://github.com/onefeedapi/creator-desk/tree/main/wechat-reissue)保留不同原文链接。


做每周阅读清单时传公众号编号，避免传入单篇文章的链接。样例的两条记录共用编号 01，输出只保留一条。发布时间缺失时应留空。

<!-- task-install -->

## 公众号分享率的分母

[查看技能说明](https://github.com/onefeedapi/skills/tree/main/wechat-article-engagement)

```sh
npx skills add onefeedapi/skills --skill wechat-article-engagement
```

仅用样本。文章 A 有 2000 阅读、30 分享，B 有 800 阅读、16 分享。按每千次阅读的分享数排序，再说明缺少采样时间的影响。

<details>
<summary>其他任务，按需选择一条命令</summary>

[公众号精选留言追问整理](https://github.com/onefeedapi/skills/tree/main/wechat-editorial-questions)

`npx skills add onefeedapi/skills --skill wechat-editorial-questions`

[公众号精选留言勘误](https://github.com/onefeedapi/skills/tree/main/wechat-reader-corrections)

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

## 示例与结果核对

在仓库根目录运行。
```sh
python3 report.py
```
以下是 [样例输入](sample.json) 中的第一条记录。
```json
{
  "id": "01",
  "title": "春季读书单",
  "url": "https://example.org/a"
}
```
脚本计算结果节选
```json
{
  "id": "01",
  "title": "春季读书单",
  "published_at": null,
  "url": "https://example.org/a"
}
```

## 相关接口与参数

- [微信公众号文章列表](https://onefeedapi.com/zh/apis/wechat_mp/accounts/articles/list/?utm_source=github&utm_medium=referral&utm_campaign=wechat-api&utm_content=reference_zh)

仅使用已授权的公开数据。样例中的记录是虚构的。实时请求可能计费，翻页前请查看单次费用并设置预算。

[免费注册并领取试用额度](https://onefeedapi.com/console/?utm_source=github&utm_medium=referral&utm_campaign=wechat-api&utm_content=guide_zh&capability=wechat_mp.accounts.articles.list) · [查看定价](https://onefeedapi.com/zh/pricing/?utm_source=github&utm_medium=referral&utm_campaign=wechat-api&utm_content=guide_zh)
