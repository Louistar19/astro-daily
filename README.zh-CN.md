# Astro Daily · 每日天文

[English](README.md)

## 无论我们身在何处，头顶都是同一片天空。

每天读一点天文。不多，十分钟左右：一篇来自 Astrobites 的论文故事，一张 NASA APOD 的每日一图，再配上图解和几个值得记住的词。

但它不只是一份每日读物。它更像一个敞开的邀请——邀请每一个地方的每一个人，留下今天的一小片。一个念头、一个发现、一种转瞬即逝的心情、一个想记住的瞬间，或者任何你想分享的东西。不必和天文有关。

在 AI 的时代，愿我们还留着抬头看星星的浪漫，留着好奇，留着彼此分享生活的暖意。

同一片天空下，一天，一次小小的记录。

> **最新一期 · 2026-12-21（冬至）**
> 🔭 专业轨：[Feeding or Fleeing?](content/en/professional/2026/2026-12-21-feeding-or-fleeing.md) · [中文对照](content/zh-CN/professional/2026/2026-12-21-feeding-or-fleeing.md)
> ✨ 科普轨：[The Sunset That Wanders](content/en/popular/2026/2026-12-21-solstice-sunsets.md) · [中文对照](content/zh-CN/popular/2026/2026-12-21-solstice-sunsets.md)
> 🌌 [来今天的打卡帖坐坐](https://github.com/Louistar19/astro-daily/discussions/3)（[Daily Check-in 分类](https://github.com/Louistar19/astro-daily/discussions/categories/daily-check-in)）

> 这是个人非商业的学习与分享项目，与 Astrobites、NASA 没有隶属或背书关系。版权规则见 [COPYRIGHT.md](COPYRIGHT.md)。

## 先读英文，中文在旁边陪着

这个仓库以英文为主干，面向全世界的读者；中文对照是第一个语言分支。读法很简单：先自己读英文，猜一猜生词；卡住了，再翻开中文对照看难句和词汇；最后回到英文，试着用三句话复述一遍。英语就是这样一点点长进的——不是背出来的，是每天读出来的。

以后也许会有日语、西班牙语等其他语言包，结构都一样：`content/<语言>/`。语言安排的细节在 `docs/language-workflow.md`。

## 两条轨道

| 轨道 | 来源 | 写给谁 | 每篇多长 |
|---|---|---|---|
| 🔭 专业轨 | Astrobites 当天的论文解读 | 天文、物理方向的本科生和研究生 | 英文 350–500 词，中文对照 800–1200 字，附 5–8 个专业词 |
| 🌌 科普轨 | NASA APOD 每日一图 | 所有人 | 英文 180–280 词，中文对照 400–700 字，附 3 个词 |

两篇加起来大约十分钟。想读深一点，文末有链接通向原文、原论文和背景资料——**延伸链接不限数量**，只是分好层、每条附一句话告诉你它讲什么、难不难，不让你在一堆链接里迷路。

## 一周的节奏

- 周一到周五：专业轨一篇，科普轨一篇。
- 周六：只读科普轨，再从词汇表里抽十个词复习。
- 周日：休息。或者发一期 60–90 秒的科普小视频，脚本存在 `video/scripts/`。

## 每篇长什么样

专业轨：先一句话说清结论，再讲背景问题、数据与方法、关键结果（带数字），然后是局限，最后是概念图、词汇和延伸链接。

科普轨：先陪你看图，再说清这是什么，用一个日常的类比讲透原理，配概念图，聊聊它为什么有意思，留下三个词和原图链接。

模板在 `templates/`，编辑规范在 `docs/editorial-guide.md`。

## 图，比字更会说话

文字负责控制阅读量，图片负责讲清概念。每篇至少一张概念图：尺度对比、结构示意、过程分解、数据重绘，或者方法流程。能自己画的就自己画。

APOD 的图片如果有版权限制，我们只放链接——不嵌图、不热链、不用缩略图，画面交给自绘的概念图。规范见 `docs/visualization-guide.md`，每张图的来源都登记在 `assets/credits.csv`。

## 每日打卡：一片天空，一个房间

Discussions 里只有一个分类，**Daily Check-in**。打卡、提问、记单词、晒自己画的图、说说今天的生活——所有想说的，都放在同一个地方，不再细分。

打卡更像写日记：今天在哪儿读的、天气和天空如何、心情怎样、学到哪个新词，再加一大栏，复述、问题、喜欢的句子、任何想记的，都写在里面。**每一项都是可选项**，哪怕只留一个脚印，也算来过。漏了一天也没关系，天空一直在等你，明天再来就是。

社区说明见 `docs/community-guide.md`。

## 自动化：只取信息，不搬全文

`scripts/fetch_sources.py` 每天从 Astrobites 和 NASA APOD 取回**标题、链接、日期、署名和版权状态**，拼成 `inbox/YYYY-MM-DD.md` 的草稿骨架。正文始终由人来写、来译、来审，再移入 `content/en/` 和 `content/zh-CN/`，同名文件在顶部互链。

```bash
NASA_API_KEY=你的key python3 scripts/fetch_sources.py
# 没有 key 时可用 DEMO_KEY 试跑（限流较严）：python3 scripts/fetch_sources.py
```

想让它每天自动跑，需要按 `docs/setup-actions.md` 的说明，手动在仓库里新建 `.github/workflows/daily-inbox.yml`，并在 Secrets 里设置 `NASA_API_KEY`。

## 词汇表

`glossary/terms.csv` 是慢慢攒起来的词表，可以直接导入 Anki。每篇的新词先查一遍词表，免得同一个词译法前后不一。

## 版权，说人话版

- Astrobites 的内容是 CC BY-NC 4.0：可以翻译、改编，但要署名作者、附上原文链接、注明改编，并且**不能商用**。
- APOD 的图要逐张看署名：NASA 自己的图一般可以公开使用，注明来源即可；标了摄影师或机构版权的，只放链接，不嵌图、不热链、不用缩略图，除非拿到书面许可。概念图优先自绘，第三方图逐张核对许可。
- 红黄绿灯怎么判定，细则都在 [COPYRIGHT.md](COPYRIGHT.md)。
