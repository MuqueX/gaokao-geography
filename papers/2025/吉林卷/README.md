# 2025 年吉林卷 · 地理（2025年黑吉辽蒙普通高等学校招生选择性考试）

- 结构化数据：[data/2025/吉林卷.yaml](../../../data/2025/吉林卷.yaml)
- 验证日期：2026-11-29
- 结论：三份 PDF + 网页全文的题干、题号、选项、分值逐题一致，试卷真实；选择题答案四源一致；综合题采用网络整理版答案并记异版；官方评分细则未找到

## 试卷结构

- 选择题 1～16 题，每题 3 分，共 48 分
- 非选择题 17～19 题，共 52 分（17 题 16 分＝4/6/6，18 题 18 分＝4/6/8，19 题 18 分＝4/6/8）
- 满分 100 分。2025 年地理为黑龙江、吉林、辽宁、内蒙古“东北三省一区”共用卷；
  原卷标题为《2025年黑龙江省(吉林辽宁内蒙古)普通高等学校招生选择性考试 地理试题》
  （另一版页眉为《2025年普通高等学校招生选择性考试（适用地区：黑龙江、吉林、辽宁、内蒙古）地理》）。

## 文件清单

| 文件 | 来源 | 说明 |
| --- | --- | --- |
| `sources/gaokao.cn-1.pdf` | static-gkcx.gaokao.cn | 原卷+答案+解析 PDF，14 页 |
| `sources/jhgk.cn-1.pdf` | www.jhgk.cn | 解析版 PDF，13 页，含异版答案 |
| `sources/gaokzx.com-1.pdf` | cdn.gaokzx.com | 原卷+答案 PDF，小问分值齐全 |
| `sources/985ks.com.txt` | www.985ks.com | 网页全文（GBK 解码后），题干与 A 版答案 |
| `sources/SOURCES.md` | — | 来源归档记录 |

> 原卷含多幅图（西班牙物流公司分布、地层界线地形图、河源区河谷剖面、西高止山太阳高度与雨季、
> 断陷谷水系演化、长丰县产业集群、环南海降水与风场、武鄂黄黄组团），未取得可归档的真实图片文件，
> 故 `pages/` 缺失、YAML 未写 `figures` 字段，题干注明“原图见来源链接”。

## 来源

| 域名 | 标题 | URL |
| --- | --- | --- |
| gaokao.cn | 2025年黑龙江省(吉林辽宁内蒙古)普通高等学校招生选择性考试 地理试题 | https://static-gkcx.gaokao.cn/upload/zhenti/20250611/1749605439_6254.pdf |
| jhgk.cn | 2025年普通高等学校招生选择性考试（适用地区：黑龙江、吉林、辽宁、内蒙古）地理（解析版） | https://www.jhgk.cn/upload/file/20250616/1750064322000058447.pdf |
| gaokzx.com | 2025 黑龙江、吉林、辽宁、内蒙高考真题地理 | https://cdn.gaokzx.com/zixunzhan/17497067183652025%E9%BB%91%E9%BE%99%E6%B1%9F%E3%80%81%E5%90%89%E6%9E%97%E3%80%81%E8%BE%BD%E5%AE%81%E3%80%81%E5%86%85%E8%92%99%E9%AB%98%E8%80%83%E5%9C%B0%E7%90%86%E8%AF%95%E9%A2%98%E5%8F%8A%E7%AD%94%E6%A1%88.pdf |
| 985ks.com | 2025年吉林普通高中学业水平选择性考试地理真题及答案 | http://www.985ks.com/show/191632.html |
| 21cnjy.com | 2025年黑吉辽蒙普通高等学校招生选择性考试地理试卷(网络参考版,含答案) | https://zy.21cnjy.com/23181435 |
| mp.weixin.qq.com | 2025年黑龙江、吉林、辽宁、内蒙古普通高等学校招生选择性考试地理试题 | http://mp.weixin.qq.com/s?__biz=MzkxOTMzOTkyNw==&mid=2247485001&idx=1&sn=4ebaa2afb4c0d8e9b758efdfab734a37 |
| renrendoc.com | 2025年黑龙江、吉林、辽宁、内蒙古高考地理真题(含答案) | https://renrendoc.com/paper/453080360.html |
| zixin.com.cn | 2025年黑龙江、吉林、辽宁、内蒙古高考地理真题(纯答案版) | https://m.zixin.com.cn/doc/11171862.html |
| gaokaozhitongche.com | 2025 年黑龙江省(吉林辽宁内蒙古)普通高等学校招生选择性考试 地理试题 | http://imgs.app.gaokaozhitongche.com/resource/pdf/paper/202506/20250612024340_YBItCn.pdf |

## 比对结论

- 题干、题号、选项、分值：gaokao.cn、jhgk.cn、gaokzx.com 三份 PDF 与 985ks.com 全文一致；
  逐题核对第 1、2、3、4、9、14、15、16 题，无差异。
- 选择题答案：1B 2A 3D 4A 5D 6B 7D 8A 9C 10B 11A 12C 13D 14C 15B 16A，四源一致。
- 综合题存在 A/B 两套网络答案：本库采用 A 版（gaokao.cn / gaokzx.com / 985ks.com 同版），
  B 版（jhgk.cn / renrendoc.com / zixin.com.cn / gaokaozhitongche.com）全文记入 `verification.discrepancies`，不混写。
- 评分细则：三组关键词检索后未找到省考试院官方原件；21cnjy 带分值答案与微信公众号“评分标准”件
  均为网站整理/机器生成且与采用版答案冲突，未采信；17～19 题各小问一律 `not_found`、`rubric: null`。
- 答案性质：均为网络整理版 / 解析版，非省级考试院官方发布原件。

## 版权

本目录文件仅用于教学研究与版本比对。试题、答案著作权归原命题机构及出版单位所有；如有侵权，请发起 Issue，核实后立即删除。
