# 2025 四川卷（地理单科）资料归档

## 来源表

| 域名 | URL | 访问日期 | 用途 |
| --- | --- | --- | --- |
| jhgk.cn | https://www.jhgk.cn/upload/file/20250717/1752738093192036581.pdf | 2026-11-29 | 原卷 PDF，题干/题号/选项/图（已下载为 `sources/source-jhgk.cn.pdf`） |
| app.gaokaozhitongche.com | https://app.gaokaozhitongche.com/newsexam/pc/yw0yPR7g | 2026-11-29 | 官方答案与逐点分值（已存 `sources/app.gaokaozhitongche.com.txt`） |
| wenku.baidu.com | https://wenku.baidu.com/view/bce0546a72fe910ef12d2af90242a8956aecaa20.html | 2026-11-29 | 答案与分值复核 |
| zy.21cnjy.com | https://zy.21cnjy.com/23469752 | 2026-11-29 | 答案复核 |

## 验证结论

- 双域名核验：jhgk.cn 原卷 PDF 与高考直通车网页版题干、题号、选项、分值逐题一致，判定 `verification.status: verified`。
- 答案：1B 2B 3D 4C 5C 6A 7C 8B 9A 10D 11C 12A 13A 14C 15B 16D，多源一致。
- 分值差异：jhgk.cn PDF 第 19 题误标「15 分」，另两来源与小问之和均为 22 分，本库采用 22 分。高考直通车第 19(1)(2) 题个别给分点分值标注有缺漏/错位，已如实保留原文。
- 评分细则：未找到省考试院原件；网络「官方答案」逐点列分值，标 `rubric_status: found` 并注明二手；第 17 题两小问无逐点分值，标 `not_found`。
- 页面图：`pages/page-1.png` ～ `page-6.png`。

## 版权声明

试题版权归原命题机构所有。本目录仅作个人学习、研究与题库溯源使用，不主张任何版权；如权利人认为不宜收录，请联系移除。

## 评分细则检索记录

- 访问日期：2026-11-30
- 检索来源：`app.gaokaozhitongche.com`（高考直通车《2025四川高考（新高考Ⅱ卷）地理真题及参考答案》官方答案）、`jhgk.cn`。
- 逐点核对结论：18(1)(2)(3)、19(1)(2)(3)(4) 官方答案逐点标注分值（如“175-215千米（2分）；偏西风（2分）”），升级 `found`；17(1)、17(2) 官方答案仅为文字要点、未逐点标注分值，按规则维持 `not_found`。
