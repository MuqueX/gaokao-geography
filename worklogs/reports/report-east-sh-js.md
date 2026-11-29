# east-sh-js 采集报告（上海 / 江苏，2024—2025）

年份卷别 | 状态 | 来源域名(≥2) | 题数 | 验证状态 | rubric情况 | validate结果 | 失败原因(如有)
--- | --- | --- | --- | --- | --- | --- | ---
2024上海卷 | 部分 | gaokaozhitongche.com、renrendoc.com（2） | 31 | partial | 31 小问全部 not_found，rubric: null | 0 错误 / 0 警告 | 网络回忆版非考试院原件；两版分值（19/21/21/20/19 vs 18/19/…）与题号体系冲突，第1(4)(5)、2(3)题答案多源分歧
2025上海卷 | 部分 | woaigaokao.com、51jiaoxi.com、86doc.com、qq.com（4） | 30 | partial | 30 小问全部 not_found，rubric: null | 0 错误 / 0 警告 | 回忆版仅“已回忆93分”；另有 1—31 连续编号的 12 页版本与多份互相冲突的“标答”，来源自述存在 AI 假答案，无法确认官方细则
2024江苏卷 | 成功 | 51jiaoxi.com、985ks.com、gaokao.cn（3） | 34 | verified | 12 小问全部 not_found，rubric: null | 0 错误 / 0 警告 | 第2题（D/C）、第6题（C/B）答案多源分歧，按两源一致采用并标 verified: false
2025江苏卷 | 成功 | woaigaokao.com、985ks.com、gaokaozhitongche.com、51jiaoxi.com（4） | 33 | verified | 10 小问全部 not_found，rubric: null | 0 错误 / 1 警告 | 第5/7/22题答案在不同 PDF/站点间冲突（7题解析自洽版本相反），已标 verified: false；卷面未标非选择题分值故不填 score，total_score 与已填分值合计不符产生 1 条警告

## 说明
- 卷头核对：上海卷为“上海市 20XX 年普通高中学业水平等级性考试 地理（网络回忆版）”，分值 100 分、时间 60 分钟；江苏卷为“江苏省 2024 年 / 2025 年普通高中学业水平选择性考试 地理”，2024 年 22×2=44 + 3 题 56 分，2025 年“满分 100 分、考试时间 75 分钟”，23×2=46 + 3 题 54 分。
- 上海卷为五大主题综合题，每个小问独立进 sub_questions；江苏卷 22/23 道单选 + 3 道综合题，各小问独立进 sub_questions。
- 四份试卷均未获得可确认为官方的评分细则，综合题小问一律 not_found + rubric: null，未以解析反推。
- 证据已落盘至各 papers/<年>/<卷别>/sources/，含来源文本、PDF 原件与 SOURCES.md 访问记录。
- 未 commit，未修改 docs/、INDEX.md、plan/ 或其他子智能体的试卷。
