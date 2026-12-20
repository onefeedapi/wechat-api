# 微信公众号历史文章列表 API

[English](README.en.md) · [OneFeedAPI](README.md)

做每周阅读清单时传公众号编号，避免传入单篇文章的链接。样例的两条记录共用编号 01，输出只保留一条。发布时间缺失时应留空。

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

[免费注册并领取试用额度](https://onefeedapi.com/console/?utm_source=github&utm_medium=referral&utm_campaign=wechat-api&utm_content=guide_zh) · [查看定价](https://onefeedapi.com/zh/pricing/?utm_source=github&utm_medium=referral&utm_campaign=wechat-api&utm_content=guide_zh)
