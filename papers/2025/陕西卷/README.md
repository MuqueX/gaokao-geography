# 2025 陕西卷（地理，陕晋青宁共用卷）采集记录

## 来源表

| 域名 | URL | 访问日期 | 用途 |
| --- | --- | --- | --- |
| 985ks.com | http://www.985ks.com/show/191895.html | 2026-11-29 | 原卷题干、选项、材料与参考答案（primary） |
| 51jiaoxi.com | https://www.51jiaoxi.com/doc-17186805.html | 2026-11-29 | 第二域名，教习网原卷版逐题核对 |
| woaigaokao.com | https://www.woaigaokao.com/dili/1097.html | 2026-11-29 | 第三来源，佐证试卷存在性与四省共用 |

## 验证结论

- 双域名（985ks.com 与 51jiaoxi.com）题干、题号、选项、答案逐题一致，判定试卷真实，`verification.status: verified`。
- 答案键：1.C 2.B 3.D 4.B 5.A 6.C 7.A 8.C 9.B 10.B 11.D 12.C 13.D 14.A 15.A。
- 题型结构：选择题15题×3分=45分；非选择题16～19题共55分（满分100分，考试时间75分钟）。各小问分值未在来源中载明，YAML 中留空。
- 该卷为陕西、山西、宁夏、青海四省共用卷，本库按陕西卷单列，并在 meta.province 列出四省。
- 评分细则：检索上述来源及渭南教育网试题分析，未找到含得分点与分值的官方评分细则原文，综合题一律 `not_found` + `rubric: null`。

## 文件说明

- `sources/985ks.com.txt`、`sources/51jiaoxi.com.txt`、`sources/woaigaokao.com.txt`：网页文本（首行 URL）。
- `pages/`：页面图目录（原卷来自网页，未嵌入 PDF，YAML 中未引用 figures）。

## 版权声明

原始试题与答案版权归原命题机构及发布网站所有，本仓库仅作个人学习、研究与备考用途收录，不作为商业用途。如权利人认为不当，请与仓库维护者联系处理。

# 评分细则检索记录

- 2026-11-30：本卷与山西卷为同一份「陕晋宁青」四省共用卷，题号与设问完全一致。山西卷已归档的微信公众号「讲地又讲理」《官方答案 | 2025陕晋宁青卷》（mp.weixin.qq.com）含逐点分值细则，已复制归档至 `sources/mp.weixin.qq.com.txt`。据此将本卷16～19题共9个小问由 not_found 升级为 found。
