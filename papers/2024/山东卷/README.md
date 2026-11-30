# 2024 年山东卷 · 证据与说明

## 1. 试卷信息

| 项目 | 内容 |
| --- | --- |
| 卷头 | 山东省 2024 年普通高中学业水平等级考试 地理 |
| 满分 / 时长 | 100 分 / 90 分钟 |
| 结构 | 选择题 15×3＝45；非选择题 16（14）17（12）18（14）19（15）共 55 分 |
| 数据文件 | [data/2024/山东卷.yaml](../../../data/2024/山东卷.yaml) |
| 验证结论 | 双域题干一致；答案采用官方解读版，已记录与网络答案页的冲突；无评分细则 |

## 2. 来源

| 域名 | 标题 | 形式 | 归档文件 | 用途 |
| --- | --- | --- | --- | --- |
| gaokao.cn | 山东省 2024 年普通高中学业水平等级考试 地理（试题/答案） | PDF 文字版 8 页＋答案 PDF | [sources/gaokao.cn-1.pdf](sources/gaokao.cn-1.pdf)、[sources/gaokao.cn-2.pdf](sources/gaokao.cn-2.pdf) | 题干、题号、分值、参考答案（含错误答案页） |
| gaokaozhitongche.com | 2024山东高考（新高考Ⅰ卷）地理真题及参考答案 | 网页文本 | [sources/gaokaozhitongche.com.txt](sources/gaokaozhitongche.com.txt) | 题干、题号、分值核对 |
| qq.com | 【重温真题】山东省2024年普通高中学业水平等级考试地理（含官方解析） | 网页文本摘录（微信反爬） | [sources/qq.com.txt](sources/qq.com.txt) | 官方答案键、非选择题参考答案与小问分值 |

访问日期：2026-11-29。详见 [sources/SOURCES.md](sources/SOURCES.md)。

## 3. 比对记录

1. **题干**：gaokao.cn 试题 PDF 与 gaokaozhitongche.com 网页卷头、选择题导语、第 1—7、13—15 题题干与选项逐字一致；非选择题 16—19 材料与小问一致。
2. **分值**：15×3＝45＋（14＋12＋14＋15）＝100。gaokao.cn 两份 PDF 的非选择题导语误植为“本题共 1 小题，共 5 分”，按正文与官方解读更正为四题 55 分。
3. **答案**：采用 qq.com 官方解读答案键 `1 B 2 C 3 B 4 D 5 A 6 A 7 C 8 C 9 D 10 A 11 B 12 C 13 B 14 C 15 D`；gaokao.cn 答案页与 gaokaozhitongche 答案页第 1、5、9、10、14 题与之不同，已在 YAML `verification.discrepancies` 记录。
4. **评分细则**：只找到含分值的官方解析转载，按规范属解析，不作细则；16—19 题各小问全部 `rubric_status: not_found`、`rubric: null`。

## 4. 版权

试题版权归山东省教育招生考试院所有。本目录仅作教学研究性存档，不提供商业下载。

## 5. 评分细则检索记录

- 2026-11-30：检索到四季读书网《【高考真题】2024年高考地理山东卷(附官方答案)》（`sources/sjds.net.txt`，https://sjds.net/719822.html），其参考答案对非选择题逐条给分（"每条2分"）。按 RUBRIC_BRIEF 判定门槛，逐条给分的小问可升级为 `found`：16(1)(2)、17(1)(2)(3)、18(1)(3)、19(2)(3) 共 9 小问，已写入 `rubric`/`rubric_source`（标注"二手"）。
- 18(2)、19(1) 原文仅标注整题分值"(6分)""(3分)"，无逐点给分，按"仅整题分值不算"维持 `not_found`。
- 复核 gaokao.cn、gaokaozhitongche.com、985ks.com 等来源均仅有参考答案或解析，无逐点分值，不作细则。

