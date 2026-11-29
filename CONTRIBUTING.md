# 贡献指南

感谢参与整理。本项目唯一的硬要求是：**所有内容必须可溯源，找不到就不写**。

## 1. 可以贡献什么

- 新试卷录入（题干、选项、参考答案、解析、评分细则）
- 补全已有试卷缺失的题目或小问
- 为标为 `pending` / `not_found` 的题目补充经核实的评分细则
- 修正错别字、格式、错误年份或卷别
- 改进脚本、文档、模板

## 2. 来源要求

按可信度从高到低：

1. 命题机构官方发布：教育部教育考试院、各省（区、市）教育考试院/招生考试院官网。
2. 官方出版的试题分析、考试说明、评分细则汇编。
3. 权威出版社的真题汇编（注明书名、版次、页码）。
4. 教育类权威媒体/平台的公开真题（仅在前述来源不可得时使用，且必须标注为二手）。

**禁止事项：**

- 凭记忆补全题干或答案；
- 用 AI 生成、改写、概括的内容充当真题或评分细则；
- 把模拟题、押题卷、教辅自编题标记为真题；
- 把「解析」「答案要点」当作「评分细则」；
- 把未核实的网络版本直接标 `verified: true`。

## 2.1 双源验证与原始文件归档

判定一份试卷为真，必须满足：**两个不同注册域名的来源，同名试卷的题干、题号、选项、分值逐题一致**。操作步骤：

1. 选定两个可公开访问的来源（域名不同，如 gk100.com 与 book118.com）；
2. 下载原始 PDF，或保存图片版页面；
3. 逐题对照题干、题号、选项、分值，记录差异；
4. 在数据文件的 `verification` 块中登记来源、结论与冲突；
5. 在 `papers/<年份>/<卷别>/` 下归档原始文件与页面图，并写 README 说明来源；
6. 仅一个来源、或关键字段不一致时，`verification.status` 只能填 `partial`。

答案与评分细则的处理规则见 [docs/VERIFICATION.md](docs/VERIFICATION.md)。

## 3. 录入流程

```bash
# 1. Fork 并克隆
git clone https://github.com/<你的用户名>/gaokao-geography.git
cd gaokao-geography
python3 -m pip install pyyaml

# 2. 新建分支
git checkout -b data/2024-浙江卷6月

# 3. 先看看还缺哪些卷（按优先级排序）
python3 scripts/coverage.py --missing | sort -k4,4 | head

# 4. 归档证据：每份试卷至少两个不同域名
python3 scripts/fetch_source.py 2024 "浙江卷（6月）" <URL1> \
    --title "页面标题" --domain gaokzx.com --used-for 题干
python3 scripts/fetch_source.py 2024 "浙江卷（6月）" <URL2> \
    --title "页面标题" --domain zizzs.com --used-for 答案

# 5. 复制模板并填写
mkdir -p data/2024
cp templates/paper.yaml "data/2024/浙江卷（6月）.yaml"

# 6. 本地校验（必须 0 错误）
python3 scripts/validate.py

# 7. 更新索引与覆盖率
python3 scripts/build_index.py
python3 scripts/coverage.py

# 8. 补写 papers/<年份>/<卷别>/README.md（来源表、比对结论、版权说明）

# 9. 提交
git add data/2024 "papers/2024/浙江卷（6月）" INDEX.md docs/COVERAGE.md
git commit -m "data(2024): 新增浙江卷（6月）地理（双源验证，含采分点）"
git push origin data/2024-浙江卷6月
```

然后在 GitHub 发起 Pull Request，说明使用的来源与核对范围。

## 4. 评分细则的特别规定

- 每道小题都必须有 `rubric_status`，取值含义见 [docs/DATA_SPEC.md](docs/DATA_SPEC.md#5-rubric_status-状态机)。
- 找到了：`rubric_status: found`，`rubric` 填原文，`rubric_source` 填出处（官方名称 + 页码/链接）。允许多行，保留原始分值标注，例如：

  ```yaml
  rubric: |
    ① 地处……（2 分）
    ② 交通便利……（2 分）
    ③ 市场广阔……（2 分）
    答出任意三点得 6 分，其他合理答案酌情给分。
  rubric_source: 教育部教育考试院《2024年高考地理试题分析》第 XX 页
  rubric_status: found
  ```

- 找不到：`rubric_status: not_found`，`rubric: null`。**不要**用解析替代。
- 还没查：`rubric_status: pending`，`rubric: null`。
- 选择题等本身无细则：`rubric_status: not_applicable`。

## 5. 命名与字段

- 路径：`data/<年份>/<卷别>.yaml`，卷别用简称（全国甲卷、新课标卷、北京卷……）。
- 全国卷多省共用只存一份，`meta.province` 列出省份。
- 字段定义见 [docs/DATA_SPEC.md](docs/DATA_SPEC.md)。
- 结构示例见 [examples/sample-paper.yaml](examples/sample-paper.yaml)（占位内容，非真题）。

## 6. 提交信息

格式：`data(<年份>): <动作>`

示例：
- `data(2023): 新增新课标卷地理完整题目与答案`
- `data(2019): 补充全国Ⅰ卷 36 题评分细则（来源：教育考试院试题分析）`
- `data(2021): 修正北京卷 12 题选项错字`

## 7. PR 自查清单

- [ ] `python3 scripts/validate.py` 无错误
- [ ] `python3 scripts/build_index.py` 已执行，`INDEX.md` 已更新
- [ ] `python3 scripts/coverage.py` 已执行，`docs/COVERAGE.md` 已更新
- [ ] 有两个不同域名的来源，且已登记在 `verification.sources`
- [ ] 原始 PDF / 页面图已归档到 `papers/<年份>/<卷别>/`，附来源 README
- [ ] 每道小题都有 `rubric_status`
- [ ] `found` 的细则均为原文，且 `rubric_source` 可核查
- [ ] 未编造任何题干、答案、解析或细则
- [ ] 已在 PR 描述中说明来源

## 8. 版权

贡献即表示你确认所提交内容来自合法公开渠道，并同意在权利人提出异议时删除相关内容。详见 README 的免责声明。
