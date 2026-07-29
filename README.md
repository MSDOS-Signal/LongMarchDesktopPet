![长征](img/skill.png)

# 长征桌面宠物

一个基于 PyQt5 的像素风桌面宠物 —— 社会主义自动化时代的可爱产物。

---

## 背景故事

> "长征"（Loji）源自《钢铁雄心 IV》知名模组 **TFR（The Fire Rises）** 中的角色设定。

在 TFR 的世界线中，长征是一个诞生于社会主义自动化浪潮下的独特存在 —— 他不是普通的 NPC，而是一个承载着工业化理想与集体主义精神的符号化角色。他穿梭于车间的流水线、研究所的机房、田间的合作社，见证并参与着那个时代波澜壮阔的社会变革。

如今，长征从钢铁雄心的战略地图中走了出来，化身为你的桌面伙伴。他会在你的屏幕上踱步、跳跃、释放技能，用像素化的肢体语言陪你度过每一个工作与创作的日夜。

---

## 特性

- **10 种动画状态**：待机、走路、跑步、跳跃、攻击、技能、受击、死亡、胜利、睡觉
- **右键菜单**：自由切换动画、开启自由走动模式
- **左键拖拽**：随意放置长征到屏幕任意位置
- **窗口置顶 + 无边框半透明**：不遮挡工作区域，始终可见
- **PyQt5 原生实现**：轻量、稳定，无需额外运行时

---

## 动画一览

| 动画编号 | 动画名称 | 帧数 | 说明 |
|:---:|:---:|:---:|:---|
| anim00 | 待机 Idle | 5 | 原地呼吸摆动，眼神飘忽 |
| anim01 | 走路 Walk | 8 | 匀速前进，步伐稳健 |
| anim02 | 跑步 Run | 8 | 快速移动，衣角飞扬 |
| anim03 | 跳跃 Jump | 6 | 腾空翻转，轻盈落地 |
| anim04 | 攻击 Attack | 7 | 挥舞工具，气势十足 |
| anim05 | 技能 Skill | 7 | 施展特殊能力，光芒四射 |
| anim06 | 受击 Hit | 5 | 被击中后的踉跄反馈 |
| anim07 | 死亡 Die | 8 | 缓缓倒下，化为星点 |
| **anim08** | **胜利 Victory** | **8** | **切换不同职业造型，庆祝胜利（见下方详解）** |
| anim09 | 睡觉 Sleep | 2 | 侧卧闭眼，均匀呼吸 |

---

## Victory 胜利动画 —— 当代职业造型

nim08 是长征的 **胜利庆祝动画**，一共 8 帧（frame00 ~ frame07）。每一帧中长征换上了不同的当代职业装扮，象征着社会主义建设中各行各业劳动者的光荣与喜悦。

| 帧 | 预览 | 画面尺寸 | 职业推测 |
|:---:|:---:|:---:|:---|
| frame00 | ![frame00](img/anim08_frame00.png) | 107x121 | 革命者 |
| frame01 | ![frame01](img/anim08_frame01.png) | 95x112 | 教师 |
| frame02 | ![frame02](img/anim08_frame02.png) | 95x107 | 知识分子 |
| frame03 | ![frame03](img/anim08_frame03.png) | 99x107 | 工人/农民 |
| frame04 | ![frame04](img/anim08_frame04.png) | 115x95 | 程序员(新质生产力) |
| frame05 | ![frame05](img/anim08_frame05.png) | 103x103 | 医生 |
| frame06 | ![frame06](img/anim08_frame06.png) | 77x108 | 学生 |

> 注：各帧画面尺寸差异源于不同职业造型（如携带工具、穿戴特定服装）导致的外轮廓变化。frame04 为横向构图（aspect ratio=1.21），frame06 最为窄长（aspect ratio=0.70），表明这两个姿态与其他帧有显著差异。

---

## 开发截图

### 开发过程
![Photoshop 制作过程](img/photoshop_making.jpg)

*在 Photoshop 中逐帧绘制长征的像素动画*

### 精灵图总览
![Skill 参考图](img/skill.png)

*动画设计参考与技能效果示意*

---

## 快速开始

### 从源码运行

`ash
# 安装依赖
pip install PyQt5

# 运行桌面宠物
python desktop_pet.py
`

### 使用打包版本

直接运行 长征桌面宠物v1.0.exe（由 PyInstaller 打包，无需 Python 环境）。

---

## 项目结构

`
codex_ui/
├── desktop_pet.py          # 主程序
├── pet_frames/             # 精灵帧图片（含 meta.json）
│   ├── anim00_frame*.png   # 待机 (5帧)
│   ├── anim01_frame*.png   # 走路 (8帧)
│   ├── anim02_frame*.png   # 跑步 (8帧)
│   ├── anim03_frame*.png   # 跳跃 (6帧)
│   ├── anim04_frame*.png   # 攻击 (7帧)
│   ├── anim05_frame*.png   # 技能 (7帧)
│   ├── anim06_frame*.png   # 受击 (5帧)
│   ├── anim07_frame*.png   # 死亡 (8帧)
│   ├── anim08_frame*.png   # 胜利 (8帧) — 不同职业造型
│   ├── anim09_frame*.png   # 睡觉 (2帧)
│   └── meta.json           # 帧元数据
├── img/                    # 文档用图片
│   ├── photoshop_making.jpg
│   ├── skill.png
│   └── 00fb8161764a7dac84926b785e8a1657.jpg
├── longmarch.png           # 原始精灵图（Photoshop 源）
├── sprite_data.json        # 精灵图分析数据
├── analyze_sprites.py      # 精灵图分析脚本
├── LongMarchPet.spec        # PyInstaller 打包配置
├── run_pet.bat             # 一键启动脚本
└── README.md               # 本文件
`

---

## 技术栈

- **Python 3.11**
- **PyQt5** — 窗口管理与渲染
- **Pillow** — 精灵图分析（开发阶段）
- **PyInstaller** — 打包为独立 exe

---

## 致谢

- 角色灵感来源：《钢铁雄心 IV》TFR 模组中的"长征"（Loji）
- 像素美术：逐帧手绘于 Photoshop
- 所有为社会主义建设添砖加瓦的劳动者
