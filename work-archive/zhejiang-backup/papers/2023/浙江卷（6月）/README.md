# 2023 年 6 月 浙江卷 · 证据与说明

## 1. 试卷信息

| 项目 | 内容 |
| --- | --- |
| 卷头 | 2023 年 6 月浙江省普通高校招生选考科目考试 地理 |
| 满分 / 时长 | 100 分 / 90 分钟 |
| 结构 | 选择题Ⅰ 20×2＝40；选择题Ⅱ 5×3＝15；非选择题 26（12）、27（13）、28（20）＝45 |
| 数据文件 | [data/2023/浙江卷（6月）.yaml](../../../data/2023/浙江卷（6月）.yaml) |
| 验证结论 | 双域名题干一致、答案多源比对（第 4 题冲突已记录）；`verification.status: verified` |
| 完整度 | `full`（题目与参考答案已收全；第 26 题有二手评分细则，第 27、28 题细则未找到） |

## 2. 来源

| 域名 | 标题 | 形式 | 归档文件 | 用途 |
| --- | --- | --- | --- | --- |
| 51jiaoxi.com | 2023年高考真题——地理（浙江卷）（Word版附答案） | 网页文字版，9 页 | [sources/51jiaoxi.com.txt](sources/51jiaoxi.com.txt) | 题干、选项、设问、参考答案 |
| mp.weixin.qq.com | 高考真题2023年6月浙江省选考地理试题、答案及评析 | 公众号文字版（来源标注浙江考试、匠心地理） | [sources/mp.weixin.qq.com.txt](sources/mp.weixin.qq.com.txt) | 题干、题号、分值、答案键 |
| zizzs.com | 2023 年 6 月浙江省普通高校招生选考科目考试 地理 参考答案 | PDF（2 页） | [sources/zizzs.com-1.pdf](sources/zizzs.com-1.pdf)、[sources/zizzs.com.txt](sources/zizzs.com.txt) | 参考答案全文（含 28(4)）、答案键 |
| 21cnjy.com | 2023年浙江省地理高考真题（含选择题答案） | 网页文字快照 | [sources/21cnjy.com.txt](sources/21cnjy.com.txt) | 答案键、分值、第 4 题解析旁证 |
| gk100.com | 2023浙江高考地理真题及答案汇总 | 网页文字快照 | [sources/gk100.com.txt](sources/gk100.com.txt) | 答案键旁证 |
| ima.qq.com | 2023年浙江6月高考地理选考试题评分细则 | 知识库分享文档文字快照 | [sources/ima.qq.com.txt](sources/ima.qq.com.txt) | 第 26 题评分细则（含逐点分值） |

访问日期：2026-11-29。完整访问记录见 [sources/SOURCES.md](sources/SOURCES.md)。

- 教习网：<https://m.51jiaoxi.com/doc-14434626.html>
- 公众号：<http://mp.weixin.qq.com/s?__biz=MzI0MzY3Nzc0Mw==&mid=2247537566&idx=2&sn=6f9bacb9bb264ea125e46397310279a6>
- 答案 PDF：<https://cdn.zizzs.com/zixunzhan/202310/ce78ec4b-fcf2-4298-8694-b7da776cfe07.pdf>
- 二一教育：<https://zy.21cnjy.com/16276050>
- 高考100：<https://gk100.com/read_10918325.htm>
- 评分细则：<https://ima.qq.com/wiki/?shareId=c2ed401d1ff90782ee77dabcfaa6c51c99e16393463ad7df3526f9024c111d46>

## 3. 比对记录

1. **题干**：51jiaoxi.com 与 mp.weixin.qq.com 两个不同域名的第 1—25 题题干、题号、选项以及第 26—28 题材料与设问逐题一致；第 1、3—4、5—6、11—12、21、24—25 题逐项比对通过。分值结构（选择题Ⅰ 2 分、选择题Ⅱ 3 分、非选择题 12/13/20 分）两源一致，合计 100 分。
2. **讹字校正**：教习网 OCR 文本「相五融合→相互融合」「跟踪大阳→跟踪太阳」「甲、乙丙、丁→甲、乙、丙、丁」按另一来源更正；答案中「气候加干旱」「地下水河地表水」「将扩大使用的面积」等疑似讹字保留原文并在 answer_note 说明。
3. **答案**：采用 `1 B、2 A、3 A、4 D、5 D、6 A、7 A、8 C、9 D、10 C、11 B、12 C、13 C、14 A、15 A、16 B、17 C、18 D、19 D、20 C、21 B、22 C、23 D、24 B、25 A`。
   - **第 4 题冲突**：21cnjy.com、gk100.com、公众号（浙江考试/匠心地理）与 21cnjy 分类解析版为 **D（暖干）**，解析以材料给出的「信风、副高控制→晴朗少雨、气温较高」为依据；zizzs.com 答案 PDF、51jiaoxi.com、985ks.com、ytowin.com 为 **B（暖湿）**，解析以「砂砾岩为流水沉积→气候湿润」为依据，但与副高控制线索相悖。本库采用 D，冲突完整记录于 `verification.discrepancies` 与该题 `answer_note`，该题 `verified: false`。
   - 另一公众号转载答案串把第 11 题写成 D，与其余来源及解析逻辑冲突，判为转录错误未采用。
   - 教习网答案页缺第 28 题第(4)问，已由 zizzs.com 答案 PDF 补全。
4. **评分细则**：三组检索（评分细则／阅卷给分点／第 28 题评分标准）后，仅 ima.qq.com 知识库分享文档给出第 26 题三个小问的逐点分值，作为二手细则按 `found` 收录；第 27、28 题共 6 个小问 `not_found`、`rubric: null`，未以解析反推细则。

## 4. 页面图

原卷共 29 幅图（景观图、区域图、统计图、示意图等）。本次未取得可归档的真实图片文件，故 YAML 不写 `figures` 字段，题干与材料中注明「原图见来源链接」，避免引用不存在的图片。

## 5. 版权

试题版权归浙江省教育考试院所有。本目录仅作教学研究性存档，标注来源，不提供商业下载；权利人提出异议即删除对应文件。
