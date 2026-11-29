# 2021 年重庆卷地理：来源与核验记录

## 来源表

| 域名 | URL | 访问日期 | 用途 |
| --- | --- | --- | --- |
| jinchutou.com | https://m.jinchutou.com/shtml/view-600279298.html | 2026-11-29 | 选择题 1～15 答案与解析、题干 |
| mayiwenku.com | https://www.mayiwenku.com/p-57504886.html | 2026-11-29 | 选择题 1～10 选项与答案（与金锄头为同源 DOCX） |
| 21cnjy.com | https://zy.21cnjy.com/17075135 | 2026-11-29 | 第 1～2 题选项与答案独立复核（明确标注“2021·重庆卷”） |
| mp.weixin.qq.com | http://mp.weixin.qq.com/s?__biz=MzkxODUwNTQxNw==&mid=2247485707&idx=1&sn=d695141b113153a1c18b3210d0508ddd | 2026-11-29 | 原卷 OCR：选择题 1～15 选项顺序 |
| kimooc.com | https://kimooc.com/moni-show-7506.html | 2026-11-29 | 综合题 16～19 材料、小问、分值、答案与解析 |
| ksft.cn | https://www.ksft.cn/article/wnd9 | 2026-11-29 | 检索用；PDF 需登录，未取得 |
| xuexitifen.com | http://www.xuexitifen.com/doc/1500.html | 2026-11-29 | 检索用（改编版题序），未采用 |

原始网页文本见 `sources/*.txt`（首行记录 URL 与访问日期），原始 HTML 见 `sources/*_raw.html`。
微信原卷 OCR 文章 curl 仅返回验证页，正文通过 WebFetch 实际访问后逐题比对。

## 核验结论

- 试卷结构：选择题 15×3=45 分；必考题 16（14 分）+17（16 分）+18（17 分）=47 分；选考题 19（8 分）；合计 100 分。
- 关键题号核验：第 1 题选 D（北美）、第 2 题选 B（龙头企业），经 21cnjy.com 与微信原卷 OCR 双重确认；
  第 5、6、9、10 题的正确选项内容（海拔高度、干旱、风力微弱、西南）在各源一致，仅选项排列顺序不同，已按原卷 OCR 换算答案字母。
- 存在改编/重排版（kimooc、xuexitifen），其选择题题序与选项不同，未采用；综合题与采用版一致，故用于综合题。
- 未找到含得分点与分值的官方评分细则，综合题各小问均标 `rubric_status: not_found`。
- 未找到可直接下载的原卷 PDF，故无 `pages/` 页面图，图中信息以文字描述保留，`completeness: partial`。

## 版权声明

本题库为高考地理真题的整理与学习用途归档，题目与解析版权归原作者及原发布方所有。
上述来源均为公开可访问网页，仅保留核验所必需的文本片段；如有版权异议，请联系仓库维护者删除。
