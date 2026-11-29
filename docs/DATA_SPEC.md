# 数据规范

本项目所有真题数据均为 `data/<年份>/<卷别>.yaml`。本文件定义字段含义、取值约束与评分细则状态机。**规范由 `scripts/validate.py` 强制执行**，不合规的提交无法通过 CI。

## 1. 文件与命名

| 项目 | 规则 |
| --- | --- |
| 路径 | `data/<四位年份>/<卷别>.yaml` |
| 年份 | 与 `meta.year` 一致 |
| 卷别 | 使用通行简称，如 `全国甲卷`、`全国乙卷`、`新课标卷`、`北京卷`、`江苏卷` |
| 场次 | 同一年有多场考试时必须加场次后缀，如 `浙江卷（1月）`、`浙江卷（6月）` |
| 编码 | UTF-8，换行 LF |
| 一文件一试卷 | 一份试卷一个文件，不合并多份试卷 |

全国卷被多个省份共用时，**只存一份**，用 `meta.province` 列出使用省份，避免重复。

省级地理单科卷**不因“都叫 XX 卷”而合并**：北京、天津、上海、江苏、浙江、山东、海南等省的卷子
逐年独立命题，每一年、每一场次都是一个文件。浙江一年两场，必须拆成 `浙江卷（1月）` 与
`浙江卷（6月）`，否则题号与分值会互相覆盖。详见 [ZHEJIANG.md](ZHEJIANG.md)。

## 2. 顶层结构

```yaml
meta:          # 试卷元信息
verification:  # 双源验证记录（必填，见 3.1）
sections:      # 题型分区（选择题、综合题等）
```

## 3. meta 字段

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `year` | 整数 | 是 | 年份，1977 至今 |
| `paper` | 字符串 | 是 | 卷别名称 |
| `region` | 字符串 | 是 | `全国` 或具体省区市，如 `江苏` |
| `province` | 列表 | 否 | 共用该卷的省份清单 |
| `subject` | 字符串 | 是 | 固定为 `地理` |
| `exam_type` | 字符串 | 是 | `普通高考` / `新高考` / `学业水平考试` |
| `total_score` | 数字 | 否 | 官方满分；填写后校验各题分值合计 |
| `source.name` | 字符串 | 是 | 来源名称，如 `教育部教育考试院` |
| `source.url` | 字符串 | 是（可为空串） | 可公开访问的来源链接 |
| `source.accessed` | 日期 | 是 | 核对该来源的日期 |
| `completeness` | 枚举 | 是 | `full`：题目与答案解析已收全；`partial`：仍在补充 |
| `notes` | 字符串 | 否 | 缺漏说明、版本差异、二手来源说明等 |

## 3.1 根级 verification 验证块

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `method` | 字符串 | 是 | 目前固定为 `dual_domain` |
| `status` | 枚举 | 是 | `verified`（双源逐题一致）/ `partial`（部分一致）/ `unverified` |
| `checked_at` | 日期 | 是 | 完成比对的时间 |
| `rule` | 字符串 | 是 | 本次采用的判定规则 |
| `sources` | 列表 | 是 | 至少两个来源；`status: verified` 时域名必须不同 |
| `sources[].domain` | 字符串 | 是 | 注册域名，如 `gk100.com` |
| `sources[].title` | 字符串 | 是 | 来源页面标题原文 |
| `sources[].url` | 字符串 | 是 | http(s) 链接 |
| `sources[].format` | 字符串 | 否 | `PDF` / `图片版` / `网页预览` |
| `sources[].used_for` | 字符串 | 否 | 用于核对题干、答案或图 |
| `question_text` | 字符串 | 建议 | 题干比对结论 |
| `answer_key` | 字符串 | 建议 | 答案比对结论 |
| `discrepancies` | 多行文本 | 否 | 冲突与错误版本的完整记录 |
| `rubric_note` | 多行文本 | 否 | 评分细则检索范围与结论 |

> `status: verified` 时，校验脚本要求 `sources` 中至少有两个**不同注册域名**；否则报错。
> 详细标准见 [VERIFICATION.md](VERIFICATION.md)。

## 4. 题目字段

