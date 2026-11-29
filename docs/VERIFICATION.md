# 验证标准

本项目判定一份试卷“真实”的标准是**双域名交叉验证**，而不是单一来源、截图或记忆。

## 1. 判定规则

一份试卷同时满足以下条件，才可标记 `verification.status: verified`：

1. 至少有两个**不同注册域名**的来源；
2. 两个来源的试卷标题指向同一场考试（同一省/全国卷、同一年份、同一科目）；
3. 逐题比对后，**题干、题号、选项、分值**一致；
4. 上述比对结果记录在 `verification.sources` 与本目录的试卷 README 中。

仅题目文本一致、但分值或题号不同，标记为 `partial` 并写明差异，不得标 `verified`。

## 2. 答案的处理

试题真实 ≠ 答案正确。答案另行执行多源比对：

- 三个及以上独立来源一致 → 采用，`answer_key` 记录结论；
- 来源冲突 → 以**解析逻辑能自洽**的版本为准，同时记录全部冲突；
- 仍无法判定 → 相关题目 `verified: false`，并在 `answer_note` 写明分歧；
- 开放性试题（如 43、44 题）本身无唯一答案，所录为参考示例，`verified: false`。

## 3. 评分细则的处理

- 只有拿到**官方或权威发布的评分细则原文**，才可 `rubric_status: found`；
- 解析、答案要点、教辅总结**不得**当作评分细则；
- 已检索但未找到 → `not_found`，`rubric: null`，并在 `rubric_note` 记录检索范围；
- 尚未检索 → `pending`，`rubric: null`。

校验脚本会拦截“状态为 not_found 却填写 rubric”的文件。

## 4. 冲突与错误版本的记录

遇到来源冲突时，不删除、不静默修改，而是：

1. 在 `verification.discrepancies` 中记录冲突内容；
2. 在题目 `note` / `answer_note` 中标注；
3. 保留原始文件，便于复核。

---

# 已完成的验证记录

## 2024 年全国甲卷（文综地理部分）

- 数据文件：[data/2024/全国甲卷.yaml](../data/2024/全国甲卷.yaml)
- 原始归档：[papers/2024/全国甲卷/](../papers/2024/全国甲卷/)
- 验证日期：2026-11-29
- 结论：**试卷真实（双源逐题一致）**；答案采用三源一致版本；评分细则未找到

### 4.1 来源

| 域名 | 标题 | 形式 | 用途 |
| --- | --- | --- | --- |
| gk100.com | 2024全国甲卷文综试卷真题及答案 | 图片版 6 页 | 题干、题号、分值、图 |
| book118.com | 高考全国甲卷：《地理》科目高考真题与参考答案（2024 年） | PDF 文字版 | 题干、参考答案 |
| docin.com | 2024年高考真题 全国甲卷地理（解析版） | 网页预览 | 答案、解析 |
| gaokao.cn | 2024年普通高等学校招生全国统一考试（全国甲卷）文科综合 参考答案 | PDF | 答案核对 |
| zxxk.com | (网络收集版)2024年全国甲卷文综地理高考真题文档版(含答案) | 网页摘要 | 答案旁证 |

### 4.2 选择题答案比对

| 题号 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| gk100.com | A | C | D | B | C | A | D | A | D | C | C |
| book118.com | A | C | A | B | D | C | B | A | D | A | C |
| docin.com | A | C | A | B | D | C | B | A | D | A | C |
| gaokao.cn | A | C | A | B | D | C | B | A | D | A | C |
| zxxk.com | A | C | B | B | D | C | B | A | D | A | C |
| **采用** | **A** | **C** | **A** | **B** | **D** | **C** | **B** | **A** | **D** | **A** | **C** |

- gk100 答案页在第 3、5、6、7、10 题与其余来源不同，且与题目解析逻辑矛盾，判定为**串卷/错误答案页**，未采用。
- 第 3 题 zxxk 标 B，但 docin 解析明确论证①③正确，book118 与 gaokao.cn 均为 A，采用 A。

### 4.3 题干比对

- gk100 图片版第 1～6 页与 book118 文字版逐题对照：11 道选择题、36 题（4 小问）、37 题（4 小问）、43 题、44 题，题干与分值一致。
- book118 将题号重排为 12～15，已按原卷恢复为 36、37、43、44。
- book118 选择题导语误写为“35 小题、140 分”，属整卷套用错误；按 gk100 原卷更正为“11 小题、44 分”。
- 第 3 题选项在 gk100 与 book118 中均出现 B、D 同为“①④”的重复，保留原样并在 `note` 注明，不臆改。

