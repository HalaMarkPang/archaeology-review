# 页面图片与图标

书架封面优先使用当期材料中的照片。图注说明画面内容，图源在下方另起一行，以小字标出。读者可在本期目录底部打开「封面图片来源」。裁切仅用于排版，保留原图、标尺及必要的识别信息。

在 [封面设置](../config/covers.json) 中以刊期日期为键，填写图片路径（`src`）、画面描述（`alt`）、图注（`caption`）、署名及图号（`credit`）和原始页面（`source_url`）。有明确使用许可时，另填许可名称（`license`）与链接（`license_url`）。可用 `credit_note` 补充图版出处或节选说明。

| 本地文件 | 内容与来源 |
| --- | --- |
| `static/covers/lailileke-fig3.png` | Yuqi Li 等，[来利勒克灌溉系统研究](https://www.cambridge.org/core/journals/antiquity/article/materialising-mongol-frontier-policy-a-possible-yuandynasty-tuntian-colony-near-qiemo-xinjiang/9E46DA2824B26E853314C6E316A012E6#f3)，《Antiquity》，2026 年，图 3（Y. Li）。封面按版面节选右上方的图 3b，显示旧渠床的线状凹陷。保留原图与现场标尺。[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| `static/covers/wenwu-2026-10-cover.jpg` | 周原M11出土铜觥，《文物》2026年第10期封面配图；[期刊页面](https://www.wenwu.com/newsinfo/11369093.html) |
| `static/covers/shimao-huangchengtai.png` | 石峁皇城台，Antiquity；[原文页面](https://www.cambridge.org/core/journals/antiquity/article/excavations-of-the-city-of-shimao-and-its-monuments/AD1050E0DB5579F9DE2835ED5489752A) |
| `static/figures/m51-chamber.png` | 长安樱花一路M51出土三彩，央视新闻；沿用首期已有配图与出处 |
| `static/covers/2026-11-06.jpg` | 大岭沟早期长城戍堡遗址，北京日报·武亦彬；[发布页面](https://www.beijing.gov.cn/ywdt/gzdt/202611/t20261102_4927422.html) |
| `static/covers/2026-11-13.png` | 南老君堂发掘现场，北京市文物局；[发布页面](https://wwj.beijing.gov.cn/bjww/wwjzzcslm/1737418/1738081/gzdt53/744158672/index.html) |
| `static/covers/2026-11-20.png` | 老虎墩M105立人凤形勺，湖北省文物考古研究院，成果稿图5；[发布页面](https://www.hbkgy.com/yjy_bydt/p/13194.html) |

图片权利属于各原作者或发布单位，来源标注不代表另行授予开放许可。

`static/covers/cream-paper.png`与`mustard-paper.png`为模型生成的装饰性纸张纹理，仅用于页面背景，不表示考古材料。

`static/icons/`采用[Feather](https://github.com/feathericons/feather)图标，MIT许可文本随图标保存在`static/icons/LICENSE.txt`。

## 书架装帧

每期从所收文章中选取一个主题，写入 `config/covers.json` 的 `topic`，建议不超过八个汉字。书脊和刊期选择器共用这一短题，目录保留文章原有标题。未指定短题时，书脊显示首篇的时代，封面使用首篇标题。未选颜色时，系统按刊期自动选色。

有照片的刊期优先使用照片。无照片时，可在 `motif` 中选用 `cong`（方圆）、`grain`（木纹）或 `orbit`（交叠曲线）。这些图案为本站绘制的装饰图形，仅用于封面，不作为遗址、器物或测年结果的图示。

## 网页用图

页面加载经过压缩的WebP副本，按屏幕宽度选择合适尺寸；原始图片保留，正文的“查看原图”仍指向原文件。压缩不补绘、修改或重排图像内容。

新增封面或正文配图后，可在安装Pillow的本地环境运行`python3 scripts/optimize_images.py`，生成WebP副本和`config/image-assets.json`，再构建并检查网页。生成文件随仓库提交，线上构建无需额外安装图像工具。尚无压缩副本的配图按原路径正常显示。

左上角标识沿用原有SVG轮廓，Q的斜柄保留放大镜造型；不依赖系统字体显示“PQ”。
