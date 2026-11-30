# zj-b 采集报告（浙江 1 月卷）

格式：年份卷别 | 状态 | 来源域名(≥2) | 题数 | 验证状态 | rubric情况 | validate结果 | 失败原因(如有)

2025年1月浙江卷 | 成功 | 21cnjy.com、qq.com、cgzdl.com | 28题（选择25＋综合3，含10小问；校验计35题） | verified（双域名逐题核对，1—17、22—25题干选项一致，18—21由qq.com补齐并经cgzdl.com核选项；答案三源一致） | 10/10小问 found，二手评分参考（21cnjy.com转载《地理试题答案及评分参考》逐点带分值），rubric_source已标“二手”；无省考试院原件 | 0错误0警告（单文件与全库均通过） | 无；原卷整页PDF未取得，未引用图片，YAML中已说明

2024年1月浙江卷 | 成功 | 985ks.com、qq.com、21cnjy.com | 28题（选择25＋综合3，含10小问；校验计35题） | verified（985ks.com与qq.com正文逐题一致，21cnjy.com核卷头与第1题；答案键三源一致） | 7/10小问 found（qq.com公众号整理版《大题评分细则》逐点带分值，rubric_source已标“二手”）；26(2)、26(3)、27(3)仅给总分或要点、未逐点标分，按规范 not_found、rubric=null | 0错误0警告（单文件与全库均通过） | 无；原卷整页PDF未取得，未引用图片，YAML中已说明

补充：仅新增 data/2025/浙江卷（1月）.yaml、data/2024/浙江卷（1月）.yaml 及对应 papers/2025/浙江卷（1月）/、papers/2024/浙江卷（1月）/（README.md、sources/）；未改动 6月卷、docs/、INDEX.md、plan/，未 commit。