### 4.4 评分细则

- 检索范围：gk100、book118、docin、学科网、中国教育报、教育部试题分析转载。
- 结果：**未找到官方评分细则**，仅有参考答案与解析。
- 处理：36、37、43、44 题全部 `rubric_status: not_found`，`rubric: null`，未以解析冒充细则。

## 2025 年 6 月 浙江卷

- 数据文件：[data/2025/浙江卷（6月）.yaml](../data/2025/浙江卷（6月）.yaml)
- 原始归档：[papers/2025/浙江卷（6月）/](../papers/2025/浙江卷（6月）/README.md)
- 验证日期：2026-11-29
- 结论：**试卷真实（双源一致）**；答案双源一致；无评分细则

| 域名 | 形式 | 用途 |
| --- | --- | --- |
| gaokzx.com | PDF 文字版（8 页）＋解析 | 题干、答案 |
| gaokaozhitongche.com | 网页文本 | 题干、答案核对 |

- 第 1—25 题题干与选项逐题一致；该网页把卷别标为“新高考Ⅰ卷”，按正文卷头更正为“2025 年 6 月浙江省普通高校招生选考科目考试 地理”。
- 答案键：1 B、2 A、3 A、4 D、5 B、6 D、7 D、8 C、9 B、10 C、11 A、12 D、13 C、14 D、15 B、16 A、17 D、18 C、19 C、20 C、21 C、22 A、23 A、24 B、25 B。
- 卷面未标非选择题各题分值，数据文件不填 `score`；不为了凑满 100 分而人为分配。

## 2024 年 6 月 浙江卷

- 数据文件：[data/2024/浙江卷（6月）.yaml](../data/2024/浙江卷（6月）.yaml)
- 原始归档：[papers/2024/浙江卷（6月）/](../papers/2024/浙江卷（6月）/README.md)
- 验证日期：2026-11-29
- 结论：**试卷真实（双源题干一致）**；选择题答案三处一致；非选择题采分点为二手评分参考

| 域名 | 形式 | 用途 |
| --- | --- | --- |
| gaokzx.com | PDF 文字版（7 页）＋答案与采分点 | 题干、答案、采分点 |
| gaokao.cn | 答案 PDF（2 页） | 选择题答案 |
| gaokaozhitongche.com | 扫描版 PDF（11 页） | 卷头、第 1—4 题 |

- 文字版与扫描版卷头、大题说明、第 1—4 题逐字一致；两版仅分组提示语不同。
- 选择题答案：1 C、2 B、3 A、4 C、5 C、6 D、7 D、8 A、9 A、10 B、11 A、12 A、13 B、14 B、15 D、16 A、17 C、18 A、19 B、20 C、21 B、22 D、23 B、24 C、25 D。
- 评分细则：26—28 题 10 个小问均 `found`，原文含“（x 分）（采分点：…）”与“说明”。`rubric_source` 标注“二手：cdn.gaokzx.com 参考答案（含采分点）”，**不是**省考试院原件。

## 2022 年 6 月 浙江卷

- 数据文件：[data/2022/浙江卷（6月）.yaml](../data/2022/浙江卷（6月）.yaml)
- 原始归档：[papers/2022/浙江卷（6月）/](../papers/2022/浙江卷（6月）/README.md)
- 验证日期：2026-11-29
- 结论：**试卷真实（双源题干一致）**；答案仅单源

| 域名 | 形式 | 用途 |
| --- | --- | --- |
| zizzs.com | PDF 文字版（10 页） | 题干、分值、图 |
| jinchutou.com | 网页文本 | 题干核对、答案 |

- 第 1—25 题与 26—29 题逐题一致；两源均为 OCR 文本，讹字位置不同，已互相校正并在 `meta.notes` 说明。
- 答案键：1 B、2 B、3 D、4 B、5 B、6 A、7 B、8 A、9 A、10 B、11 D、12 C、13 A、14 C、15 C、16 D、17 C、18 A、19 D、20 C、21 D、22 A、23 A、24 B、25 C。
- PDF 无答案页，答案只有金锄头一源，故 `answer_key` 记“单源”。

## 2021 年 6 月 浙江卷

- 数据文件：[data/2021/浙江卷（6月）.yaml](../data/2021/浙江卷（6月）.yaml)
- 原始归档：[papers/2021/浙江卷（6月）/](../papers/2021/浙江卷（6月）/README.md)
- 验证日期：2026-11-29
- 结论：**单源全文，`partial`**

