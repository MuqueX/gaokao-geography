# 中国高考地理真题与评分细则库

系统整理 1977 年恢复高考以来，全国卷及各省市自主命题卷的**地理试题、参考答案、解析**，以及最重要的——**官方评分细则（给分点与分值分配）**。

> **当前状态：规范与工具已就绪，真题内容待按来源逐份录入。**
> 本仓库坚持一条底线：**宁可缺失，不可编造**。任何无法从权威来源核实的题干、答案、评分细则，都不会被写入数据文件。

## 为什么仓库里暂时没有题目

高考真题与评分细则受著作权保护，且网络流传版本错漏较多。凭记忆或由模型“补全”的题目看似完整，实则错误率极高，对备考者有害。因此本项目采用**结构化录入 + 强制溯源 + 自动校验**的方式：先把规范、模板、校验与 CI 搭好，再由贡献者对照官方来源逐份录入，每条数据都能追溯到出处。

## 核心原则

1. **真实性优先**：题干、答案、解析必须来自可核实的公开来源，`verified` 字段标记是否已逐字核对。
2. **评分细则可溯源**：`rubric_status: found` 时，必须同时填写细则原文与来源；找不到就写 `not_found`，尚未检索就写 `pending`，**绝不允许填写推测内容**。
3. **状态显式化**：每道小题都必须标注评分细则状态，缺失是公开可见的，而不是被悄悄略过。
4. **版权合规**：仅用于教学研究，注明来源；权利人提出异议即删除相关文件。

## 目录结构

```
.
├── data/                     # 真题数据，按 年份/卷别 组织
│   └── README.md             # 数据目录说明
├── templates/paper.yaml      # 录入模板（复制后填写）
├── examples/sample-paper.yaml# 结构示例（占位内容，非真题）
├── docs/
│   ├── DATA_SPEC.md          # 字段规范与状态机
│   └── SCOPE.md              # 采集范围与优先级
├── scripts/
│   ├── validate.py           # 数据校验（核心：禁止编造）
│   └── build_index.py        # 生成 INDEX.md 收录索引
├── .github/workflows/        # CI：每次提交自动校验
├── INDEX.md                  # 自动生成的收录总览
├── CONTRIBUTING.md           # 贡献指南
└── LICENSE                   # 代码部分 MIT
```

## 快速开始

```bash
git clone https://github.com/MuqueX/gaokao-geography.git
cd gaokao-geography
python3 -m pip install pyyaml

# 新建一份试卷
mkdir -p data/2024
cp templates/paper.yaml data/2024/全国甲卷.yaml
# 按 docs/DATA_SPEC.md 填写，务必注明来源

# 校验 + 更新索引
python3 scripts/validate.py
python3 scripts/build_index.py
```

## 收录进度

实时进度见 [INDEX.md](INDEX.md)，包含试卷数、题目数、评分细则收录率、核验率与分地区覆盖情况。该文件由脚本生成，请勿手动修改。

## 如何贡献

请阅读 [CONTRIBUTING.md](CONTRIBUTING.md)。简要流程：Fork → 新建分支 → 复制模板录入 → 本地跑校验 → 提交 PR。每份试卷至少需要一位贡献者对照权威来源核对。

## 数据规范

完整字段说明、`rubric_status` 状态机与正反例见 [docs/DATA_SPEC.md](docs/DATA_SPEC.md)；采集范围与优先级见 [docs/SCOPE.md](docs/SCOPE.md)。

## 免责声明与版权

- 试题、参考答案、评分细则的著作权归各命题机构、教育考试院及出版单位所有。本仓库仅出于教学研究目的进行整理，并尽力标注来源，不主张对上述内容享有权利。
- 如权利人认为收录内容侵犯其权益，请发起 Issue，我们会在核实后立即删除。
- 仓库中的脚本、模板与文档（不含试题内容）采用 [MIT 许可证](LICENSE)。
