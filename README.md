# 中国高考地理真题与评分细则库

系统整理 1977 年恢复高考以来，全国卷及各省市自主命题卷的**地理试题、参考答案、解析**，以及最重要的——**官方评分细则（给分点与分值分配）**。

> **当前状态：已收录 67 份试卷，共 1804 道题（含小问）；其中 62 份通过双域名验证。**
> 覆盖范围：全国甲卷 1 份；浙江 2020—2025 全部 1 月/6 月场次；北京、天津、上海、江苏、山东、河北、广东、福建、海南等东部省市近年地理单科卷；湖北、湖南、安徽、江西、河南、山西中部六省卷；东北三省辽宁 2021—2026、吉林/黑龙江 2024—2026 共 12 份（全部双域名交叉验证）。
> 2024 起东三省（2025/2026 含内蒙古）地理为共用卷，清单按省分列、各卷 notes 已注明。
> 部分试卷收录了逐点标注分值的采分点（二手来源，已注明，如 2024 浙江卷 6 月、2023 辽宁卷、2026 吉林/黑龙江卷等）；评分细则找不到一律 `not_found`。
> 本仓库坚持一条底线：**宁可缺失，不可编造**。任何无法从权威来源核实的题干、答案、评分细则，都不会被写入数据文件。

## 为什么“补全所有高考卷”不是一个文件能解决的事

2017 年新高考之后，**地理不再有全国统一卷**：语数外由教育部命题，地理作为“学业水平选择性考试”由各省单独命题。于是每年产生的不是 3 份全国卷，而是 3 份全国文综卷 **加上** 20～30 份省级地理卷；浙江还一年两场（1 月首考、6 月高考）。

| 形态 | 说明 | 举例 |
| --- | --- | --- |
| 地理单科卷 | 地理独立成卷 | 上海卷（2016 年前）、浙江卷（1 月/6 月） |
| 文综卷（含地理） | 政史地合卷，地理占 100 分 | 全国甲卷、北京文综卷 |
| 选择性考试卷 | 新高考“7 选 3”中的地理单科卷 | 广东卷、山东卷、江苏卷 |

因此本库按**“年份 × 卷别 × 场次”**建清单：`plan/papers.csv` 是应收清单，`data/` 是实收数据，`docs/COVERAGE.md` 是两者的差集。多少份、缺哪些、下一批做什么，一目了然。

## 如何保证真实性：双域名交叉验证

1. 同一份试卷至少从**两个不同注册域名**获取（如 `cdn.gaokzx.com` 与 `app.gaokaozhitongche.com`）；
2. 逐题比对题干、题号、选项、分值，全部一致才判定试卷为真；
3. 答案另行多源比对，冲突时记录在案，不擅自取舍；
4. 每份试卷的原始 PDF、页面图与比对结论一并归档，见 [papers/](papers/) 与 [docs/VERIFICATION.md](docs/VERIFICATION.md)；
5. 评分细则找不到就标 `not_found`，**禁止用解析冒充细则**，校验脚本会直接拦截。

