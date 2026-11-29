# early-b 报告 · 山东卷 2020—2023

`年份卷别 | 状态 | 来源域名(≥2) | 题数 | 验证状态 | rubric情况 | validate结果 | 失败原因(如有)`

- `2020山东卷 | 成功 | newdu.com、yeyulingfeng.com、gaokzx.com | 26 | verified（双域题干/分值/答案一致） | 11 小问全部 not_found + rubric:null | 0 错误 0 警告 | 无`
- `2021山东卷 | 成功 | 21cnjy.com、qq.com、gaokaozhitongche.com | 26 | verified（第7题题干年份差异已记录） | 11 小问全部 not_found + rubric:null | 0 错误 0 警告 | 无`
- `2022山东卷 | 成功 | eol.cn、kimooc.com、renrendoc.com | 25 | verified（原卷三处排印讹误按另两源更正） | 11 小问全部 not_found + rubric:null | 0 错误 0 警告 | 无`
- `2023山东卷 | 成功（答案有分歧留痕） | gaokao.cn、21cnjy.com、renrendoc.com、gengsan.com、985ks.com、qq.com、gaokzx.com、gaokaozhitongche.com | 25 | verified（题干/分值；7 道答案冲突题标 verified:false 并逐题记 answer_note） | 10 小问全部 not_found + rubric:null | 0 错误 0 警告 | 答案键多版本冲突（6/7/9/11/12/13/14题），按多源一致采用，未隐藏冲突`

统一校验：`python3 scripts/validate.py data/2020/山东卷.yaml data/2021/山东卷.yaml data/2022/山东卷.yaml data/2023/山东卷.yaml` → 4 个文件、102 道题、0 错误、0 警告。

证据目录：`papers/2020~2023/山东卷/sources/`（每份 `<域名>.txt` 首行 URL + 访问日期 2026-11-29，含 PDF 原件与 SOURCES.md、README.md）。

评分细则：四卷均未获得山东省教育招生考试院含得分点与分值的评分细则原件，综合题小问一律 `rubric_status: not_found`、`rubric: null`；未以参考答案或解析反推细则。

边界：仅新增上述 4 份 YAML 与对应 `papers/` 目录，未 commit，未改 docs/、INDEX.md、plan/ 及其他年份/省份文件。
