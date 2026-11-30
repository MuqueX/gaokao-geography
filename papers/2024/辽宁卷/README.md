# 2024 年辽宁卷 · 地理

- 结构化数据：[data/2024/辽宁卷.yaml](../../../data/2024/辽宁卷.yaml)
- 验证日期：2026-11-29
- 结论：四域名双源（实为四源）逐题一致，试卷真实；16 道选择题答案四源一致；评分细则未找到
- 试卷性质：2024 年辽宁省普通高中学业水平选择性考试地理，与黑、吉两省共用同一套试题（原卷卷头为“2024 年黑吉辽地理高考真题”）

## 文件清单

| 文件 | 来源 | 说明 |
| --- | --- | --- |
| `sources/gaokao.cn-1.pdf` | static-gkcx.gaokao.cn | 原卷 PDF，9 页，含原图与参考答案 |
| `sources/985ks.com.txt` | www.985ks.com | 网页全文（题干、答案、解析），curl 原始 HTML 转文本 |
| `sources/renrendoc.com.txt` | renrendoc.com | 人人文库网页正文（curl 返回 468，经 WebFetch 提取全文） |
| `sources/mp.weixin.qq.com.txt` | mp.weixin.qq.com | 微信公众号文章全文，含各小问分值 |
| `sources/SOURCES.md` | — | 来源归档记录 |
| `pages/page-1.png` ~ `page-9.png` | gaokao.cn PDF | 原卷页面图，供 YAML 中 `figures` 引用（第 8、9 页为答案页） |

## 来源

| 域名 | 标题 | URL |
| --- | --- | --- |
| gaokao.cn | 2024年黑吉辽地理高考真题（含参考答案） | https://static-gkcx.gaokao.cn/upload/zhenti/20240613/1718250264_6379.pdf |
| 985ks.com | 2024年辽宁高考地理试题及答案 | http://www.985ks.com/show/172961.html |
| renrendoc.com | 2024年辽宁省高考地理试题答案 | https://renrendoc.com/paper/336020325.html |
| mp.weixin.qq.com | 2024年高考地理(黑、吉、辽卷) | http://mp.weixin.qq.com/s?__biz=Mzg2ODczNjMxNg==&mid=2247514744&idx=2&sn=a785511a69a5b6a6c03638deca2598ad |

## 比对结论

- 卷面结构：选择题 16 小题 × 3 分 = 48 分；非选择题 17、18、19 题共 52 分
  （17 题 6+6+6=18 分、18 题 4+6+6=16 分、19 题 6+4+8=18 分），全卷 100 分。
- 题干、题号、选项：逐题核对第 1、4、6、8、10、12、14 题共 7 个题组，
  gaokao.cn PDF、985ks.com、renrendoc.com 三处逐字一致；分值经 mp.weixin.qq.com、
  21cnjy.com 解析版与网易“真题速递”回忆版三处印证。
- 选择题答案：1 B、2 D、3 D、4 C、5 D、6 A、7 C、8 D、9 B、10 C、11 A、
  12 A、13 B、14 D、15 B、16 A；四个来源及官方《试题分析》片段一致。
- 第 19(3) 题参考答案有版本冲突：四来源作“4 月沙尘传输强度有所降低、路径向东和东南”，
  21 世纪教育网解析版作“强度更强、路径偏南”。采用四来源一致版本，差异记入 YAML `verification.discrepancies`。
- 第 17(2) 题答案原文“促使‘非笼养’殖向高质量”脱漏“养”字，按语义订正为“养殖”。
- 评分细则：三组关键词检索后，仅找到辽宁省招考办命题部《2024 年辽宁省普通高等学校招生选择性考试
  地理试题分析》（属试题解析）及各类解析版答案，无含得分点与分值的细则原文；
  17、18、19 题共 9 个小问全部标 `not_found` + `rubric: null`。
- **2026-11-30 补检索**：微信公众号「坤與探索」《官方答案 ‖ 2024 辽宁高考 地理真题》
  （`sources/mp.weixin.qq.com-kunyu-official.txt`，http://mp.weixin.qq.com/s?__biz=Mzk4ODMyMzg0Mw==&mid=2247485103&idx=1&sn=697183b60c1933f04526c0d14e52228c）
  含第17题"评分细则"逐点给分（(2分)、4选3每个2分共6分），据此将 17(1)(2)(3) 升级为 `found`。
  18(1)(2)(3)、19(1)(2)(3) 原文仅有答案要点与小问末尾总分（如"4分""6分"），无逐点给分，
  按 RUBRIC_BRIEF 门槛维持 `not_found`。本卷为黑吉辽四省共用卷，题号与来源一致。

## 版权

本目录文件仅用于教学研究与版本比对。试题、答案著作权归原命题机构及出版单位所有；如有侵权，请发起 Issue，核实后立即删除。
