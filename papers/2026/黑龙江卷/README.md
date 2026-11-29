# 2026 年黑龙江卷 · 地理（黑吉辽蒙共用选考卷）

- 结构化数据：[data/2026/黑龙江卷.yaml](../../../data/2026/黑龙江卷.yaml)
- 验证日期：2026-11-29（详见 YAML 中 `verification` 块与 `sources/SOURCES.md`）
- 结论：双域名题干逐题一致，试卷真实；选择题答案以官方考证版本为准（网传版两题错误已记录）；网络转载版评分参考含逐点分值，按 `found` 收录并标注二手。

## 试卷概况

- 原卷标题：2026年黑龙江省普通高等学校招生选择性考试 地理
- 共用卷：黑吉辽蒙（黑龙江、吉林、辽宁、内蒙古）
- 结构：选择题 16 小题 × 3 分 = 48 分；非选择题 3 小题（17/18/19）= 52 分；满分 100 分
- 题数：25 个录入单元（16 道选择题 + 9 个综合题小问）

## 文件清单

| 文件 | 来源 | 说明 |
| --- | --- | --- |
| `sources/mp.weixin.qq.com.txt` | mp.weixin.qq.com | 小新爱地理《2026黑龙江高考地理试卷及答案》：全文题干、选项、分值、逐题答案与解析 |
| `sources/yeyulingfeng.com.txt` | yeyulingfeng.com | 《2026年高考地理真题(东北卷)》：全文题干 + 《参考答案和评分参考》（含每点分值） |
| `sources/renrendoc.com.txt` | renrendoc.com | 人人文库《2026年黑龙江普通高中学业水平选择性考试地理试题及答案》：答案交叉核对 |
| `sources/mp.weixin.qq.com-2.txt` | mp.weixin.qq.com | 讲地理的乔老师：官方答案考证（第 3 题 D、第 12 题 C，网传版误为 C、B） |
| `sources/zy.21cnjy.com.txt` | zy.21cnjy.com | (网络参考版)黑吉辽蒙2026年高考真题地理试卷(含答案)：评分参考交叉核对 |
| `sources/SOURCES.md` | — | 归档记录（URL、用途、sha256 见各次脚本输出） |

> 原卷含图 1～图 9、表 1；未取得真实图片文件，按规范不建 `pages/`，YAML 不写 `figures`，材料末尾注明「原图见来源链接」。

## 来源

| 域名 | 标题 | URL |
| --- | --- | --- |
| mp.weixin.qq.com | 2026黑龙江高考地理试卷及答案 | http://mp.weixin.qq.com/s?__biz=MzAxNTU4MjMyMw==&mid=2247491219&idx=1&sn=b9d151377a2f24f071e41fac098924e3&chksm=9ae34dc4110976a8823bf7ddb1ebd9d49d249d0487553450a5615dd671dfe9512efd76e15e12#rd |
| yeyulingfeng.com | 2026年高考地理真题(东北卷) | https://www.yeyulingfeng.com/a/782188.html |
| renrendoc.com | 2026年黑龙江普通高中学业水平选择性考试地理试题及答案 | https://m.renrendoc.com/paper/532473225.html |
| mp.weixin.qq.com | 2026年黑吉辽蒙高考地理真题解析（选择题官方答案），网传答案有两题错误 | http://mp.weixin.qq.com/s?__biz=MzI1MDUxNDE1Mw==&mid=2247522223&idx=1&sn=2146329f5cefe8593062e80edd098b31&chksm=e8bec008b4a508f2c0cca7f3d5574d472691f32e4a259af7f67b35fb3d10c1e58d9d704ae7fa#rd |
| zy.21cnjy.com | (网络参考版)黑吉辽蒙2026年高考真题地理试卷(含答案) | https://zy.21cnjy.com/25973197 |

## 比对结论

- 题干、题号、选项、分值：mp.weixin.qq.com 与 yeyulingfeng.com 第 1、3、12 题及 17～19 题材料/小问/分值逐题一致，zy.21cnjy.com 排版版亦一致。
- 选择题答案：1.D 2.B 3.D 4.A 5.C 6.D 7.D 8.C 9.D 10.A 11.A 12.C 13.A 14.B 15.B 16.C。yeyulingfeng.com 所附答案串「DBCAC DDCDA ABABBC」把第 3 题记为 C、第 12 题记为 B，经乔老师文章考证为网传错误版本，未采用。
- 第 14～16 题网传答案一致但网上存在争议（题组信息较少，有一定推测性），按一致答案录入并在 YAML 记录。
- 评分参考：经 3 组关键词检索，在 yeyulingfeng.com、zy.21cnjy.com 及多篇微信公众号文章找到含逐点分值的《参考答案和评分参考》，17/18/19 各小问标 `found`；均为二手转载/整理版，非省考试院原件，已写明 `rubric_source`。

## 缺口

- 未取得黑龙江省招生考试院官方发布的评分细则原件 PDF，评分参考均为网络转载版。
- 未取得原卷真实图片（图 1～9、表 1），相关题目的图示信息以文字注明，需看图请访问来源链接。

## 版权

本目录文件仅用于教学研究与版本比对。试题、答案著作权归原命题机构及出版单位所有；如有侵权，请发起 Issue，核实后立即删除。
