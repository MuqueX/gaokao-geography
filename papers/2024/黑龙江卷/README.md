# 2024 年黑龙江卷地理 · 证据归档

## 卷别认定

2024 年黑龙江首次参加新高考。地理为`普通高等学校招生选择性考试`单科卷，满分 100 分，**不是全国卷**。原卷题名《2024 年黑龙江省普通高等学校招生选择性考试 地理》；21 世纪教育网等题库题录为《2024 年黑、吉、辽普通高等学校招生选择性考试地理试卷》，即黑、吉、辽三省共用卷（语数外另用新课标Ⅱ卷）。

## 结构

- 选择题 16 题 × 3 分 = 48 分
- 非选择题 17—19 题 = 52 分（17: 6+6+6；18: 4+6+6；19: 6+4+8）

## sources/

| 文件 | 域名 | 用途 |
| --- | --- | --- |
| `gaokao.cn-1.pdf` | gaokao.cn | 原卷 PDF 与所附答案（题干、答案主源） |
| `985ks.com.txt` | 985ks.com | 全文 + 答案 + 解析（交叉核对） |
| `qq.com.txt` | qq.com（微信公众号） | 原卷全文、各小问分值、参考答案（非官方） |
| `zujuan.21cnjy.com.txt` | 21cnjy.com | 题干、题号、选项、题图 URL（交叉核对） |
| `zy.21cnjy.com.txt` | 21cnjy.com | 解析版答案与解析 |
| `renrendoc.com.txt` | renrendoc.com | 题干、答案（交叉核对） |
| `book118.com.txt` | book118.com | 评分细则检索；答案串与主流来源冲突，未采用 |

来源明细见 [`sources/SOURCES.md`](sources/SOURCES.md)。

## pages/

`q4-5_soil.png`、`q8-9_valley.png`、`q10-11_nashville.png`、`q12-13_reservoir.png`、`q14-16_village1.png`、`q14-16_village2.png`、`q18_upolu.png`、`q19_pressure.png`（含图 1、图 2-a、图 2-b），均取自 21cnjy 题图服务器 `tikupic.21cnjy.com`。

## 核对与缺口

- 题干/题号/选项/分值：gaokao.cn PDF、21cnjy 组卷网、985ks、微信原卷版四源逐题一致。
- 答案：以 gaokao.cn PDF 所附答案为准，与 21cnjy 解析版、985ks、renrendoc、微信原卷版一致；个别来源的冲突已记入 YAML 的 `verification.discrepancies`。
- 评分细则：检索到的 book118《2024 年高考地理试题与评分.pdf》答案串与 gaokao.cn PDF 严重冲突，且预览仅第 17(1) 题逐点给出分值、第 17(2) 题只列要点未给分值，未见省考试院原件；按"找不到就留空"原则，17—19 题各小问一律 `rubric_status: not_found` + `rubric: null`。