| 域名 | 形式 | 用途 |
| --- | --- | --- |
| gaokzx.com | PDF 文字版（12 页）＋答案 | 题干、答案 |

- 第二源尝试：21 世纪教育网返回数据库错误（500）、学科网组卷页无静态文本、tthaoke/7cxk 需登录或 403。
- 仅做卷内一致性核对：题号 1—25 连续、选择题分值合计 55、非选择题四题合计 45，总分 100。
- 答案键：1 B、2 C、3 A、4 A、5 D、6 D、7 B、8 C、9 D、10 A、11 D、12 C、13 D、14 B、15 A、16 C、17 C、18 B、19 A、20 B、21 B、22 A、23 C、24 D、25 C。

---

# 东北地区（辽宁 / 吉林 / 黑龙江）验证记录（2026-11-29 批次）

> 本批次由 6+6 个子智能体分两批采集，全部执行双域名交叉验证。辽宁自 2021 年、吉林与黑龙江自 2024 年进入新高考选择性考试；2024 起东三省（2025/2026 含内蒙古）地理为**共用卷**，清单按省份分列条目，各文件在 `notes` 与 `province` 中如实标注共用关系。

## 汇总表

| 年份 | 卷别 | 题数（含小问） | 完整性 | 双源验证 | 评分细则 | 主要来源域名 |
| --- | --- | --- | --- | --- | --- | --- |
| 2021 | 辽宁卷 | 24 | full | verified | 8 小问 not_found | gengsan.com、kimooc.com、cooco.net.cn |
| 2022 | 辽宁卷 | 25 | full | verified | 9 小问 not_found | gaokao.eol.cn、cgzdl.com、cooco.net.cn |
| 2023 | 辽宁卷 | 25 | full | verified | 9 小问 found（二手评分参考转录） | pptku.net、mp.weixin.qq.com、kimooc.com |
| 2024 | 辽宁卷 | 25 | full | verified | 9 小问 not_found | gaokao.cn、985ks.com、renrendoc.com |
| 2024 | 吉林卷 | 25 | full | verified | 9 小问 not_found | gaokzx.com、gaokao.cn、book118.com |
| 2024 | 黑龙江卷 | 25 | full | verified | 9 小问 not_found | gaokao.cn、985ks.com、qq.com |
| 2025 | 辽宁卷 | 25 | full | verified | 9 小问 not_found | jhgk.cn、985ks.com、sjds.net |
| 2025 | 吉林卷 | 25 | full | verified | 9 小问 not_found | gaokao.cn、jhgk.cn、gaokzx.com |
| 2025 | 黑龙江卷 | 25 | full | verified | 9 小问 not_found | gaokao.cn、jhgk.cn、985ks.com |
| 2026 | 辽宁卷 | 25 | partial | verified | 9 小问 not_found | gaokaozhitongche.com、sjds.net、cgzdl.com |
| 2026 | 吉林卷 | 25 | full | verified | 9 小问 found（二手逐点 2 分） | gaokaozhitongche.com、51jiaoxi.com、cgzdl.com |
| 2026 | 黑龙江卷 | 25 | full | verified | 9 小问 found（二手逐点 2 分） | mp.weixin.qq.com、yeyulingfeng.com、renrendoc.com |

## 共用卷与交叉核对结论

1. **2024 卷**：辽宁、吉林、黑龙江三份的 25 个叶子题答案与题号一致，逐题核对题干/题号/选项/分值相同，确认为同一份“2024 年黑吉辽卷”。差异仅在转录空格与答案措辞，非实质冲突。
2. **2025 卷**：辽宁、吉林、黑龙江三份指纹完全一致（`ac4954542256`），首题“黄杜村白茶衍生产业”，确认为同一份“黑吉辽蒙卷”；源标题含内蒙古。
3. **2026 卷**：辽宁、吉林、黑龙江三份选择题 1—16 答案逐题一致（1 D、2 B、3 D、4 A、5 C、6 D、7 D、8 C、9 D、10 A、11 A、12 C、13 A、14 B、15 B、16 C）；指纹差异来自转录排版。第 3 题、第 12 题的网络异说已记入各卷 `discrepancies`。2026 辽宁卷首轮因小问分值来源标错标 `partial`，第二轮经网易真题文字版与夜雨聆风双源核实分值（17 题 6/4/6、18 与 19 各 6/6/6，与大题 16/18/18 自洽）后已补填并升为 `full`。
4. **答案性质**：全部为网络整理版 / 考生回忆版 / 解析版，非省考试院官方发布；分歧均记录在各卷 `verification.discrepancies`，未静默取舍。
5. **评分细则**：2023 辽宁、2026 吉林/黑龙江找到网络转载的《参考答案和评分参考》且逐点给出分值，按 `found` 收录并在 `rubric_source` 标注“二手”，**非考试院原件**；其余各卷三组检索仅得解析或试题评析，一律 `not_found` + `rubric: null`，未以解析冒充细则。
6. **图片**：多数卷原卷配图未取得可用文件，未写 `figures`，材料注明“原图见来源链接”；2024 黑龙江卷归档了 8 张原图。

