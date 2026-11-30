# early-e 采集报告（广东、福建 2021—2023）

格式：年份卷别 | 状态 | 来源域名(≥2) | 题数 | 验证状态 | rubric情况 | validate结果 | 失败原因(如有)

2021广东卷 | 成功 | cgzdl.com、gaokzx.com、jinchutou.com | 20题（16选择+17/18必考+19/20选考），24计分节点 | verified（双源逐题一致） | 综合题9小问+2选考题全部 not_found，rubric:null | 0错误0警告 | 选考题二选一，meta不声明total_score；gaokzx答案PDF为扫描版OCR讹字，答案以cgzdl逐题答案为准
2022广东卷 | 成功 | 21cnjy.com、qq.com(mp.weixin.qq.com) | 20题（同上结构），24计分节点 | verified（双源逐题一致） | 综合题6小问+2选考题全部 not_found，rubric:null | 0错误0警告 | 第18(3)答案“民俗/民宿”用词差异已记入 discrepancies；选考题二选一故不声明total_score
2023广东卷 | 成功 | gaokzx.com、gaokao.cn、985ks.com、gk100.com | 19题（16选择+17/18/19），24计分节点 | verified（双源逐题一致） | 综合题8小问全部 not_found，rubric:null | 0错误0警告 | 第13题单源异议、第19题两源答案表述分歧已留痕，相关题标 verified:false；原卷未标小问分值，分值据gk100转载录入
2021福建卷 | 成功 | qq.com(mp.weixin.qq.com)、gaokaozhitongche.com、jyeoo.com | 19题（16选择+17/18/19），25计分节点 | verified（双源逐题一致） | 综合题7小问全部 not_found，rubric:null | 0错误0警告 | 第7、13题选项为图形，文字来源无法还原，仅保留A—D标号并注明
2022福建卷 | 成功 | e-chinaedu.cn、gaokaozhitongche.com、kimooc.com、qq.com(mp.weixin.qq.com) | 19题（16选择+17/18/19），24计分节点 | verified（双源逐题一致） | 综合题7小问+1整体设问全部 not_found，rubric:null | 0错误0警告 | e-chinaedu页面第9—16题答案标注“暂无”，由kimooc与微信版两源补齐；gaokaozhitongche转载版重编号非选择题，按原卷17/18/19录入
2023福建卷 | 成功 | qq.com(mp.weixin.qq.com)、jyeoo.com、renrendoc.com | 19题（16选择+17/18/19），24计分节点 | verified（双源逐题一致） | 综合题5小问+1整体设问全部 not_found，rubric:null | 0错误0警告 | 第4、9、11题官方版与教辅版选项措辞/答案分歧，按官方版录入并标 verified:false；第16题图形选项无法文字还原

汇总：6/6 份成功入库，均为 verified；全库 validate.py 检查 72 文件、2018 题、0 错误（9 条告警均来自本任务范围外的既有文件）。所有综合题未发现含得分点与分值的官方评分细则，一律 not_found + rubric: null。证据已落盘至各 papers/<年份>/<卷别>/sources/（PDF/网页文本首行含 URL+访问日期，SOURCES.md 已登记）。未 commit，未修改 docs/、INDEX.md、plan/ 及其他年份/省份文件。
