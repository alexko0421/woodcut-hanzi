# 木刻字 woodcut-hanzi

中文 · [English](README.en.md)

一款复古的中文字。笔画加粗，每个字微微歪一点，边缘像刀刻出来的，有老木版印刷的味道。

| 知人者智 | 見南山 | 歸去 | 清泉石上 |
|---|---|---|---|
| ![](references/zhi.jpg) | ![](references/nanshan.jpg) | ![](references/guiqu.jpg) | ![](references/qingquan.jpg) |

## 怎么做出来的

它不是一个字体文件，是一段画字的程序。字的骨架来自 macOS 自带的隶变体，程序在上面做四件事：加粗笔画，把字弄歪一点，把边缘切成一个个小平面，笔画多的字自动写细。想要旧一点，可以再磨掉一些墨。

因为是程序画的，不是 AI 生成的图，所以不会有错字。

## 使用

需要 Mac、Python 3 和 Google Chrome。把这句发给 Claude Code 或 Codex，它会自己装好：

```
帮我安装这个 skill：https://github.com/alexko0421/woodcut-hanzi
```

装好后说你想写的字，例如「/woodcut-hanzi 写 松下問」。也可以直接用 Python：

```python
from poster import make   # 在 scripts 文件夹里运行
make("out.png", title="松下問", layout="down",
     lines=["松下問童子，言師採藥去", "只在此山中，雲深不知處"], source="賈島　尋隱者不遇")
```
