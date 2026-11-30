# early-bj 采集报告：2015—2019 北京 / 天津 / 江苏文综卷地理部分

年份卷别 | 状态 | 来源域名(≥2) | 题数 | 验证状态 | rubric情况 | validate结果 | 失败原因(如有)
--- | --- | --- | --- | --- | --- | --- | ---
2015 北京文综卷 | 已录入 | sinomaps.com, mp.weixin.qq.com | 17 | verified | 选择 11 题 not_applicable；综合小问 6 题 not_found（rubric:null） | 0 错误 0 警告 | 无
2015 天津文综卷 | 已录入 | sinomaps.com, bodocs.net | 19 | verified | 选择 11 题 not_applicable；综合小问 8 题 not_found（rubric:null） | 0 错误 0 警告 | 无；bodocs 综合题总分转录错误已弃用，按原卷录入
2015 江苏文综卷 | 已录入 | 21cnjy.com, renrendoc.com | 56 | verified | 选择 26 题 not_applicable；综合小问 30 题 not_found（rubric:null） | 0 错误 0 警告 | 无；选做四选二，meta 不声明 total_score
2016 北京文综卷 | 已录入 | bj.xdf.cn, book118.com, ooniu.com | 17 | verified | 选择 11 题 not_applicable；综合小问 6 题 not_found（rubric:null） | 0 错误 0 警告 | 无；PDF 文本不可用，改用网页版双源+答案旁证
2016 天津文综卷 | 已录入 | sinomaps.com, 21cnjy.com, ditu.cn | 20 | verified | 选择 11 题 not_applicable；综合小问 9 题 not_found（rubric:null） | 0 错误 0 警告 | 无；PDF 卷头“共 2 题”为排印讹误，按实际 12/13/14 三题录入
2016 江苏文综卷 | 已录入 | renrendoc.com, bodocs.net | 51 | verified | 选择 26 题 not_applicable；综合小问 25 题 not_found（rubric:null） | 0 错误 0 警告 | 无；30C(3) 来源答案未区分“意义/关键问题”，按原文整体录入并标逐题 verified:false
2017 北京文综卷 | 已录入 | oss-cn-beijing.aliyuncs.com, 21cnjy.com | 17 | verified | 选择 11 题 not_applicable；综合小问 6 题 not_found（rubric:null） | 0 错误 0 警告 | 无；40(1) 两源答案有“经济价值”差异，按原卷答案页录入并标逐题 verified:false
2017 天津文综卷 | 已录入 | gaokao.cn, cnr.cn, bodocs.net | 21 | verified | 选择 11 题 not_applicable；综合小问 10 题 not_found（rubric:null） | 0 错误 0 警告 | 无
2017 江苏文综卷 | 已录入 | sina.cn, newdu.com | 50 | verified | 选择 26 题 not_applicable；综合小问 24 题 not_found（rubric:null） | 0 错误 0 警告 | 无；两源误排第 15/16 题号已按原卷订正；30B(2) 标逐题 verified:false
2018 北京文综卷 | 已录入 | bodocs.net, 21cnjy.com | 17 | verified | 选择 11 题 not_applicable；综合小问 6 题 not_found（rubric:null） | 0 错误 0 警告 | 无
2018 天津文综卷 | 已录入 | bodocs.net, mp.weixin.qq.com | 19 | verified | 选择 11 题 not_applicable；综合小问 8 题 not_found（rubric:null） | 0 错误 0 警告 | 无；bodocs 缺第 9 题 C/D 与第 10～11 题题干，据微信版补全
2018 江苏文综卷 | 已录入 | jnsms.com, stdlibrary.com | 53 | verified | 选择 26 题 not_applicable；综合小问 27 题 not_found（rubric:null） | 0 错误 0 警告 | 无；30D 末问误标（3）按原卷改为（4）
2019 北京文综卷 | 已录入 | faiusr.com, jnsms.net.cn, 21cnjy.com | 17 | verified | 选择 11 题 not_applicable；综合小问 6 题 not_found（rubric:null） | 0 错误 0 警告 | 无；网络版重排 12/13/14，已按原卷 36/40/41 还原
2019 天津文综卷 | 已录入 | jnsms.net.cn, 21cnjy.com | 21 | verified | 选择 11 题 not_applicable；综合小问 10 题 not_found（rubric:null） | 0 错误 0 警告 | 无；21cnjy 重排题号已按原卷 1～11、12/13/14 还原；原卷未标各综合题分值，未填 score
2019 江苏文综卷 | 已录入 | 21cnjy.com, 30gk.com | 61 | verified | 选择 26 题 not_applicable；综合小问 28 题 not_found（rubric:null） | 0 错误 0 警告 | 无；选做四选二，meta 不声明 total_score

跳过清单：无。15 份均按卷头确认为分省自主命题卷（北京文综地理 36/40/41、天津文综地理 12/13/14、江苏地理单科卷），未发现需按全国卷跳过者。

汇总说明：
- 全量校验：`python3 scripts/validate.py <15 份 YAML>` → 15 个文件，449 道题，0 个错误，0 个警告。
- 三条铁律：所有结论均来自已落盘证据（`papers/<年>/<卷别>/sources/<域名>.txt`，首行含 URL 与访问日期 2026-11-30）；
  每份至少两个不同注册域名互证；找不到或未取得可靠图片/评分细则者一律留空或标 note，未编造。
- rubric：综合题每个小问单独进入 `sub_questions`，全部 `rubric_status: not_found` + `rubric: null`；
  选择题 `not_applicable`。两源答案页中的逐点分值属教辅解析，未冒充官方评分细则。
- 逐题保留意见：2016 江苏 30C(3)、2017 北京 40(1)、2017 江苏 30B(2) 标 `verified: false`，
  均在 YAML 内以 answer_note / discrepancies 留痕，未自行拆分或改写来源答案。
- 证据一致性修复：2015 天津移除未归档的 1010jiajiao.com 来源声明；2016 天津补归档 ditu.cn 证据；
  2018 江苏归档文件域名拼写修正为 stdlibrary.com；2017 北京 YAML 的 rubric_note 语法修正。
- 硬性边界：仅写入 `data/2015~2019/` 指定 15 份 YAML 与对应 `papers/` 证据目录；
  未 commit，未改 docs/、INDEX.md、plan/，未触碰其他年份/省份/全国卷文件。
