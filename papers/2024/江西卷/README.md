# 2024 江西卷地理 · 证据归档

## 来源表（均已实际访问，2026-11-29）

| 域名 | 标题 | URL | 用途 | 归档文件 |
| --- | --- | --- | --- | --- |
| renrendoc.com | 2024年新高考江西高考地理试题及答案解析 | https://www.renrendoc.com/paper/369509830.html | 题干、选项、答案、解析 | `sources/renrendoc.com.txt` |
| gaokzx.com | 2024 江西高考真题 地理 | https://cdn.gaokzx.com/17285257695012024%E6%B1%9F%E8%A5%BF%E9%AB%98%E8%80%83%E5%9C%B0%E7%90%86%E8%AF%95%E9%A2%98%E5%8F%8A%E7%AD%94%E6%A1%88.pdf | 题干、题号、选项、答案（PDF 直下） | `sources/gaokzx.com-1.pdf` |
| mp.weixin.qq.com | 2024年江西高考地理试卷完整版(配官方答案和选择题个人解析) | http://mp.weixin.qq.com/s?__biz=Mzk0OTY5NTg5Mw==&mid=2247484093&idx=1&sn=635b7edf6327af478f003b476bee2760 | 综合题各大题与小题分值 | `sources/mp.weixin.qq.com.txt` |

> 网页正文通过 curl 抓取后以 BeautifulSoup 提取为纯文本落盘；PDF 用 curl 直下并 `pdftotext -layout` 提取。微信页面反爬，通过 WebSearch 取得页面原文摘录并落盘。逐次访问记录见 `sources/SOURCES.md`。

## 比对结论

- **双域名题干核验**：renrendoc.com 与 gaokzx.com 两个不同注册域名的同名试卷，选择题 1～16 的题干、选项、题号、顺序逐题完全一致；综合题 17～19 的材料与设问一致。判定 `verification.status: verified`。
- **答案**：`1 B、2 D、3 C、4 B、5 C、6 C、7 D、8 D、9 C、10 A、11 D、12 B、13 A、14 C、15 B、16 A`，两域一致；综合题答案两域一致。
- **分值**：原卷选择题 16×3=48 分，综合题 17 题 15 分、18 题 16 分、19 题 21 分，合计 52 分，满分 100 分。分值由微信版所附原卷标注提供。
- **评分细则**：未取得考试院官方评分细则原文。微信版虽标注小题分值，但未逐得分点列明，按规范不作为细则；17～19 题所有小问均为 `rubric_status: not_found`、`rubric: null`。
- **冲突**：无实质冲突。gaokzx.com PDF 第 7 题选项 A 与 renrendoc.com 排版略有差异，内容一致。
- **题干与答案性质**：参考答案为网络整理版，非江西省教育考试院官方发布；题干以两域文字版逐字录入。

## 图片

原 PDF/网页含图（货物周转量图、滑坡区域图、土壤有机碳图、气旋图、格陵兰岛图、沙漠湖泊图），但本库未取得可归档的独立图片文件，按规程不写 `figures`。

## 版权说明

以上材料均来自公开可访问的网络页面，仅供高考真题整理与教学研究使用，著作权归原权利人所有。若权利人提出异议，本项目将按要求删除相关内容。
