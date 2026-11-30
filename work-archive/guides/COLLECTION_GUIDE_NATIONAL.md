# 文综全国卷（地理部分）采集作业指导书

工作目录 `/workspace/gaokao-geography`。你负责指定的一份文综全国卷的**地理部分**，严格遵循三条铁律。

## 三条铁律（违反即作废）

1. **双域名验证**：同一份试卷必须从两个不同注册域名取得，逐题核对至少 3 道题的题干/题号/选项/分值，一致才 `verification.status: verified`；否则 `partial` 并说明。
2. **证据先于结论**：先用 `scripts/fetch_source.py` 或手工把原始 PDF/网页文本落盘到 `papers/<年份>/<卷别>/sources/`（网页文本首行写 URL + 访问日期），再写 YAML。
3. **找不到就留空**：评分细则只有拿到"得分点+每点分值"原文才可 `found`；只有参考答案/解析一律 `not_found` + `rubric: null`。**禁止编造**题干/答案/分值，禁止由解析反推细则。

宁可 `completeness: partial` 或 `not_found`，不可编造。

## 必读文件

`docs/DATA_SPEC.md`、`docs/COLLECTION_PLAN.md`、`templates/paper.yaml`、**样板 `data/2024/全国甲卷.yaml`（务必读，结构完全照它）**、`scripts/fetch_source.py`、`scripts/validate.py`。

## 文综全国卷地理部分的结构（关键，与省卷不同）

- **题号**：选择题 **1—11**（每题 4 分，共 44 分）；必考题 **36、37**（共 46 分）；选考题 **43、44**（二选一，每题 10 分）。网络版常把题号重排成 12—15，**必须还原为原卷题号**。
- 只收录地理部分，不收政治、历史。
- 共用材料放 `sections[].materials` + `material_ref`，避免多题重复贴材料。
- 选择题 `rubric_status: not_applicable`；综合题（36/37/43/44）每个小问单独 `sub_questions` 各自标 `rubric_status`（找不到就 `not_found` + `rubric: null`）。
- 图片：拿到真实图存 `papers/<年份>/<卷别>/pages/`，题目用 `figures` 引用；拿不到就不写 `figures`，材料注明"原图见来源链接"。
- `meta.exam_type: 普通高考`；`meta.region: 全国`；`meta.subject: 地理`；`source.accessed: 2026-11-30`。
- `meta.province`：全国卷被多省共用，需在 `meta.notes` 或 province 注明适用省份（以当年考试院公告为准，拿不准就 notes 说明）。

## 命名与卷别

- 文件：`data/<年份>/<卷别>.yaml`，卷别名严格按分配：`全国Ⅰ卷`/`全国Ⅱ卷`/`全国Ⅲ卷`（2015—2020）或 `全国甲卷`/`全国乙卷`（2021—2024），用罗马数字与汉字，勿混用。

## 网络与来源

间歇 502，重试 3-5 次；curl 加 `-A "Mozilla/5.0 ..."`。
- WebSearch 搜 `<年份> <卷别> 文综 地理 真题 解析版` 常能拿到全文+答案快照。
- WebFetch 对 `m.51jiaoxi.com`、`www.zxxk.com`、`www.docin.com`、`max.book118.com`、`yeyulingfeng.com`、微信公众号通常可读全文；`static-gkcx.gaokao.cn` 的 PDF 可用（部分时段 403，重试）。
- 常用域名：`gaokao.cn` / `static-gkcx.gaokao.cn`、`gk100.com`、`book118.com`、`docin.com`、`zxxk.com`、`21cnjy.com`、`985ks.com`、`51jiaoxi.com`、`jiaokee.com`。

## 输出契约

只写分配给你的那一份：`data/<年份>/<卷别>.yaml` + `papers/<年份>/<卷别>/`（README.md、sources/、若有图 pages/）。
**不要**改 INDEX.md / COVERAGE.md / README.md / plan / 其他试卷；**不要** git commit/push。

## 校验与报告

`python3 scripts/validate.py "data/<年份>/<卷别>.yaml"` 必须 0 错误。注意 total_score=100 时各题分值合计应为 100（44+46+10，选考题按一道 10 分计）。
完成后 ≤200 字报告：数据路径、题数、completeness/verify、两来源域名与URL、逐题核对结论、答案与细则来源性质、validate 结果、缺口原因。若确实找不到可核实双源，如实报告，不要编造。
