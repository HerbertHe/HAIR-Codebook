# HAIR-Codebook

[English guide](README.en.md) · [分类与品牌索引](INDEX.md) · [完整 CSV 索引](%E5%AE%B6%E7%94%B5%E7%A0%81%E8%A1%A8%E7%B4%A2%E5%BC%95.csv)

面向中国常见家电的红外、433.92 MHz 与 315 MHz 射频码库项目。为 [Home Assistant HAIR](https://github.com/DAB-LABS/HAIR) 提供可直接导入的 `.wig.json` 文件。包含国产和进口品牌，亦保留历史及其他地区的遥控器条目；**不是覆盖所有型号的商业万能遥控库**。

## 当前覆盖（2026-12-25）

| 媒介 | 可下载 Wig | 指令/状态 |
|---|---:|---:|
| IR 红外 | 7,477 | 205,783 个普通按键 + 154,558 个空调矩阵状态 |
| RF 433.92 MHz | 6 | 45 个指令 |
| RF 315 MHz | 0 | 1 个原帖参考链接 |
| 合计 | **7,483** | **205,828** 个普通按键/射频指令 + 空调矩阵 |

包含电视 3,400 套、空调 576 套、红外风扇 676 套、投影仪 550 套、机顶盒 306 套、功放及音视频接收机 517 套等。文件数不等于独立实体型号数，可能有重复码、不同遥控器版本和别名。97 套存在部分源条目未转换，另有 149 个未收录或失败记录。所有已发布 Wig 在 HAIR 1.8.0 上离线通过格式解析；**不代表每套均实机可用**。

## 1. 查找码表

- 从 [分类及品牌总索引](INDEX.md) 选择电器类别 → 品牌目录 → 匹配的 `.wig.json`。
- 或下载 [家电码表索引.csv](%E5%AE%B6%E7%94%B5%E7%A0%81%E8%A1%A8%E7%B4%A2%E5%BC%95.csv)，用 Excel、Numbers 筛选品牌中文/原名、型号、支持型号、类别和频率。CSV 为 UTF-8 BOM；“输出文件”列是从仓库根目录开始的相对路径。
- [品牌覆盖统计](%E5%93%81%E7%89%8C%E8%A6%86%E7%9B%96%E7%BB%9F%E8%AE%A1.csv) · [射频索引](RF%E5%B0%84%E9%A2%91%E7%A0%81%E8%A1%A8%E7%B4%A2%E5%BC%95.csv) · [未收录记录](%E6%9C%AA%E6%94%B6%E5%BD%95%E5%8F%8A%E5%A4%B1%E8%B4%A5%E8%AE%B0%E5%BD%95.csv)
- 单个文件可在 GitHub 文件页选择下载原始文件（Raw/Download raw file）；请保留原文件名及 `.wig.json` 后缀。也可 [下载全部 ZIP](https://github.com/HerbertHe/HAIR-Codebook/archive/refs/heads/main.zip) 或运行 `git clone https://github.com/HerbertHe/HAIR-Codebook.git`。ZIP 解压后按索引找文件，**不要直接上传 ZIP/CSV 到 HAIR**。

## 2. 安装 HAIR 并导入

如果尚未安装 HAIR，请根据 [HAIR 官方安装说明](https://github.com/DAB-LABS/HAIR#install) 在 Home Assistant 安装集成，并准备 HAIR 支持的红外或射频硬件。此仓库是数据集，不是 HACS 集成，不需要把文件复制到 `custom_components`。

1. 打开 HAIR 面板 → **Closet**，通过 Browse 或拖放上传选中的 `.wig.json`。
2. 核对导入回执、品牌、型号、按键数与频段。若发现已有相同码，按提示确认是否替换。
3. 点 **CLIP** 在 Clipper 上选择匹配发射器，逐个测试自有家电。RF 必须选对应频率。
4. 点 **USE → Make a Device** 创建受控设备，指定发射器后 Create；或 **Make a Remote** 创建遥控事件触发器、选接收器。
5. 按实际功能映射 ACTIONS。空调优先使用完整状态矩阵的 Wig，可生成 climate 实体；开关切换码不能当成独立开、关。
6. 验证成功后可在设备页 Save to Closet → Fit This Wig 保存实测结果；未全部验证不要标为 Perfect Fit。

格式：IR `hair-wig/3` 或 `hair-wig/4`；RF `hair-wig/5`。基准是 HAIR 1.8.0 [源代码快照](https://github.com/DAB-LABS/HAIR/tree/8ebb5fce58028a5839bc41c496e764569fc96d59)。更早的 HAIR 可能不识别新版格式；请查看 HAIR 发行说明。没有必要批量导入数千个 Wig。

## 3. RF 说明

[433.92 MHz](02_RF_433.92MHz/) 候选覆盖淘宝 XH-MD / XH-FS 风扇及灯、Kaze、Acorn、Lucci Air Whitehaven DC 与 ThreeSixty Fans Kira。部分原 Broadlink 记录只给频段，另一些实测载频与标称值略有偏差；本库统一为标称 433920000 Hz，保留来源频率依据。改频后的实际响应未验证。

[315 MHz](03_RF_315MHz/)：一项投影幕布参考来源。其论坛内容采用与 GPL 不兼容的 CC BY-NC-SA 3.0，因此只索引，不重新分发该数据；欢迎提交兼容许可的 315 MHz 家电码表。

RF 同频并不代表协议、地址、配对或时序相同。缺码时优先用自家原遥控器在 HAIR Sniffer 学习和验证后导出 Wig。部分脉宽结构的 Sniffer 支持见 [HAIR PR #409](https://github.com/DAB-LABS/HAIR/pull/409)，是否已发布请查看上游；不是普通红外导入的前提。仅用于自有或获授权的家电，库中不收录门禁、门锁、车钥匙、车库门、安防或滚动码。

## 4. 许可与贡献

项目原创整理、索引、文档及工具采用 **GPL-3.0-only**（[LICENSE](LICENSE)）。来自第三方的码表保留 MIT / CC0 原始声明；详见 [NOTICE.md](NOTICE.md) 和 [LICENSES](LICENSES/)；不得删除原作者版权和许可证。仅作为链接引用的来源不被重新授权。

欢迎提交新的、可合法公开的家电码表、实测结果、索引修正。见 [CONTRIBUTING.md](CONTRIBUTING.md)。本项目非 HAIR、Home Assistant 或原家电厂商的官方码库。