### 评分细则第二轮深挖复核（同日）

对 9 份首轮 `not_found` 的东北卷执行第二轮三组关键词深挖（评分细则 / 阅卷给分点采分点 / 评分参考题号分值），逐题按“仅参考答案”“参考答案+每题分值”“逐点给分（得分点+每点分值）”三档严格判定：

- **2026 辽宁卷**：二一教育与微信网络收集版评分说明逐点标 2 分并注明“答对 3 点得 6 分”，符合 `found` 标准，9 小問由 `not_found` 改为 `found`（二手来源已标注）；同时补全小问分值，`completeness` 升为 `full`。
- **其余 8 份维持 `not_found`**：2021/2022 辽宁、2024 辽宁/吉林/黑龙江、2025 辽宁/吉林/黑龙江。命中来源要么仅“参考答案+每题分值”（如 17 题 6+6+6，无逐点给分），要么是教辅/自媒体/阅卷回忆的逐点分值且互相矛盾（如 2024 吉林 book118 上传件的答案串与本库采用版冲突、2025 机器生成件答案与四源冲突且分值自相矛盾），均不满足可采信细则标准。按“禁止由解析反推细则、宁可缺失不可编造”一律维持 `not_found`，并在各题 `rubric_note` 补记检索证据。
- 本轮新归档 34 份来源文本至各卷 `sources/`，`SOURCES.md` 已登记。复核后东北 12 卷细则状态：`found` 36 小问（2023 辽宁、2026 吉林/辽宁/黑龙江）、`not_found` 71 小问。

# 2026-11-29 批量扩充批次（东部地区）

本批次由 6 个并行采集子智能体完成，覆盖浙江缺口场次与东部地区 9 省市。所有试卷均执行双域名核验、证据先落盘（`papers/<年>/<卷别>/sources/` 含首行 URL + 访问日期），并通过 `validate.py`（全库 0 错误）。逐卷来源明细见各 `papers/<年>/<卷别>/README.md` 与数据文件 `verification.sources`。

## 浙江缺口场次（P0 收尾）

| 卷别 | 来源域名（≥2） | 结论 | 备注 |
| --- | --- | --- | --- |
| 2023 浙江（6月） | jiaoyuwu.com、21cnjy.com、gaokaozhitongche.com、gk100.com | verified | 卷头确认自主命题；第 4 题答案排印讹误已记 discrepancies |
| 2023 浙江（1月） | 21cnjy.com、985ks.com、zizzs.com | verified | 10 小问采分点按二手 found 收录 |
| 2025 浙江（1月） | 21cnjy.com、qq.com、cgzdl.com | verified | 10 小问采分点二手 found |
| 2024 浙江（1月） | 985ks.com、qq.com、21cnjy.com | verified | 7 小问 found，3 小问仅给总分按 not_found |
| 2022 浙江（1月） | kimooc.com、qq.com、huixiang.com | verified | 三源一致 |
| 2021 浙江（1月） | newdu.com、51jiaoxi.com、qq.com | verified | 第 5/25 题答案分歧，采用两源一致版本 |
| 2020 浙江（1月） | 51jiaoxi.com、zjexam.cn、zizzs.com | verified | 扫描版人工看图核对 |
| 2020 浙江（6月） | eol.cn、ttzyw.com、yeyulingfeng.com | verified | 卷头为 7 月（疫情延期），命名沿用 6 月 |

## 东部地区省份（北京/天津/上海/江苏/山东/河北/广东/福建/海南）

