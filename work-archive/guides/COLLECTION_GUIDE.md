# 高考地理真题采集作业指导书（子智能体必读）

你在为一个真实 GitHub 仓库 `MuqueX/gaokao-geography` 补全中国高考地理真题库。仓库已克隆到：

```
/workspace/gaokao-geography
```

你的工作目录就是 `/workspace/gaokao-geography`（所有命令先 cd 到这里）。

## 三条铁律（违反即作废）

1. **双域名验证**：同一份试卷（年份+卷别+题干一致）必须从**两个不同注册域名**取得，逐题核对至少 3 道题的题干/题号/选项/分值，全部一致才可把 `verification.status` 设为 `verified`。同一份文件被多站转载不算两个独立来源。
2. **证据先于结论**：先用 `scripts/fetch_source.py` 或手工把原始 PDF / 网页文本落盘到 `papers/<年份>/<卷别>/sources/`，再写 YAML。报告中每个 URL 都必须真实访问过。
3. **找不到就留空**：评分细则只有拿到"含得分点与分值"的细则原文才可标 `found`；只有参考答案/解析一律 `not_found` + `rubric: null`。**禁止用解析反推细则**。禁止编造任何题干、答案、分值。

宁可 `completeness: partial` 且留空，也绝不编造。

## 必读文件（先读，再动手）

- `docs/DATA_SPEC.md` —— 字段规范与 rubric_status 状态机（校验脚本会强制执行）
- `docs/COLLECTION_PLAN.md` —— 采集流程与细则检索协议
- `templates/paper.yaml` —— 空白模板
- `data/2024/全国甲卷.yaml` —— 高质量样板（看它的 meta/verification/sections 写法与详实程度）
- `scripts/fetch_source.py` —— 证据归档脚本
- `scripts/validate.py` —— 校验脚本（读懂它会检查什么）

## 网络与来源提示

沙箱网络间歇性 502，遇到 502 就重试 3-5 次通常能通。`curl` 加 `-A "Mozilla/5.0 ..."`。

已验证可用的能力：
- `WebSearch`：搜索 `<年份> <卷别> 地理 真题 答案`，能直接拿到真题全文+答案快照（很有效）。
- `WebFetch`：对 `m.51jiaoxi.com`（教习网）、`www.zxxk.com`（学科网）等页面能抓到全文；对 `zy.21cnjy.com` 常 502，多试几次或改用搜索快照。
- 可达来源域名：`gk100.com`、`book118.com`、`docin.com`、`zxxk.com`、`51jiaoxi.com`、`21cnjy.com`、`gaokao.cn`。

优先选择能拿到**全文文字+答案**的来源；再找**不同域名**做逐题比对。

## 每份试卷的固定流程

1. **定位双源**：WebSearch 找到真题全文，再找至少一个不同域名交叉核对（至少 3 道题题干/题号/选项/分值一致）。
2. **归档证据**：用 `python3 scripts/fetch_source.py <年份> "<卷别>" <URL> --title "标题" --domain <域名> --used-for 题干` 归档；网页文本用 `--text-file`（先存文本，首行写 URL）。确实拿不到文件也要在 `sources/SOURCES.md` 记录来源与访问日期。
3. **结构化 YAML**：`cp templates/paper.yaml "data/<年份>/<卷别>.yaml"` 后按 DATA_SPEC 填写。复制到 `data/<年份>/<卷别>.yaml`。
4. **答案比对**：多源一致才 `verified: true`，冲突写入 `verification.discrepancies`。
5. **细则检索**：至少执行 3 组检索（见 COLLECTION_PLAN.md），找不到就 `rubric_status: not_found` + `rubric: null`，并在 `rubric_note` 写明检索站点与关键词。
6. **校验**：`python3 scripts/validate.py "data/<年份>/<卷别>.yaml"` 必须 0 错误。自己先跑通再交付。

## 结构化要点（浙江选考地理卷）

- 浙江地理卷结构：**选择题 I（1-20 题，每题 2 分）+ 选择题 II（21-25 题，每题 3 分）+ 非选择题（26、27、28 题）**。题号用原卷题号。
- 共用材料放 `sections[].materials`，题目用 `material_ref` 引用，别在每道题重复贴材料。
- 选择题 `rubric_status: not_applicable`；综合题的**每个小问**单独写 `sub_questions` 并各自标 `rubric_status`（找不到就 `not_found`）。
- 图片：若拿到真实图片，存到 `papers/<年份>/<卷别>/pages/`，在题目里用 `figures` 引用（image 为仓库相对路径）；拿不到图片就**不要写 figures 字段**（校验会检查图片是否存在），并在题干/notes 里注明"原图见来源链接"。
- `verification.status: verified` 时 `sources` 必须含至少两个不同注册域名，并填 `question_text` / `answer_key`。
- `source.accessed` 用今天日期：`2026-11-29`。
- `meta.exam_type`：浙江选考卷用 `新高考`。
- `meta.notes` 写明答案来源性质（网络整理版/参考版）。

## 输出契约（交付物）

你只负责你被分配的那**一份**试卷，写入：

- `data/<年份>/<卷别>.yaml`
- `papers/<年份>/<卷别>/README.md`（来源表、验证结论、版权声明）
- `papers/<年份>/<卷别>/sources/`（PDF 或 `<域名>.txt`，首行写 URL；SOURCES.md 记录）
- 若有图：`papers/<年份>/<卷别>/pages/`

**不要**修改 `INDEX.md`、`docs/COVERAGE.md`、`README.md`、`plan/papers.csv`、`docs/VERIFICATION.md` —— 这些由主智能体统一处理。
**不要**执行 `git commit` / `git push`。

## 交付报告（返回给主智能体）

完成后用不超过 200 字报告：
- 试卷 `data/` 路径、题数、`completeness` 与 `verification.status`
- 两个来源域名与 URL、逐题核对结论
- 答案来源性质、评分细则检索结论
- `python3 scripts/validate.py <你的文件>` 的结果（必须 0 错误）
- 若未能达到 `verified` 或 `full`，明确说明缺口原因
