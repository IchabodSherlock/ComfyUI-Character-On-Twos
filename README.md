# ComfyUI 分层角色一拍二

简体中文 · [English](README.en.md)

**只让角色停一拍，运动中的背景仍逐帧更新。** 适合已经有角色层、遮罩和背景净板的动画制作。节点把角色画面和它的遮罩一起保持两帧，再与当前背景合成；不丢输出帧，也不改变片长。

![左侧原动作，右侧角色一拍二；两边的背景都逐帧移动。](examples/on-twos.gif)

左：原动作。右：角色一拍二。示例刻意放慢播放，方便比较背景条纹和角色之间的运动差异。

## 安装

在 ComfyUI 根目录执行，等队列空闲后重启：

```sh
git clone https://github.com/IchabodSherlock/ComfyUI-Character-On-Twos.git custom_nodes/ComfyUI-Character-On-Twos
```

在节点搜索里输入 **Drama / Character on twos (clean plate)**。分类为 `drama/animation`；工作流 ID 为 `DramaCharacterOnTwos`。

## 怎么接

| 输入 | 接什么 |
| --- | --- |
| `foreground` | 逐帧 RGB 角色层，颜色未预乘透明度 |
| `opacity_white_is_actor` | 与角色逐帧对应的遮罩，**白色 = 角色不透明**。若加载器输出透明处为白的遮罩，先反相 |
| `clean_background` | 一张静态背景或同帧数动态背景，且已移除原角色 |
| `first`、`last_inclusive` | **从 0 起，包含首尾**，从指定起始帧开始成对保持 |

例如 6 帧输入，设置 `first=2`、`last_inclusive=5`：

| 输出帧 | 0 | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- | --- |
| 角色与遮罩取自 | 0 | 1 | 2 | 2 | 4 | 4 |
| 动态背景取自 | 0 | 1 | 2 | 3 | 4 | 5 |

所有图片与遮罩的宽高须一致。输出为 IMAGE 批次，不处理音频；导出时用原帧率并带回原音轨。它不插帧、不自动抠人，也不能把已经烘焙在角色层上的相机运动单独拿出来。只有一条压平的视频时，可先准备净板和遮罩，或参考社区的 [H3 AnimeCadence](https://github.com/tazmannner/ComfyUI-H3-AnimeCadence)。

## 迁移、示例与许可

原合包用户不需要换节点 ID。若仍启用了含同一 ID 的旧合包，请不要重复加载。另一个节点现在单独发布为 [原像素宫格选取](https://github.com/IchabodSherlock/ComfyUI-Native-Grid-Cell)，两者互不依赖。

节点只用 PyTorch，不需要下载模型。运行 `python -B -m unittest discover -s tests -v` 验证角色和遮罩保持、背景继续更新。在带 Pillow 的环境运行 `python examples/demo.py`，会用几何图形重建示例动图到 `demo_output/`。[MIT 许可证](LICENSE)。
