# rubric-zj 评分细则深挖报告

任务范围：`data/<年>/浙江卷（*）.yaml` 全部 23 份浙江卷中 `rubric_status: not_found` 的综合题小问（初始 16 份卷、约 204 个小问）。
证据先行：网页原文已落盘到对应 `papers/<年>/<卷别>/sources/`，首行记录 URL + 访问日期（2026-11-30）。
判定铁律：仅收录**逐点给出分值**（如「①…（1分）②…（2分）」）的原文；参考答案、解析、评析一律不改；未由解析反推细则。所有收录项 `rubric_source` 均标注「二手：…」，并在 `meta.notes` 说明非省考试院原件。

## 一、成功找到细则（5 份卷，38 个小问由 not_found → found）

| 年份卷别 | 题号（小问） | 来源域名 | 来源标题 | 证据文件 |
| --- | --- | --- | --- | --- |
| 2023 浙江卷（6月） | 26(1)(2)(3)、27(1)(2)(3)、28(1)(2)(3)(4)，共 10 问 | `mp.weixin.qq.com` | 《【逐题解析及赋分标准】2023年6月浙江省普通高校招生选考科目考试地理解析版》（新浙考地理） | `papers/2023/浙江卷（6月）/sources/mp.weixin.qq.com.txt` |
| 2025 浙江卷（6月） | 26(1)(2)(3)、27(1)(2)(3)、28(1)(2)(3)(4)，共 10 问 | `mp.weixin.qq.com` | 《2025｜【命题线－答案如何命制】2025年6月浙江地理高考评分细则》（地焰笔记转载） | `papers/2025/浙江卷（6月）/sources/mp.weixin.qq.com.txt` |
| 2026 浙江卷（1月） | 26(2)、27(1)、27(2)、28(4)，共 4 问 | `mp.weixin.qq.com` | 《【网传版】2026年1月浙江高考地理评分细则》（好学地理） | `papers/2026/浙江卷（1月）/sources/mp.weixin.qq.com.txt` |
| 2020 浙江卷（6月） | 26(1)(2)(3)、27(1)(2)(3)、28(1)(2)(3)、29(1)(2)(3)，共 12 问 | `renrendoc.com` | 《2020年7月浙江地理选考评分细则》（该次选考因疫情延期至 7 月举行） | `papers/2020/浙江卷（6月）/sources/renrendoc.com.txt` |
| 2021 浙江卷（1月） | 26(1)、26(2)，共 2 问 | `max.book118.com` | 《2021年1月浙江选考地理试卷评分指南》（「阅卷评分指南」预览页） | `papers/2021/浙江卷（1月）/sources/max.book118.com.txt` |

补充说明：
- 2026（1月）同卷另有 `mp.weixin.qq.com` 的「浙考地理100」「祝余京墨」两个公众号给出同样逐点细则；2025（6月）另有 `sjds.net`（四季读书网）与 `mp.weixin.qq.com` 第二个公众号佐证，仅作旁证未重复收录。
- 2021（1月）仅取到《阅卷评分指南》前 3 页预览，26(3) 分值被截断，27—29 无预览文本，故该卷其余 10 问维持 `not_found`。
- 5 份卷均通过 `python3 scripts/validate.py`：**0 错误、0 警告**；`git status` 确认仅改动上述 5 份浙江卷 YAML 及对应 papers/sources 目录。

## 二、检索无果（维持 not_found，未改动）

按检索协议执行三组关键词（`<年份> <场次> 浙江 地理 评分细则` / `<年份> <场次> 浙江 地理 阅卷 给分点` / `<年份> 浙江 选考 地理 评分标准 <题号>`），并使用「阅卷评分指南」「赋分标准」「得分点」等扩展词。以下卷仅得参考答案、解析、试题评析或阅卷体会，无逐点分值原文：

| 年份卷别 | 未找到小问数 | 实际检索过的站点（域名） |
| --- | --- | --- |
| 2015 浙江卷（10月） | 7 | `wenku.baidu.com`、`gaokao.cn`、`zjzs.net`（考试院选考办法）、`people.com.cn`、`xinhuanet.com` |
| 2016 浙江卷（4月） | 17 | `wenku.baidu.com`、`wk.baidu.com`、`zy.21cnjy.com`、`bodocs.net`、`gaokao.cn` |
| 2016 浙江卷（10月） | 16 | `wenku.baidu.com`、`m.renrendoc.com`（含「考试院评分细则」字样的文档，细则为图片、文本只有答案）、`wk.baidu.com`、`bodocs.net`、`gaokao.cn` |
| 2017 浙江卷（4月） | 16 | `mp.weixin.qq.com`、`gaokao.cn`、`21cnjy.com`、`zizzs.com`（仅解析版） |
| 2017 浙江卷（11月） | 16 | `wenku.baidu.com`（《2017年11月学考选考地理“非选择题”评分细则》搜索摘要可见逐点分值，但正文触发百度安全验证，无法取得完整原文，按铁律不改）、`ms.zjer.cn`（试题解读评析）、`gaokao.cn` |
| 2018 浙江卷（4月） | 16 | `mp.weixin.qq.com`、`wenku.baidu.com`、`zy.21cnjy.com`、`gaokao.cn`、`cdn.zizzs.com` |
| 2019 浙江卷（4月） | 16 | `wenku.baidu.com`（仅考试院选考办法）、`m.hzqsjy.com`、`gaokao.chsi.com.cn`、`gaokao.cn`、`21cnjy.com` |
| 2020 浙江卷（1月） | 10 | `51jiaoxi.com`、`zjexam.cn`、`zizzs.com`、`ksft.cn`、`zy.21cnjy.com`、`renrendoc.com`、`gaokao.cn` |
| 2021 浙江卷（1月） | 10（剩余） | `max.book118.com`（仅前 3 页预览）、`renrendoc.com`、`zy.21cnjy.com`、`mp.weixin.qq.com` |
| 2021 浙江卷（6月） | 12 | `mp.weixin.qq.com`（解析版，仅参考答案）、`cdn.gaokzx.com`、`gaokao.cn`、`zjzs.net` |
| 2022 浙江卷（1月） | 12 | `zy.21cnjy.com`、`zjzs.net`、`gaokao.cn`、`mp.weixin.qq.com`、`hzqsjy.com`（仅赋分规则与答案） |
| 2022 浙江卷（6月） | 12 | `gaokao.eol.cn`、`jiaoyuwu.com`、`yeyulingfeng.com`、`zy.21cnjy.com`、`gaokao.cn`（均仅参考答案/解析课件） |
| 2024 浙江卷（1月） | 3 | `mp.weixin.qq.com`（找到《2024年1月浙江选考地理试题参考答案评分细则》，但 26(2)、26(3)、27(3) 只列要点、未逐点标注分值，按铁律不改）、`zy.21cnjy.com`、`m.cgzdl.com`（解析）、`gaokao.cn` |

未列入的 7 份浙江卷（2018(11月)、2023(1月)、2024(6月)、2025(1月)、2026(6月) 等）原本即无 `not_found` 小问，本次未改动。

## 三、边界确认

- 仅修改上列 5 份浙江卷 YAML 的 `rubric`/`rubric_source`/`rubric_status`/`rubric_note`，并在 `meta.notes`、`verification.rubric_note` 追加二手来源说明；未改题目、答案字段。
- 仅新增/更新上列 5 个 `papers/<年>/<卷别>/sources/` 目录内的证据文件与 `SOURCES.md`。
- 未改 `docs/`、`INDEX.md`、`plan/`；未碰其他省份卷；未 commit。
