# rubric-su 评分细则深挖报告

任务范围：江苏卷/江苏文综卷、上海卷、福建卷/福建文综卷、广东卷/广东文综卷、海南卷中 `rubric_status: not_found` 的综合题小问。
执行协议：`docs/COLLECTION_PLAN.md` 第3节 + `docs/DATA_SPEC.md` 第5节状态机。
判定铁律：仅当来源逐点给出分值（如「①…（2分）」「任答两点，每点2分」）才标 `found`；只有参考答案/解析/评析一律不动；绝不由解析反推。上海卷仅在找到明确逐点分值原文时才改。
合计：**7 份卷、64 个小问/题标为 found**；其余保持 `not_found`。全部改动文件 `validate.py` 0 错误 0 警告。未 commit，未改 docs/、INDEX.md、plan/，未碰其他省份卷，未改题目/答案/score 字段。

## 一、找到的（年份卷别 / 题号 / 来源域名）

| 年份卷别 | 题号 | 来源域名 | 来源性质 |
| --- | --- | --- | --- |
| 2021 江苏卷 | 23(1)(2)(3)、24(1)(2)、25(1)(2)(3) 共8问 | mp.weixin.qq.com（强说地理教研号），163.com（谭老师地理大课堂）互证 | 二手：逐点评分细则（含「1点2分」「任答三点6分」） |
| 2023 江苏卷 | 23(1)(2)(3)、24(1)(2)(3)、25(1)(2)(3) 共9问 | cdn.zizzs.com（自主选拔在线） | 二手转载《江苏省2023年…参考答案和评分标准》PDF，图片版逐字转录 |
| 2024 江苏卷 | 23(1)(2)(3)(4)、24(1)(2)(3)(4)、25(1)(2)(3)(4) 共12问 | mp.weixin.qq.com（地理小境；MM的地理） | 二手：「阅卷标准」「得分标准」含逐点分值及核心得分点 |
| 2023 福建卷 | 17（整体）、18(1)(2)(3)(4)、19(1)(2)(3) 共8项 | jczhijia.com（教程之家），renrendoc.com《含官方答案及阅卷标准》互证 | 二手：逐点分值+评分标准/评分细则 |
| 2017 上海卷 | 21—32 共12问 | book118.com（原创力文档）、wenku.baidu.com | 二手转载《答案要点及评分标准》，题号分值与本卷逐项一致 |
| 2018 上海卷 | 21—32 共12问 | pptku.net | 二手：参考答案逐点标分（「（2分）」「每点2分」） |
| 2020 上海卷 | 23、25、26 共3问 | sina.com.cn（新浪博客）、wenku.baidu.com 互证 | 二手：仅这3问有明确逐点分值；22/24/27—32仅给要点或总分，保持 not_found |

归档位置：`papers/<年>/<卷别>/sources/`，每个新增 `.txt` 首行写 URL + 访问日期；`SOURCES.md` 已补登记。

分值冲突留痕（按边界未改 score）：
- 2023 江苏 25(1)(2)：来源 4/8 分，本文件 6/6 分（总分均 20）。
- 2023 福建 19(2)：来源 6 分，本文件按官方小问标题 4 分。
- 2017 上海 30：来源标题 4 分但点值合计 6 分，本文件按原卷 6 分。
- 2018 上海 31：来源仅列 3 点共 6 分，低于题干 8 分，本文件按原卷 8 分。

## 二、无果的（年份卷别 / 检索站点）

| 年份卷别 | 检索站点 | 结论 |
| --- | --- | --- |
| 2022 江苏卷 | jszs.com、gaokao.eol.cn、51jiaoxi.com、gaokaozhitongche.com | 仅参考答案（含小问分值），无逐点给分 |
| 2025 江苏卷 | gaokaozhitongche.com、woaigaokao.com、21cnjy.com、mp.weixin.qq.com、eol.cn | 仅参考答案/解析 |
| 2026 江苏卷 | gaokaozhitongche.com、eol.cn | 仅参考答案 |
| 2015—2019 江苏文综卷 | ytowin.com、21cnjy.com、gtimg.com、edu.people.com.cn、51test.net、diyifanwen.net | 仅答案要点与「任答N点」，无逐点分值 |
| 2015 上海卷 | examcoo.com、wenku.baidu.com、renrendoc.com、21cnjy.com | 有逐点分值线索（31—34），但18小问未逐题核验完毕，按边界保持原样 |
| 2016 上海卷 | docin.com、wenku.baidu.com | 找到的等级考评分标准题号21—30，与本卷31—51不匹配，无果 |
| 上海卷 2019/2021/2022/2023/2024/2025/2026 | 本轮未获得明确逐点分值原文 | 回忆版/选择题式小问，一律不动 |
| 2021 福建卷 | pptku.net、renrendoc.com、kimooc.com、yeyulingfeng.com | 仅参考答案与解析 |
| 2022 福建卷 | zizzs.com、gaokaozhitongche.com、e-chinaedu.cn、kimooc.com | 仅参考答案与小问分值，无逐点给分 |
| 2024 福建卷 | renrendoc.com、wenku.baidu.com、21cnjy.com、cdn.gaokzx.com | 真题仅参考答案；评分标准文档均为模拟卷，不适用 |
| 2025 福建卷 | gaokaozhitongche.com、static-gkcx.gaokao.cn、21cnjy.com、sjds.net | 仅参考答案与解析 |
| 2026 福建卷 | gaokaozhitongche.com、eol.cn | 仅参考答案 |
| 2015 福建文综卷 | 本轮未获得含逐点分值的真题评分细则原文 | 保持原样 |
| 2021—2026 广东卷（重点核 2024） | 21cnjy.com、static-gkcx.gaokao.cn、app.gaokaozhitongche.com、mp.weixin.qq.com（中学地理教学参考）、eol.cn | 仅参考答案/教学评析；评析中的分值非逐点细则 |
| 2015 广东文综卷 | 本轮未获得含逐点分值的真题评分细则原文 | 保持原样 |
| 2022—2026 海南卷 | 21cnjy.com、985ks.com、renrendoc.com、static-gkcx.gaokao.cn、gaokaozhitongche.com、mayiwenku.com | 仅参考答案与小问分值，无逐点给分 |

## 三、校验

```
python3 scripts/validate.py data/2017/上海卷.yaml data/2018/上海卷.yaml \
  data/2020/上海卷.yaml data/2021/江苏卷.yaml data/2023/江苏卷.yaml \
  data/2024/江苏卷.yaml data/2023/福建卷.yaml
→ 7 个文件，215 道题，0 个错误，0 个警告
```
