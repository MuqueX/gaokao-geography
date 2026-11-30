# 按年份补全高考地理真题——采集作业指导书

工作目录 `/workspace/gaokao-geography`。你负责指定的一份试卷，严格遵循三条铁律。

## 三条铁律（违反即作废）

1. **双域名验证**：同一份试卷必须从两个不同注册域名取得，逐题核对至少 3 道题的题干/题号/选项/分值，一致才 `verification.status: verified`；否则 `partial` 并说明。
2. **证据先于结论**：先用 `scripts/fetch_source.py` 或手工把原始 PDF/网页文本落盘到 `papers/<年份>/<卷别>/sources/`（网页文本首行写 URL + 访问日期），再写 YAML。
3. **找不到就留空**：评分细则只有拿到"得分点+每点分值"原文才可 `found`；只有参考答案/解析一律 `not_found` + `rubric: null`。**禁止编造**题干/答案/分值，禁止由解析反推细则。

宁可 `completeness: partial` 或 `not_found`，不可编造。

## 必读文件

`docs/DATA_SPEC.md`（字段规范/rubric 状态机）、`docs/COLLECTION_PLAN.md`、`templates/paper.yaml`、高质量样板 `data/2024/全国甲卷.yaml`、`scripts/fetch_source.py`、`scripts/validate.py`。

## 网络与来源

间歇 502，重试 3-5 次；curl 加 `-A "Mozilla/5.0 ..."`。
- WebSearch 搜 `<年份> <卷别> 地理 真题 解析版` 常能拿到全文+答案快照。
- WebFetch 对 `m.51jiaoxi.com`、`www.zxxk.com`、`www.docin.com`、`max.book118.com`、`yeyulingfeng.com`、微信公众号 `mp.weixin.qq.com` 通常可读全文。
- 常用域名：`gaokao.cn`、`gaokzx.com`、`gk100.com`、`21cnjy.com`、`985ks.com`、`51jiaoxi.com`、`docin.com`、`book118.com`、`jiaokee.com`。

## 命名与结构

- 文件：`data/<年份>/<卷别>.yaml`，卷别名严格按分配（如 `北京卷`、`全国乙卷`、`浙江卷（1月）`）。
- 题号用原卷题号，结构以来源原卷为准；选择题 `rubric_status: not_applicable`，综合题每个小问单独 `sub_questions` 各自标 `rubric_status`。
- 共用材料放 `sections[].materials` + `material_ref`。拿不到真实图就不写 `figures`，材料注明"原图见来源链接"。
- `meta.exam_type`：新高考省份用 `新高考`，全国文综卷用 `普通高考`；`meta.region` 按卷别；`source.accessed: 2026-11-30`。
- 答案为网络整理版/解析版时，在 `meta.notes` 与题目 `answer_note` 注明；官方细则找不到就 `not_found`。
- 若发现本类卷有官方《参考答案和评分参考》逐点给分（多源印证），可补 `found` 并标"二手：来源名"。

## 输出契约

只写分配给你的那一份：`data/<年份>/<卷别>.yaml` + `papers/<年份>/<卷别>/`（README.md、sources/、若有图 pages/）。
**不要**改 INDEX.md / COVERAGE.md / README.md / plan / 其他试卷；**不要** git commit/push。

## 校验与报告

`python3 scripts/validate.py "data/<年份>/<卷别>.yaml"` 必须 0 错误。
完成后 ≤200 字报告：数据路径、题数、completeness/verify、两来源域名与URL、逐题核对结论、答案与细则来源性质、validate 结果、缺口原因。若确实找不到可核实双源，如实报告无法采集，不要编造。
