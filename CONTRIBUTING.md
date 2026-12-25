# 贡献码表 / Contributing

欢迎贡献自己持有的家用电器遥控器的 Wig。请提供设备品牌、准确型号、地区、IR/RF 频率、按键功能、实测范围、来源和明确的 GPL-3.0-only 或兼容许可证。优先提交在 HAIR 中导出并实测的文件；保留未经实测的状态标记，不要伪造厂家型号或 Perfect Fit。

- 根据现有分类放置文件，并更新主 CSV 及类别 CSV 索引。
- RF 只接受获授权的家电固定码；不接受门禁、门锁、汽车钥匙、车库门、安防、滚动码或批量地址扫描码。
- 不提交 HA 配置、设备序列号、账号、账号密钥、本地 IP、个人信息、私人捕获日志。
- 若基于第三方数据，附原始链接、明确兼容许可与版权声明；无兼容授权仅提供链接。
- 提交前运行 `python3 scripts/validate_index.py` 检查数据与索引一致性，并报告实际 HAIR 导入结果。

English: Include the device brand/model, frequency, tested buttons, provenance, and a GPL-compatible license. Preserve third-party notices. Submit only authorized appliance codes, never credentials or security/access-control captures.
