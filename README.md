# 实验结果 v2

本仓库保存 `实验结果_v2.zip` 的实验结果。原始文件大小为 **2,936,860,232 字节**。

## 完整数据下载

在 [v2 Release](../../releases/tag/v2) 下载两个分卷：

- `experiment-results-v2.zip.part001`（1,610,612,736 字节）
- `experiment-results-v2.zip.part002`（1,326,247,496 字节）

分卷按字节切分，合并后与原始压缩包完全相同。请下载本仓库中的 `restore.py` 和 `manifest.json`，与两个分卷放到同一文件夹，然后运行：

```sh
python restore.py
```

脚本会验证每个分卷及合并文件的 SHA-256，生成 `实验结果_v2.zip`，再用常规解压工具解压即可。

原始压缩包 SHA-256：

```text
6050ff95f07f24e6a7f8eb43e2e532211f0340b2f4d2e2a2592870f343484374
```

## 内容

- `run_01`、`run_02`：各包含 `regularized` 和 `strict` 两组结果。
- 仓库内可直接查看配置、训练历史、验证集预测及汇总数据。
- `best.pt`、`last.pt` 等模型权重完整保存在 Release 分卷中。
- `manifest.json` 列出原始压缩包内所有文件、大小及分卷校验信息。

完整压缩包超过 GitHub Release 单文件 2 GiB 限制，因此采用两个分卷保存。
