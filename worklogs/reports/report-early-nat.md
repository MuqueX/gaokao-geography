# early-nat 采集报告（2015—2019 全国文综卷地理部分）

年份卷别 | 状态 | 来源域名(≥2) | 题数 | 验证状态 | rubric情况 | validate结果 | 失败原因(如有)
--- | --- | --- | --- | --- | --- | --- | ---
2015 全国Ⅰ卷 | 成功 | zz.xdf.cn, sinomaps.com | 21 | verified（双域名逐题核对） | 全部 not_found + rubric:null（综合题按小问标注） | 0 错误 0 警告 | —
2015 全国Ⅱ卷 | 成功 | pptku.net, bodocs.net | 22 | verified（双域名逐题核对） | 全部 not_found + rubric:null（综合题按小问标注） | 0 错误 0 警告 | —
2016 全国Ⅰ卷 | 成功 | renrendoc.com, shimengyuan.com | 21 | verified（双域名逐题核对） | 全部 not_found + rubric:null（综合题按小问标注） | 0 错误 0 警告 | —
2016 全国Ⅱ卷 | 成功 | kimooc.com, 21cnjy.com | 21 | verified（双域名逐题核对） | 全部 not_found + rubric:null（综合题按小问标注） | 0 错误 0 警告 | —
2016 全国Ⅲ卷 | 成功 | bodocs.net, kimooc.com, sinomaps.com | 21 | verified（三域名逐题核对） | 全部 not_found + rubric:null（综合题按小问标注） | 0 错误 0 警告 | —
2017 全国Ⅰ卷 | 成功 | beidoustudy.com, mp.weixin.qq.com, zxxk.com | 21 | verified（三域名逐题核对） | 全部 not_found + rubric:null（综合题按小问标注） | 0 错误 0 警告 | —
2017 全国Ⅱ卷 | 成功 | beidoustudy.com, xdf.cn | 20 | verified（双域名逐题核对） | 全部 not_found + rubric:null（综合题按小问标注） | 0 错误 0 警告 | —
2017 全国Ⅲ卷 | 成功 | bendibao.com, wuhaneduyun.cn, chaoxing.com | 20 | verified（三域名交叉拼接核对） | 全部 not_found + rubric:null（综合题按小问标注） | 0 错误 0 警告 | —
2018 全国Ⅰ卷 | 成功 | jnsms.net.cn, xdf.cn | 21 | verified（双域名逐题核对） | 全部 not_found + rubric:null（综合题按小问标注） | 0 错误 0 警告 | —
2018 全国Ⅱ卷 | 成功 | jnsms.com, 21cnjy.com | 23 | verified（双域名逐题核对） | 全部 not_found + rubric:null（综合题按小问标注） | 0 错误 0 警告 | —
2018 全国Ⅲ卷 | 成功 | jnsms.net.cn, yysedu.cn | 20 | verified（双域名逐题核对） | 全部 not_found + rubric:null（综合题按小问标注） | 0 错误 0 警告 | —
2019 全国Ⅰ卷 | 成功 | jnsms.net.cn, mayiwenku.com | 21 | verified（双域名逐题核对） | 全部 not_found + rubric:null（综合题按小问标注） | 0 错误 0 警告 | —
2019 全国Ⅱ卷 | 成功 | kimooc.com, renrendoc.com | 21 | verified（双域名逐题核对；renrendoc 仅覆盖前8题，kimooc 补足全卷） | 全部 not_found + rubric:null（综合题按小问标注） | 0 错误 0 警告 | —
2019 全国Ⅲ卷 | 成功 | bodocs.net, zy.21cnjy.com, mp.weixin.qq.com | 20 | verified（三域名逐题核对） | 全部 not_found + rubric:null（综合题按小问标注） | 0 错误 0 警告 | —

合计：14 份，293 道题（含小问），全部通过 `scripts/validate.py`（0 错误、0 警告）。

## 备注

- 原任务简报写“共最多 13 份”，但按指定文件清单（2015/2016 各 2 份 + 2017/2018/2019 各 3 份）实际为 **14 份**，已全部录入。
- 题号按原卷恢复：2018Ⅱ（21cnjy 重排为 12/13）、2019Ⅱ（kimooc 重排为 12/13 及 14-A/B）已恢复为 36/37/43/44；2019Ⅲ 原卷选考地理编号为 42/43（历史选考 44—46），按多源一致的原文录入，未套用Ⅰ/Ⅱ卷的 43/44。
- 评分细则：所有来源均只提供参考答案/解析，未见官方含分值细则原文，故综合题每个小问及选考题一律 `rubric_status: not_found` + `rubric: null`；含分值参考答案未冒充细则。
- 证据落盘：每份试卷在 `papers/<年份>/<卷别>/sources/` 下至少有 2 个不同域名的 `.txt` 摘录，首行写 URL 与访问日期，并登记于 `SOURCES.md`。
- 受限来源采用 WebFetch / WebSearch 缓存摘录并在证据文件中注明获取方式：2016Ⅰ shimengyuan.com、2016Ⅱ 21cnjy.com、2017Ⅰ mp.weixin.qq.com、2018Ⅱ 21cnjy.com、2019Ⅱ kimooc.com、2019Ⅲ zy.21cnjy.com 与 mp.weixin.qq.com、2017Ⅲ wuhaneduyun.cn 与 chaoxing.com。
- 2019Ⅱ 第 11 题 kimooc 页“正确答案”栏为空，依其解析“被风力吹蚀搬运的泥沙在周边沉积，使周边地区土地更容易沙化”判定为 C，已写入 `verification.discrepancies`。
- 未执行 commit；未修改 `docs/`、`INDEX.md`、`plan/`；未触碰其他年份/省份已有文件。
