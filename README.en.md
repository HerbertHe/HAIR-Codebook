# HAIR-Codebook

[中文](README.md) · [Browse by appliance and brand](INDEX.md)

A community appliance codebook for China and other markets, ready to import into [HAIR](https://github.com/DAB-LABS/HAIR) for Home Assistant. The first snapshot contains 7,477 IR wigs and six nominal 433.92 MHz RF wigs (45 RF commands). A 315 MHz projection-screen reference is linked only because its forum license is not GPL-compatible. Individual model compatibility is not guaranteed. All distributed files passed offline HAIR format parsing; physical testing is not implied.

## Find and import
1. Pick a category and brand from [INDEX.md](INDEX.md), or search the UTF-8 CSV index using brand, model, source ID and frequency.
2. Download the chosen raw `.wig.json`; alternatively download and extract the repository ZIP. Do not import the ZIP or CSV into HAIR.
3. Install HAIR per its official [README](https://github.com/DAB-LABS/HAIR#install) and connect supported IR/RF hardware.
4. In HAIR Closet, browse or drop the wig file. Check the receipt and choose CLIP to test on your own matching hardware.
5. Select USE → Make a Device (emitter) or Make a Remote (receiver), then Create. For air conditioners, prefer a complete climate state matrix. Record real-world testing via Fit This Wig.
6. For RF, select the correct frequency; frequency alone does not establish compatible addressing, modulation, pairing or timing. Do not use this library for access control, security or rolling-code devices.

The project is a data collection, not a Home Assistant integration. Tested offline against HAIR 1.8.0 source snapshot 8ebb5fce58028a5839bc41c496e764569fc96d59. See the Chinese README for detailed coverage, limitations and links.

Project-original documentation, tooling and compilation are GPL-3.0-only; third-party data retains its license attribution. See [NOTICE.md](NOTICE.md), [LICENSE](LICENSE) and [CONTRIBUTING.md](CONTRIBUTING.md).
