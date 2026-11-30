年份卷别 | 状态 | 来源域名(≥2) | 题数 | 验证状态 | rubric情况 | validate结果 | 失败原因(如有)
2021江苏卷 | 成功 | renrendoc.com、qq.com、jyeoo.com | 30（选择22＋综合3题8小问） | verified；题号重排转载已留痕 | 8小问全部 not_found，rubric:null | 0错误0警告 | 无
2022江苏卷 | 成功 | jszs.com、eol.cn | 32（选择23＋综合3题9小问） | verified；答案两域一致 | 9小问全部 not_found，rubric:null | 0错误0警告 | 无（卷头为23×2＝46，非简报“22×2左右”，按卷头录入）
2023江苏卷 | 成功 | yeyulingfeng.com、21cnjy.com、gaokao.cn、zizzs.com | 31（选择22＋综合3题9小问） | verified；第18题答案C/B分歧，该题 verified:false | 9小问全部 not_found，rubric:null | 0错误0警告 | 第18题来源分歧（多数C，少数B），按三源多数采用C并留痕
2021河北卷 | 成功 | qq.com、renrendoc.com、eol.cn | 25（选择15＋必考3＋选考2，共10小问） | verified；第12/13题答案分歧，两题 verified:false | 10小问全部 not_found，rubric:null | 0错误0警告 | 选考二选一，meta 不声明 total_score；卷头15×3＝45，非简报“16×3”
2022河北卷 | 成功 | qq.com、book118.com | 25（选择15＋必考3＋选考2，共10小问） | verified；题干三源互校一致 | 10小问全部 not_found，rubric:null | 0错误0警告 | 解析版导语误写16小题48分，按原卷卷头15小题45分录入；选考二选一
2023河北卷 | 成功 | qq.com、renrendoc.com | 24（选择16＋综合3题8小问） | verified；第7/8题答案分歧，两题 verified:false | 8小问全部 not_found，rubric:null | 0错误0警告 | 第7/8题来源分歧；第17题官方答案未发布，相关小问 verified:false

说明：6份试卷均先用 WebSearch 核实来源可得性，原始网页/PDF/DOC 已落盘 papers/<年>/<卷别>/sources/（.txt 首行 URL＋访问日期），再写 YAML；全部执行双域名逐题核对。综合题每个小问单列并标 rubric_status；因未取得省级考试院含得分点与分值的评分细则原件，一律 not_found + rubric:null，未以解析或二手细则反推。六份文件单独校验 0 错误 0 警告；全库校验 0 错误（其余 9 条警告来自其他智能体已有文件，未触碰）。未 commit，未修改 docs/、INDEX.md、plan/ 或其他年份/省份文件。
