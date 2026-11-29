# 2024 年全国甲卷 · 文科综合（地理部分）

- 结构化数据：[data/2024/全国甲卷.yaml](../../../data/2024/全国甲卷.yaml)
- 验证记录：[docs/VERIFICATION.md](../../../docs/VERIFICATION.md#2024-年全国甲卷文综地理部分)
- 验证日期：2026-11-29
- 结论：双源题干逐题一致，试卷真实；答案采用三源一致版本；官方评分细则未找到

## 文件清单

| 文件 | 来源 | 说明 |
| --- | --- | --- |
| `source-book118.pdf` | max.book118.com | 原始 PDF，14 页，含 2024—2022 三年全国甲卷地理与答案（2024 部分完整） |
| `source-gk100-geography.pdf` | www.gk100.com | 由该站图片版地理部分 6 页合成，未改动图像内容 |
| `source-gaokao-cn-answers.pdf` | static-gkcx.gaokao.cn | 文综参考答案，5 页 |
| `pages/page-01.png` ~ `page-06.png` | www.gk100.com | 原卷页面图，供 YAML 中 figures 引用 |

> gk100 原文为整份文综（含政治、历史），此处仅归档地理部分的 6 页。

## 来源

| 域名 | 标题 | URL |
| --- | --- | --- |
| gk100.com | 2024全国甲卷文综试卷真题及答案 | https://www.gk100.com/read_21437714.htm |
| book118.com | 高考全国甲卷：《地理》科目高考真题与参考答案（2024 年） | https://max.book118.com/try_down/507154024200006163.pdf |
| docin.com | 2024年高考真题 全国甲卷地理（解析版） | https://www.docin.com/touch_new/preview_new.do?id=4928566275 |
| gaokao.cn | 2024年普通高等学校招生全国统一考试（全国甲卷）文科综合 参考答案 | https://static-gkcx.gaokao.cn/upload/zhenti/20250605/1749090039_6355.pdf |
| zxxk.com | (网络收集版)2024年全国甲卷文综地理高考真题文档版(含答案) | https://m.zxxk.com/soft/45843903.html |

## 比对结论

- 题干、题号、分值：gk100 图片版与 book118 文字版逐题一致。
- 答案：book118、docin、gaokao.cn 一致；gk100 答案页有 5 处不同，判定为错误版本。
- 第 3 题选项 B、D 重复，两个来源均如此，保留原样并注明。
- 评分细则（2026-11-30 第三轮补全）：必考题 36/37 题各小问全网均为参考答案+整题/小问分值（21cnjy 解析版、gaokao.cn、book118），无逐点采分细则 → 维持 `not_found`；43 题（旅游地理选考题）找到带分值的开放题分档标准，升级为 `found`；44 题（环境保护选考题）多个来源标注"暂缺"，维持 `not_found`。
  - 43 题评分标准：产品名称"密切相关(2分)/有关联(1分)"、参与感互动度(3-4分)、体验性(3-4分)。来源：微信公众号《2024高考地理(全国甲卷)(参考答案)》标注"按点评分"；人人文库/21cnjy《2025届高考地理二轮复习课件-专题45 旅游地理》转载同一标准。归档 [sources/weixin-43-scoring-standard.txt](sources/weixin-43-scoring-standard.txt)。
  - 题号对应：文综卷地理部分第14题 = 全国卷编号43，题干完全一致，已核对。

## 版权

本目录文件仅用于教学研究与版本比对。试题、答案著作权归原命题机构及出版单位所有；如有侵权，请发起 Issue，核实后立即删除。
