# 高考地理真题采集作业规程（子智能体必读）

## 0. 你在做什么
你在为仓库 `/workspace/gaokao-geography` 补全中国高考地理真题库。核心不是"多"，而是**每一条都能追到来源，且绝不编造**。你的产出会被主智能体用 `validate.py` 严格校验，并抽查来源真实性。编造内容会被全部退回。

## 1. 三条铁律（违反即退回）
1. **双域名验证**：同一份试卷（年份+卷别+题干一致）必须在**两个不同注册域名**取得。至少逐题核对 3 道题的题干、选项、题号、分值，全部一致才 `verification.status: verified`。同一文件被转载到多个站点不算独立来源。若只拿到一个来源，`status` 只能填 `partial`。
2. **找不到就留空**：评分细则只有拿到原文（含得分点与分值）才写 `found`；只有参考答案/解析/试题评析一律 `not_found` + `rubric: null`。**禁止由解析反推细则**。拿不准的内容留空并降级 `completeness: partial`，不要用"略""暂无"填充。
3. **证据先于结论**：原始 PDF/网页文本先落盘到 `papers/<年份>/<卷别>/sources/`，再写 YAML。报告中每个 URL 必须真实访问过。不写"估计""大概""应为"。

## 2. 必读仓库文件（先读再动手）
- `docs/DATA_SPEC.md`：字段规范、rubric 状态机、正反例
- `CONTRIBUTING.md`：来源可信度分级、双源验证步骤、录入流程
- `docs/VERIFICATION.md`：验证记录标准
- `data/2024/全国甲卷.yaml`：**范式样例**（文综地理，含共用材料 material_ref、双源、冲突记录、rubric not_found）
- `templates/paper.yaml`：空白模板
- `plan/papers.csv`：应收清单（确认你负责的卷别是否已收录）

## 3. 可用来源（已实测，按优先级）
- **掌上高考静态 PDF**：`https://static-gkcx.gaokao.cn/upload/zhenti/...`（答案 PDF，可直下，`curl` 直接存）
- **学科网** `zxxk.com/soft/<id>.html`：文字版/解析版，用网页抓取渲染取正文
- **gk100.com**：图片版真题（题干/题号/图）
- **book118.com**：`max.book118.com/try_down/<id>.pdf` 文字版 PDF
- **docin.com**：`/touch_new/preview_new.do?id=<id>` 网页预览
- **tthaoke.com / cdn.att.tthaoke.com**：解析版 PDF
- **kaosheng.com/down/<...>**：下载列表页
- **21cnjy.com、jiaokee.com、gaokao.cn**：备用比对源
- **app.gaokaozhitongche.com/newsexam/pc/<id>（高考直通车）**：已实测页面正文**同时含完整题干原文 + 参考答案**，一页即可取全，结构规整（新高考卷：15 选择×3 分=45 + 3 综合=55，满分 100）。是单科卷首选源。例：2024 湖北卷 `https://app.gaokaozhitongche.com/newsexam/pc/6gxrnvzM`。取题干用页面上半部分，取答案用"参考答案"后半部分；注意去掉重复的试卷头。用它作一源，再配 gk100/zxxk/21cnjy 作第二域名做双源核对。
- **m.gaokao.cn/question/detail/zhenti/<id>（中国教育在线）**：结构化真题页，`zhenti` 为题干、`answer` 为答案（例：2024 湖北 `https://m.gaokao.cn/question/detail/zhenti/788`）。
- **21cnjy.com/special/**：年度真题汇总页，可按省份找独立卷。
- 搜索引擎：`WebSearch`，关键词范式：`"<年份> <卷别> 地理 真题 解析版 pdf"`、`"<年份> <卷别> 文综 地理 word"`

反爬注意：学科网/book118 正文可能需登录；能拿到直下 PDF 就用 `curl -A "Mozilla/5.0" -L`。网络间歇超时，**失败就重试 3-5 次**。某站点打不开就换源，不要卡死。

## 4. 操作流程（每份试卷）
```bash
cd /workspace/gaokao-geography
# 1) 搜索定位两个不同域名的来源（年份+卷别+地理）
# 2) 下载归档证据（每个来源都要登记；PDF 用直下 URL）
python3 scripts/fetch_source.py <年份> "<卷别>" <URL1> --title "页面标题" --domain <域名1> --used-for 题干
python3 scripts/fetch_source.py <年份> "<卷别>" <URL2> --title "页面标题" --domain <域名2> --used-for 答案
#    只有网页文本的：先把正文存成 /tmp/xxx.txt（第一行写 URL），再用 --text-file 归档
# 3) 提取文字：pdftotext -layout xxx.pdf xxx.txt（poppler 已装）；图片版用页面图人工核对
# 4) 复制模板写入 data/<年份>/<卷别>.yaml，逐题结构化
# 5) 写 papers/<年份>/<卷别>/README.md（来源表、比对结论、版权说明）
# 6) 单文件校验（必须 0 错误）
python3 scripts/validate.py "data/<年份>/<卷别>.yaml"
```

## 5. YAML 结构要点
- 顶层仅 `meta` / `verification` / `sections`；题号用**原卷题号**（文综地理通常 1-11、36、37、43、44）。
- 选择题 `rubric_status: not_applicable`、`rubric: null`；综合题每个小问 `sub_questions` 单独列，各自标 `rubric_status`（找不到就 `not_found` + `rubric: null` + `rubric_note` 说明检索范围）。
- 共用材料放 `sections[].materials`，题目用 `material_ref` 引用，避免重复。
- 图片放 `figures`，`image` 指向仓库内已存在的相对路径（如 `papers/2023/全国乙卷/pages/page-01.png`）；**没有真实图片文件就不要写 figures**。
- `verification.status: verified` 必须有 ≥2 个不同域名来源；只有 1 个来源填 `partial`。
- 答案非官方发布时，在 `answer_note` / `verification.answer_key` 注明"网络整理版，非官方发布"。
- 满分：文综地理 100 分（选择题 44 + 必考 46 + 选考 10）；新高考地理单科卷多为 100 分（选择题 45 + 综合 55），以原卷为准。
- `meta.source.accessed` 与 `verification.checked_at` 用今天日期 2026-11-29。

## 6. 禁止事项
- 不凭记忆/想象补题干、答案、分值；不把模拟题当真题；不把解析当评分细则。
- 不修改共享文件：`INDEX.md`、`docs/COVERAGE.md`、`plan/papers.csv`、`scripts/`、`docs/` 下规范文件——这些由主智能体统一更新。
- 不做 git commit / push——由主智能体统一提交。
- 不同子智能体只写自己负责的 `data/<年份>/<卷别>.yaml` 与 `papers/<年份>/<卷别>/`，避免路径冲突。

## 7. 完成定义与输出
一份试卷只在满足以下条件才算完成：双域名题干核验（或如实标 partial）、选择题答案多源一致、综合题答案已录入、rubric 为 found/not_found（不留 pending）、`validate.py` 0 错误。

**做不完如实报告，质量优先于数量。** 最终回复请列一个表：卷别 / 验证状态 / 来源域名 / 题数 / validate 结果 / 未完成原因（如有）。