示例：[2024 浙江卷（6 月）验证记录](docs/VERIFICATION.md#2024-年-6-月-浙江卷)。

## 核心原则

1. **真实性优先**：题干、答案、解析必须来自可核实的公开来源，`verified` 字段标记是否已逐字核对。
2. **评分细则可溯源**：`rubric_status: found` 时，必须同时填写细则原文与来源；找不到就写 `not_found`，尚未检索就写 `pending`，**绝不允许填写推测内容**。
3. **状态显式化**：每道小题都必须标注评分细则状态，缺失是公开可见的，而不是被悄悄略过。
4. **版权合规**：仅用于教学研究，注明来源；权利人提出异议即删除相关文件。

## 目录结构

```
.
├── data/                     # 真题数据，按 年份/卷别 组织
│   └── <年份>/<卷别>.yaml
├── papers/                   # 原始 PDF、页面图与来源说明
│   └── <年份>/<卷别>/sources、pages、README.md
├── plan/papers.csv           # 应收清单（年份 × 卷别 × 场次）
├── templates/paper.yaml      # 录入模板（复制后填写）
├── examples/sample-paper.yaml# 结构示例（占位内容，非真题）
├── docs/
│   ├── DATA_SPEC.md          # 字段规范与状态机
│   ├── VERIFICATION.md       # 双源验证标准与已完成记录
│   ├── SCOPE.md              # 采集范围、卷别形态与改革批次
│   ├── COLLECTION_PLAN.md    # 采集队列与细则检索协议
│   ├── ZHEJIANG.md           # 浙江卷的场次、命名与分值结构
│   └── COVERAGE.md           # 覆盖率（自动生成）
├── scripts/
│   ├── validate.py           # 数据校验（核心：禁止编造）
│   ├── build_index.py        # 生成 INDEX.md
│   ├── coverage.py           # 对照 plan/ 生成 COVERAGE.md
│   └── fetch_source.py       # 下载并归档来源证据
├── .github/workflows/        # CI：校验 + 索引 + 覆盖率一致性
├── INDEX.md                  # 自动生成的收录总览
├── CONTRIBUTING.md           # 贡献指南
└── LICENSE                   # 代码部分 MIT
```

## 快速开始

```bash
git clone https://github.com/MuqueX/gaokao-geography.git
cd gaokao-geography
python3 -m pip install pyyaml

# 看还缺哪些卷（按优先级排序）
python3 scripts/coverage.py --missing

# 归档证据：一份试卷至少两个不同域名
python3 scripts/fetch_source.py 2024 "浙江卷（6月）" <URL> --title "标题" --domain gaokzx.com

# 新建一份试卷
cp templates/paper.yaml "data/2024/浙江卷（6月）.yaml"

# 校验 + 索引 + 覆盖率
python3 scripts/validate.py
python3 scripts/build_index.py
python3 scripts/coverage.py
```

## 收录进度

实时进度见 [INDEX.md](INDEX.md) 与 [COVERAGE.md](docs/COVERAGE.md)。INDEX 由脚本生成，请勿手动修改。

| 年份 | 卷别 | 题目数 | 双源验证 | 评分细则 | 说明 |
| --- | --- | --- | --- | --- | --- |
| 2026 | 辽宁卷 | 25 | verified | 9 小问 not_found | 黑吉辽蒙共用卷；考生回忆版，部分小问分值来源标错未填，partial |
| 2026 | 吉林卷 | 25 | verified | 9 小问 found（二手） | 黑吉辽蒙共用卷；答案为网络收集版 |
| 2026 | 黑龙江卷 | 25 | verified | 9 小问 found（二手） | 黑吉辽蒙共用卷；答案为回忆版 |
| 2025 | 浙江卷（6 月） | 35 | verified | 全部 not_found | 卷面未标非选择题分值，故不填 score |
| 2025 | 辽宁卷 | 25 | verified | 9 小问 not_found | 黑吉辽蒙共用卷；答案网络整理版 |
| 2025 | 吉林卷 | 25 | verified | 9 小问 not_found | 黑吉辽蒙共用卷 |
| 2025 | 黑龙江卷 | 25 | verified | 9 小问 not_found | 黑吉辽蒙共用卷 |
| 2024 | 浙江卷（6 月） | 35 | verified | 10 个小问 found（二手采分点） | 含逐点分值的卷 |
| 2024 | 全国甲卷（文综地理） | 35 | verified | 全部 not_found | 题干双源，答案多源 |
| 2024 | 辽宁卷 | 25 | verified | 9 小问 not_found | 黑吉辽共用卷 |
| 2024 | 吉林卷 | 25 | verified | 9 小问 not_found | 黑吉辽共用卷 |
| 2024 | 黑龙江卷 | 25 | verified | 9 小问 not_found | 黑吉辽共用卷 |
| 2023 | 辽宁卷 | 25 | verified | 9 小问 found（二手评分参考） | 含官方评分参考转录 |
| 2022 | 浙江卷（6 月） | 37 | verified | 全部 not_found | 答案单源，已在 discrepancies 说明 |
| 2022 | 辽宁卷 | 25 | verified | 9 小问 not_found | gaokao.eol.cn 原卷 PDF 双源 |
| 2021 | 浙江卷（6 月） | 37 | partial | 全部 not_found | 单源全文，第二源待补 |
| 2021 | 辽宁卷 | 24 | verified | 8 小问 not_found | 辽宁首次新高考 |
| 2025 | 浙江卷（1 月） | 35 | verified | 10 个小问 found（二手采分点） | — |
| 2024 | 浙江卷（1 月） | 35 | verified | 7 个小问 found（二手采分点） | 3 小问仅给总分，按 not_found 处理 |
| 2023 | 浙江卷（6 月） | 35 | verified | 全部 not_found | 卷头确认自主命题，非新课标卷 |
| 2023 | 浙江卷（1 月） | 35 | verified | 10 个小问 found（二手采分点） | — |
| 2022 | 浙江卷（1 月） | 29 | verified | 全部 not_found | 三源题干/答案一致 |
| 2021 | 浙江卷（1 月） | 29 | verified | 全部 not_found | 第 5/25 题答案分歧已记录 |
| 2020 | 浙江卷（1 月） | 35 | verified | 全部 not_found | — |
| 2020 | 浙江卷（6 月） | 37 | verified | 全部 not_found | 卷头为 7 月（疫情延期），命名沿用 6 月 |
| 2024—2025 | 北京/天津/上海/江苏/山东/河北/广东/福建/海南卷 | 见 INDEX | 多数 verified | 全部 not_found | 上海卷因官方不公开原题、仅回忆版，标 partial |

## 如何贡献

请阅读 [CONTRIBUTING.md](CONTRIBUTING.md)。简要流程：Fork → 新建分支 → 用 `fetch_source.py` 归档来源 → 复制模板录入 → 本地跑 `validate.py` 与 `coverage.py` → 提交 PR。每份试卷至少需要一位贡献者对照权威来源核对。

## 数据规范

完整字段说明、`rubric_status` 状态机与正反例见 [docs/DATA_SPEC.md](docs/DATA_SPEC.md)；采集范围与优先级见 [docs/SCOPE.md](docs/SCOPE.md)；浙江卷的场次与命名见 [docs/ZHEJIANG.md](docs/ZHEJIANG.md)。

## 免责声明与版权

- 试题、参考答案、评分细则的著作权归各命题机构、教育考试院及出版单位所有。本仓库仅出于教学研究目的进行整理，并尽力标注来源，不主张对上述内容享有权利。
- 如权利人认为收录内容侵犯其权益，请发起 Issue，我们会在核实后立即删除。
- 仓库中的脚本、模板与文档（不含试题内容）采用 [MIT 许可证](LICENSE)。
