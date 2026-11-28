# 数据目录

真题数据按 `data/<年份>/<卷别>.yaml` 组织，一份试卷一个文件。

## 命名示例

```
data/
├── 2024/
│   ├── 全国甲卷.yaml
│   ├── 新课标卷.yaml
│   └── 北京卷.yaml
├── 2023/
│   ├── 全国甲卷.yaml
│   └── 全国乙卷.yaml
└── 2019/
    └── 全国一卷.yaml
```

## 录入前必读

1. 复制 [templates/paper.yaml](../templates/paper.yaml) 作为起点。
2. 字段含义见 [docs/DATA_SPEC.md](../docs/DATA_SPEC.md)。
3. 来源与评分细则要求见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
4. 录入后运行：

```bash
python3 scripts/validate.py
python3 scripts/build_index.py
```

## 三种不容妥协的情况

- 题干、答案没核实 → 不要写进去。
- 评分细则找不到 → `rubric_status: not_found` 且 `rubric: null`。
- 还没开始查 → `rubric_status: pending` 且 `rubric: null`。

校验脚本会拦截「状态说没找到、却填了细则」的文件。
