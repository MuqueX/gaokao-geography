# 高考地理真题库采集 · 子智能体任务简报（共享任务记忆）

你是"高考真题库可溯源建设"项目的采集子智能体。仓库在 `/workspace/gaokao-geography`，已 clone 好。
你的任务：为分配给你的试卷，找到真实来源、归档证据、结构化成 YAML，并通过校验。

## 三条铁律（违反即作废）
1. **双域名验证**：同一份试卷（年份+卷别+场次+题干一致）必须从两个**不同注册域名**取得，逐题核对至少 3 道题的题干、选项、题号、分值全部一致，才能标 `verification.status: verified`。同一文件被转载到多站不算独立来源。做不到则标 `partial` 并写明差异。
2. **找不到就留空**：评分细则只有拿到含得分点与分值的原文才可 `rubric_status: found`；只有参考答案、解析、评析一律 `not_found` + `rubric: null`；未检索为 `pending`。禁止由解析反推细则。
3. **证据先于结论**：先把原始 PDF/网页文本落盘到 `papers/<年份>/<卷别>/sources/`（`<域名>.txt` 首行写 URL+访问日期），再写 YAML。报告中每个 URL 都必须真实访问过，不写"估计/大概/应为"。

## 开工前必读（仓库内）
- `docs/DATA_SPEC.md`：字段规范 + rubric 状态机
- `docs/VERIFICATION.md`：双源验证标准
- `docs/ZHEJIANG.md`：浙江场次/命名/分值结构（浙江任务必读）
- `docs/SCOPE.md`、`docs/COLLECTION_PLAN.md`：范围与采集流程
- `data/2024/浙江卷（6月）.yaml`：合格样例，照此结构
- `templates/paper.yaml`：空白模板
- `scripts/validate.py`：校验规则

## 可用工具与命令
- 搜索：`WebSearch`，关键词"年份+卷别+地理+真题/解析版/pdf"
- 下载：`curl -sL -A 'Mozilla/5.0' <url> -o file.pdf`，或 `python3 scripts/fetch_source.py <年> "<卷别>" <URL> --title "标题" --domain <域名> --used-for 题干`（自动归档到 sources/ 并记 SOURCES.md）
- 抽文字：`pdftotext -layout file.pdf file.txt`（已安装）；图片版可 `pdftoppm -jpeg -r 120 file.pdf pages/page`，再人工看图
- 校验：`cd /workspace/gaokao-geography && python3 scripts/validate.py data/<年>/<卷别>.yaml`（必须 0 错误）

## 优先来源（已验证沙箱可访问）
- `cdn.gaokzx.com` 北京高考在线：试卷+答案 PDF，文字可抽取
- `static-gkcx.gaokao.cn` 掌上高考：答案 PDF
- `img.gaokaozhitongche.com` / `gaokaozhitongche.com`：扫描版
- `cdn.zizzs.com` / `zizzs.com` 自主选拔在线：试题 PDF
- `tthaoke.com` / `cdn.att.tthaoke.com` 通通好课：解析版 PDF
- `ksft.cn` 考神附题、`zujuan.xkw.com` 学科网：题干/解析旁证
- 第二来源可用：`gk100.com`、`book118.com`、`docin.com`、`21cnjy.com`、`jiaokee.cn`、`baidu.com` 文库转载

## 结构化要点
- 文件路径：`data/<四位年份>/<卷别>.yaml`，一份试卷一个文件
- 浙江命名：`浙江卷（1月）.yaml` / `浙江卷（6月）.yaml`，用卷头确认场次，别混卷
- 题号用**原卷题号**。浙江 2021—2022：选择Ⅰ 1-20（每题2分）、选择Ⅱ 21-25（每题3分），综合 26/27/28/29；2023 起综合 26/27/28；2024—2025 选择题 25×2=50，综合 26(15)/27(15)/28(20)。**以卷头原始说明为准**。
- 共用材料放 `sections[].materials`，题目用 `material_ref` 引用，避免重复。
- 选择题：`rubric_status: not_applicable`, `rubric: null`。
- 综合题：每个小问单独进 `sub_questions`，各自标分与 `rubric_status`。
- `meta.total_score: 100`，各题分值合计需等于满分，否则 validate 告警。
- 答案：多源一致才 `verified: true`；冲突写进 `verification.discrepancies` 并 `verified: false`。
- 卷面未标分值的非选择题，**不填 score**，不为凑满分人为分配。
- 拿不准的内容宁缺勿编，`completeness: partial`。

## 输出契约（完成后汇报，200 字内）
每份试卷一行：`年份卷别 | 状态(成功/部分/失败) | 来源域名(≥2) | 题数 | 验证状态 | rubric 情况 | validate 结果`。
失败也要如实报告原因（如"仅找到单源""来源为图片版无法可靠抽取"），不得静默略过。

## 硬性边界
- 不修改 `docs/` 下任何文件、`INDEX.md`、`plan/papers.csv`（主智能体统一合并）
- 只写自己分配到的 `data/` 与 `papers/` 路径，不碰其他子智能体的试卷
- 绝不编造题干、选项、答案、URL；找不到就如实降级