`sections[].questions[]` 为题目列表；综合题可在 `sub_questions` 中嵌套小问，小问字段与题目相同。
`section` 还可包含 `note`（题型与分值说明）与 `materials`（多题共用材料字典，键名自定）。

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | 字符串 | 是 | 题号，如 `1`、`36`、`36(1)`；同一试卷内唯一 |
| `type` | 字符串 | 是 | `单项选择题`、`综合题`、`简答题` 等 |
| `score` | 数字 | 否 | 该题分值 |
| `stem` | 多行文本 | 是 | 题干与材料原文（设问部分） |
| `material` | 多行文本 | 否 | 本题专属材料；多题共用材料见 `materials` + `material_ref` |
| `material_ref` | 字符串 | 否 | 引用 `sections[].materials` 中的材料键 |
| `figures` | 列表 | 否 | 图片引用，元素含 `id` / `image` / `note`，`image` 为仓库内相对路径 |
| `note` | 字符串 | 否 | 题目校对说明（如原卷排版问题） |
| `answer_note` | 字符串 | 否 | 答案来源、示例性质或分歧说明 |
| `rubric_note` | 字符串 | 否 | 评分细则检索说明（`not_found` 时强烈建议填写） |
| `options` | 列表 | 否 | 选择题选项 |
| `answer` | 字符串/多行文本 | 是 | 参考答案原文 |
| `analysis` | 多行文本 | 否 | 解析原文（须注明来源，不得自撰后冒充官方） |
| `rubric` | 多行文本或 `null` | 是 | 评分细则原文；未找到必须为 `null` |
| `rubric_source` | 字符串或 `null` | 视状态 | 细则来源；`found` 时必填 |
| `rubric_status` | 枚举 | 是 | 见下节 |
| `verified` | 布尔 | 否 | 是否已对照权威来源逐字核对，默认 `false` |
| `sub_questions` | 列表 | 否 | 小问列表 |

## 5. rubric_status 状态机

| 状态 | 含义 | rubric | rubric_source | 适用题型 |
| --- | --- | --- | --- | --- |
| `found` | 已找到评分细则原文 | 必填原文 | 必填来源 | 所有题型 |
| `not_found` | 已检索但确实找不到 | 必须 `null` | 建议 `null` | 所有题型 |
| `pending` | 尚未检索 | 必须 `null` | 必须 `null` | 所有题型 |
| `not_applicable` | 该题不存在评分细则 | 必须 `null` | 必须 `null` | 仅非综合类（如选择题） |

**硬性规则：**

1. 综合类题目（`type` 含「综合 / 非选择 / 材料 / 论述 / 简答 / 分析」）禁止使用 `not_applicable`，必须明确是 `found`、`not_found` 还是 `pending`。
2. `rubric_status != found` 时填写了 `rubric` 文本，校验直接报错——这是为了防止把「解析」或推测当成细则。
3. `found` 的细则必须是**原文或原文摘录**，允许省略与给分点无关的说明，但不得改写、不得概括后冒充官方细则。若来源为二手（教辅、网站整理），在 `rubric_source` 中注明「二手：来源名」，并在 `meta.notes` 说明。
   * 二手来源只有在**逐点给出分值**（如「①…（2 分）」）时才可 `found`；只列要点、不列分值的，按 `not_found` 处理。
   * 不得由解析反推细则：解析说明“为什么选 B”，不等于“答出某点给几分”。
4. `verified: true` 表示题干、答案、细则均已逐字核对；此时必须有非空 `source.url`（或 `notes` 中给出可核查出处）。

## 6. 正例

```yaml
meta:
  year: 2024
  paper: 全国甲卷
  region: 全国
  subject: 地理
  exam_type: 普通高考
  source:
    name: 教育部教育考试院
    url: https://www.neea.edu.cn/
    accessed: 2026-11-28
  completeness: partial
  notes: 示例片段

sections:
  - name: 选择题
    questions:
      - id: "1"
        type: 单项选择题
        score: 4
        stem: |
          （题干原文）
        options: ["A. …", "B. …", "C. …", "D. …"]
        answer: B
        analysis: |
          （来源可查证的解析）
        rubric: null
        rubric_source: null
        rubric_status: not_applicable
        verified: true

  - name: 综合题
    questions:
      - id: "36"
        type: 综合题
        score: 24
        stem: |
          （题干与材料原文）
        sub_questions:
          - id: "36(1)"
            type: 简答题
            score: 6
            stem: |
              （小问题干）
            answer: |
              （参考答案）
            analysis: |
              （解析）
            rubric: null
            rubric_source: null
            rubric_status: not_found   # 已检索但未找到官方细则，禁止自行编写
            verified: false
```

## 7. 反例（会被校验拦截）

```yaml
# ❌ 未找到细则却填写了内容
rubric: "答出气候因素得 2 分，地形因素得 2 分"
rubric_status: not_found

# ❌ 综合题标注为不适用
type: 综合题
rubric_status: not_applicable

# ❌ 用解析冒充评分细则
rubric: "（一段分析性文字，没有给分点与分值）"
rubric_status: found
rubric_source: null
```

## 8. 校验与索引

```bash
python3 scripts/validate.py            # 校验 data/ 全部文件
python3 scripts/validate.py data/2024  # 校验指定目录
python3 scripts/build_index.py         # 生成 INDEX.md
python3 scripts/build_index.py --check # CI：检查索引是否为最新
```
