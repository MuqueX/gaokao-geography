# 2026 陕西卷（地理，陕晋青宁共用卷）采集记录

## 来源表

| 域名 | URL | 访问日期 | 用途 |
| --- | --- | --- | --- |
| qq.com | http://mp.weixin.qq.com/s?__biz=MzkxODM4Nzc5NA==&mid=2247486745&idx=1&sn=d236723fb4e5cc97fdd679a119f50d91 | 2026-11-29 | 原卷8页全文、参考答案与第19题分级评分表（primary） |
| cgzdl.com | http://www.cgzdl.com/jiaoxue/gaokao/29599.html | 2026-11-29 | 第二域名，答案键与综合题参考答案核对 |
| chujuan.cn | https://www.chujuan.cn/paper/view-6669346.shtml | 2026-11-29 | 第三域名，逐题核对题干、题号与选项 |
| zqy.com | https://tiku.zqy.com/shiti/773072.html | 2026-11-29 | 第四来源，第1～2题核对 |

## 验证结论

- 双域名（qq.com 与 cgzdl.com、chujuan.cn）题干、题号、选项、答案逐题一致，判定试卷真实，`verification.status: verified`。
- 答案键：1.A 2.D 3.B 4.C 5.C 6.D 7.B 8.D 9.A 10.D 11.C 12.C 13.D 14.B 15.A。
- 题型结构：选择题15题×3分=45分；非选择题16题16分（4+6+6）、17题16分（6+6+4）、18题14分（6+4+4）、19题9分，共55分，满分100分。
- 该卷为陕西、山西、宁夏、青海四省共用卷，本库按陕西卷单列，并在 meta.province 列出四省。
- 评分细则：公众号发布的第19题参考答案后附有“作答水平/表现”分级评分表（4级7~9分、3级4~6分、1-2级1~3分），含分值区间，按二手来源标 `found`；其余综合题未找到官方细则，标 `not_found` + `rubric: null`。

## 文件说明

- `sources/qq.com.txt`、`sources/cgzdl.com.txt`、`sources/chujuan.cn.txt`：网页文本（首行 URL）。
- `pages/`：页面图目录（原卷来自网页，未嵌入 PDF，YAML 中未引用 figures）。

## 版权声明

原始试题与答案版权归原命题机构及发布网站所有，本仓库仅作个人学习、研究与备考用途收录，不作为商业用途。如权利人认为不当，请与仓库维护者联系处理。
