# 2025 云南卷（地理单科）资料归档

## 来源表

| 域名 | URL | 访问日期 | 用途 |
| --- | --- | --- | --- |
| img.gaokaozhitongche.com | https://img.gaokaozhitongche.com/resource/pdf/paper/202509/20250925065655_NJryHB.pdf | 2026-11-29 | 原卷 PDF（15 页，图片版），题干/题号/选项/图（已下载为 `sources/source-gaokaozhitongche.com.pdf`） |
| mp.weixin.qq.com | http://mp.weixin.qq.com/s?__biz=MzYyMzQ3NTY1OA==&mid=2247486168&idx=1&sn=57bfc84bf55bc4d5a05bdeb12dce9ccf | 2026-11-29 | 解析版，参考答案（已存 `sources/mp.weixin.qq.com.txt`） |
| zy.21cnjy.com | https://zy.21cnjy.com/23631383 | 2026-11-29 | 题干与答案复核 |
| mp.weixin.qq.com | http://mp.weixin.qq.com/s?__biz=MzkzMDE3NjU0NA==&mid=2247532204&idx=1&sn=342ccf7823e583e9883005f81d39af3b | 2026-11-29 | 选择题答案速查表复核 |

## 验证结论

- 双域名核验：高考直通车图片版 PDF 与微信解析版、21cnjy 版题干、题号、选项逐题一致，判定 `verification.status: verified`。
- 答案：1D 2C 3B 4B 5A 6A 7C 8C 9C 10B 11D 12A 13C 14C 15D 16B，多源一致；第 6 题个别摘要显示 D，与三源一致的 A 不符，判定为摘要误差。
- 分值：原卷图片版仅标注「非选择题共 52 分」，未标 17/18/19 各题分值，本库不填题级 score，校验器对此给出如实警告。
- 页面图：`pages/page-01.png` ～ `page-15.png`（由图片版 PDF 以 120dpi 生成）。

## 评分细则检索记录（2026-11-30 补检索）

- 微信公众号「经纬之间地理探秘」《2025年云南高考地理真题官方答案及评分细则》（`sources/mp.weixin.qq.com-rubric.txt`）：17(1)、18(2)、18(3)、19(1) 带逐点分值（每点2分/3分），19(3) 带开放题分档表（1-2/3-4/4-6分），共 5 个小问升级 `found`。
- 17(2)、17(3)、18(1)、19(2) 在该来源中仅列要点无逐点分值，维持 `not_found`。
- 来源为二手网络整理，已在 YAML `rubric_source` 标注；未取得考试院官方评分细则原件。
- 注：`meta.total_score` 警告为历史遗留（原卷未标各题分值，score 字段未改动）。

## 版权声明

试题版权归原命题机构所有。本目录仅作个人学习、研究与题库溯源使用，不主张任何版权；如权利人认为不宜收录，请联系移除。
