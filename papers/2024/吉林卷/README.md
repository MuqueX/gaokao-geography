# 2024 年吉林卷 · 地理（2024年吉林省普通高等学校招生选择性考试）

- 结构化数据：[data/2024/吉林卷.yaml](../../../data/2024/吉林卷.yaml)
- 验证日期：2026-11-29
- 结论：五个不同域名来源的题干、题号、选项、分值逐题一致，试卷真实；参考答案采用多源一致的网络整理版；官方评分细则未找到

## 试卷结构

- 选择题 1～16 题，每题 3 分，共 48 分
- 非选择题 17～19 题，共 52 分（17 题 18 分、18 题 16 分、19 题 18 分）
- 满分 100 分。2024 年吉林首次新高考，语数英为新课标Ⅱ卷，地理为吉林省自主命题（黑吉辽共用卷体系）

## 文件清单

| 文件 | 来源 | 说明 |
| --- | --- | --- |
| `sources/gaokzx.com-1.pdf` | cdn.gaokzx.com | 解析版 PDF，14 页，学科网出品，含逐题解析与答案 |
| `sources/gaokao.cn-1.pdf` | static-gkcx.gaokao.cn | 真题+答案 PDF，掌上高考（中国教育在线） |
| `sources/book118.com.txt` | max.book118.com | 纯答案版网页预览文本（前 2 页） |
| `sources/book118-scoring.txt` | max.book118.com | 用户上传《2024年高考地理试题与评分.pdf》预览片段，含评分细则片段 |
| `sources/21cnjy.com.txt` | zy.21cnjy.com | 二一教育页面 WebSearch 快照（含答案与小问分值） |
| `sources/mp.weixin.qq.com.txt` | mp.weixin.qq.com | 微信公众号「梦想地理」解析版全文快照（异版答案对照） |
| `sources/SOURCES.md` | — | 来源归档记录 |

> 原卷含多幅图（土壤剖面、河谷地貌、纳什维尔集聚、恰甫其海等值线、黄河三角洲村落、乌波卢岛、气压距平与沙尘图），
> 未取得可归档的真实图片文件，故 `pages/` 缺失、YAML 未写 `figures` 字段，题干以文字描述并注明“原图见来源链接”。

## 来源

| 域名 | 标题 | URL |
| --- | --- | --- |
| gaokzx.com | 2024年吉林省普通高等学校招生选择性考试 地理（解析版PDF） | https://cdn.gaokzx.com/17183346637222024%E9%BB%91%E5%90%89%E8%BE%BD%E9%AB%98%E8%80%83%E5%9C%B0%E7%90%86%E8%AF%95%E9%A2%98%E5%8F%8A%E7%AD%94%E6%A1%88.pdf |
| gaokao.cn | 2024年黑吉辽地理高考真题（含答案） | https://static-gkcx.gaokao.cn/upload/zhenti/20240613/1718250264_6379.pdf |
| book118.com | 2024年吉林省高考地理真题(纯答案版).docx | https://max.book118.com/html/2024/0619/7065145036006123.shtm |
| 21cnjy.com | 2024年新高考辽宁地理高考真题(含答案)(辽宁、黑龙江、吉林) | https://zy.21cnjy.com/20613774 |
| mp.weixin.qq.com | 2024年普通高中学业水平选择性考试（黑吉辽卷）地理试题（解析版） | https://mp.weixin.qq.com/s?__biz=MzI5OTI0NDg2Mw==&mid=2247486571&idx=1&sn=cab087a4c9cd44ed50b7aaebd2120e05 |
| book118.com | 2024年高考地理试题与评分.pdf（评分细则片段） | https://max.book118.com/html/2026/0916/5134123003013322.shtm |

## 比对结论

- 题干、题号、选项、分值：gaokzx.com、gaokao.cn、book118.com、21cnjy.com、mp.weixin.qq.com 五源一致；
  逐题核对第 1、4、8、9、12、14～16 题，无差异。
- 答案：采用 gaokao.cn / gaokzx.com / book118 纯答案版 / 21cnjy 一致版本
  （1B 2D 3D 4C 5D 6A 7C 8D 9B 10C 11A 12A 13B 14D 15B 16A）。
- 存在异版答案（微信公众号「梦想地理」解析版与 book118 用户上传评分细则件）：
  1C 2B 9A 12D（其余题号相同），且非选择题答案表述不同；已记入 `verification.discrepancies`，未混写。
- 评分细则：三组关键词检索后，仅见 book118 用户上传件片段（17(1) 给出各 2 分，17(2) 只列要点不给分值），
  且其答案串与采用版冲突、真实性未经官方确认，故未采信；17～19 题各小问一律标 `not_found`、`rubric: null`。
- 答案性质：均为网络整理版 / 解析版，非省级考试院官方发布原件。

## 版权

本目录文件仅用于教学研究与版本比对。试题、答案著作权归原命题机构及出版单位所有；如有侵权，请发起 Issue，核实后立即删除。