| 卷别 | 来源域名（≥2） | 结论 | 备注 |
| --- | --- | --- | --- |
| 2024、2025 北京卷 | gaokaozhitongche.com / gaokzx.com、jhgk.cn 等 | verified | 部分卷面未印非选择题分值，按规范不填 score |
| 2024、2025 天津卷 | gaokzx.com、renrendoc.com 等 | verified | 转录版补注分值与原卷不符，已记录 |
| 2024、2025 上海卷 | gaokaozhitongche.com、woaigaokao.com 等 | **partial** | 上海官方不公开原题，仅有回忆版；多版分值/答案冲突 |
| 2024、2025 江苏卷 | 51jiaoxi.com、985ks.com、gaokao.cn 等 | verified | 个别题答案分歧按两源一致采用并标 verified:false |
| 2024、2025 山东卷 | gaokao.cn、gaokzx.com 等 | verified | 卷头为 15×3+综合 55，已纠正简报假设 |
| 2024、2025 河北卷 | 100hsl.com、gaokzx.com 等 | verified | 卷头为 16×3+综合 52 |
| 2024、2025 广东卷 | gaokao.cn、gaokaozhitongche.com 等 | verified | 开放题 19(3) 两源思路不同，标 verified:false |
| 2024、2025 福建卷 | book118.com、985ks.com 等 | verified | 第 11/12 题答案冲突已留痕 |
| 2022—2025 海南卷 | gaokzx.com、gaokaozhitongche.com、renrendoc.com 等 | verified | 2023 第 2 题答案分歧（A vs C），标 verified:false |

## 本批次评分细则结论

所有东部省份卷均未获得含得分点与分值的官方评分细则，综合题一律 `rubric_status: not_found` + `rubric: null`；仅浙江部分场次有二手采分点（逐点带分值，已在 `rubric_source` 标注"二手：来源名"）。未以参考答案或解析反推评分细则。

---

# 2026-11-29 第二批扩充（2026 年卷 + 2020—2023 早年卷）

本批次由 8 个并行采集子智能体完成，新增 39 份试卷。全部执行双域名核验、证据先落盘（`papers/<年>/<卷别>/sources/` 首行 URL + 访问日期），并通过 `validate.py`（全库 72 文件 0 错误）。逐卷来源明细见各 `papers/<年>/<卷别>/README.md` 与数据文件 `verification.sources`。

## 2026 年卷（11 份：东部 10 省市 + 浙江两场）

| 卷别 | 来源域名（≥2） | 结论 | 备注 |
| --- | --- | --- | --- |
| 2026 北京卷 | gaokaozhitongche.com、renrendoc.com、panqjy.cn | verified | 卷面未印非选择题分值，不填 score |
| 2026 天津卷 | gaokaozhitongche.com、21cnjy.com、xkw.com | verified | 括注给分提示非官方细则 |
| 2026 浙江（1月） | gaokaozhitongche.com、21cnjy.com、ksft.cn | verified | 6 小问二手采分点 found |
| 2026 浙江（6月） | gaokaozhitongche.com、renrendoc.com、sjds.net | verified | 10 小问二手采分点 found；21cnjy 错版答案表未采用 |
| 2026 上海卷 | gaokaozhitongche.com、book118.com、qq.com | **partial** | 官方不公开原题，仅回忆版；多版冲突 |
| 2026 江苏/山东/河北 | gaokaozhitongche.com 等双域 | verified | 开放题/分歧题标 verified:false |
| 2026 广东/福建/海南 | 21cnjy.com、gaokaozhitongche.com | verified | 图形选项无法文字还原、分歧题已留痕 |

## 2020—2023 年东部省份早年卷（28 份）

| 省份 | 年份 | 结论 | 备注 |
| --- | --- | --- | --- |
| 北京 | 2020—2023 | 全部 verified | 2023 卷面未印分值，不填 score |
| 天津 | 2020—2023 | 全部 verified | 排印讹误按多源更正 |
| 山东 | 2020—2023 | 全部 verified | 2023 答案三组冲突版本逐题留痕 |
| 上海 | 2020—2023 | 全部 **partial** | 官方不公开原题，仅回忆版；冲突题 verified:false |
| 江苏 | 2021—2023 | 全部 verified | 卷头 23×2=46（2022）已按原卷录入 |
| 河北 | 2021—2023 | 全部 verified | 2021/2022 选考二选一，不声明 total_score |
| 广东 | 2021—2023 | 全部 verified | 选考二选一；答案分歧已留痕 |
| 福建 | 2021—2023 | 全部 verified | 图形选项无法文字还原，仅留 A—D 标号 |
| 海南 | 2022—2023 | verified | 2023 第 2 题答案分歧（A vs C）标 verified:false |

## 本批次评分细则结论

东部省份早年卷与 2026 卷均未获得含得分点与分值的官方评分细则，综合题一律 `rubric_status: not_found` + `rubric: null`；仅浙江 2026 两场有二手采分点（逐点带分值，已标注"二手"）。未以参考答案或解析反推评分细则。
