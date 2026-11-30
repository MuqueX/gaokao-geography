# 东北高考地理真题采集作业指导书（子智能体必读）

你在为真实 GitHub 仓库 `MuqueX/gaokao-geography` 补全中国高考地理真题库。仓库已克隆到 `/workspace/gaokao-geography`，所有命令先 `cd /workspace/gaokao-geography`。

**本次只处理东北地区（辽宁、吉林、黑龙江）的高考地理卷。不要碰浙江、全国卷或其他省份。**

## 三条铁律（违反即作废）

1. **双域名验证**：同一份试卷（年份+卷别+题干一致）必须从**两个不同注册域名**取得，逐题核对至少 3 道题的题干/题号/选项/分值，全部一致才可把 `verification.status` 设为 `verified`。同一份文件被多站转载不算两个独立来源。
2. **证据先于结论**：先用 `scripts/fetch_source.py` 或手工把原始 PDF / 网页文本落盘到 `papers/<年份>/<卷别>/sources/`，再写 YAML。报告中每个 URL 都必须真实访问过。
3. **找不到就留空**：评分细则只有拿到"含得分点与分值"的细则原文才可标 `found`；只有参考答案/解析一律 `not_found` + `rubric: null`。**禁止用解析反推细则**。禁止编造任何题干、答案、分值。

宁可 `completeness: partial`、`verification.status: partial`，也绝不编造。

## 必读文件（先读，再动手）

- `docs/DATA_SPEC.md` —— 字段规范与 rubric_status 状态机
- `docs/COLLECTION_PLAN.md` —— 采集流程与细则检索协议
- `templates/paper.yaml` —— 空白模板
- `data/2024/全国甲卷.yaml` —— 高质量样板（看 meta/verification/sections 写法与详实程度）
- `scripts/fetch_source.py`、`scripts/validate.py` —— 归档与校验

## 网络与来源

沙箱网络间歇性 502，遇 502 重试 3-5 次。`curl` 加 `-A "Mozilla/5.0 ..."`。

可用能力：
- `WebSearch`：搜 `<年份> <省份>卷 地理 真题 答案`、`2024 辽宁高考地理真题 解析版` 等，能直接拿到真题全文+答案快照（很有效）。
- `WebFetch`：对 `m.51jiaoxi.com`、`www.zxxk.com`、`www.docin.com`、`max.book118.com` 等通常可读全文；502 就重试。
- 可达域名：`gk100.com`、`book118.com`、`docin.com`、`zxxk.com`、`51jiaoxi.com`、`21cnjy.com`、`jiaokee.com`、`gaokao.cn`、微信公众号文章（`mp.weixin.qq.com`）。

## 东北卷结构与命名要点（重要）

- **辽宁卷**：2021 年起新高考选择性考试，地理单科，满分 100 分。文件命名 `data/<年份>/辽宁卷.yaml`。
- **吉林卷、黑龙江卷**：2024 年起新高考选择性考试，地理单科，满分 100 分。文件命名 `data/<年份>/吉林卷.yaml`、`data/<年份>/黑龙江卷.yaml`。
- 结构以来源原卷为准（常见为选择题若干 + 综合题；**不要套用浙江的 1-20/21-25/26-28 结构**）。题号一律用原卷题号。
- `meta.exam_type: 新高考`；`meta.region` 为对应省份；`meta.subject: 地理`。
- 用 `sections[].materials` + `material_ref` 处理题组材料，避免重复贴材料。
- 选择题 `rubric_status: not_applicable`；综合题每个小问单独 `sub_questions` 并各自标 `rubric_status`（找不到就 `not_found` + `rubric: null`）。
- 拿不到真实图片就不要写 `figures` 字段（校验会检查图片路径是否存在），题干注明"原图见来源链接"。
- `source.accessed` 用今天：`2026-11-29`。
- 答案多为网络整理版/解析版，在 `meta.notes` 与题目 `answer_note` 注明来源性质。
- `verification.status: verified` 时 `sources` 必须含至少两个不同注册域名，并填 `question_text` / `answer_key`。确实拿不到双源就标 `partial` 并在 discrepancies 说明。

## 每份试卷固定流程

1. **定位双源**：WebSearch 找真题全文，再找至少一个不同域名交叉核对（至少 3 道题题干/题号/选项/分值一致）。
2. **归档证据**：`python3 scripts/fetch_source.py <年份> "<卷别>" <URL> --title "标题" --domain <域名> --used-for 题干`；网页文本用 `--text-file`（先存文本，首行写 URL）。
3. **结构化 YAML**：`cp templates/paper.yaml "data/<年份>/<卷别>.yaml"` 后按 DATA_SPEC 填写。
4. **答案比对**：多源一致才 `verified: true`；冲突写入 `verification.discrepancies`。
5. **细则检索**：至少 3 组关键词检索，找不到就 `not_found` + `rubric: null` 并在 `rubric_note` 记录。
6. **校验**：`python3 scripts/validate.py "data/<年份>/<卷别>.yaml"` 必须 0 错误。

## 输出契约（交付物）

你只负责被分配的那**一份**试卷：

- `data/<年份>/<卷别>.yaml`
- `papers/<年份>/<卷别>/README.md` + `sources/`（PDF 或 `<域名>.txt`，首行 URL；SOURCES.md 记录）
- 若有图：`papers/<年份>/<卷别>/pages/`

**不要**修改 `INDEX.md`、`docs/COVERAGE.md`、`README.md`、`plan/papers.csv`、`docs/VERIFICATION.md`、其他试卷。**不要** git commit / push。

## 交付报告（≤200 字）

数据路径、题数、completeness/verification.status；两个来源域名与 URL、逐题核对结论；答案来源性质、细则结论；`validate.py` 结果；缺口原因（若有）。
