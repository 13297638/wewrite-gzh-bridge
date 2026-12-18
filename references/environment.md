# 受限网络下的可靠通道（参考）

本文件记录网络访问受限时安装依赖、下载仓库的通用做法，作为按需查阅的参考。**常规环境下 Agent 会自动完成依赖安装，通常无需用到这里的内容。**

## 研判原则

遇到「装不上 / 下载失败 / 只有 SKILL.md / 没有 CLI」时，先分清是**工具本身不可用**，还是**本机网络 / 安装方式的问题**。多数情况是后者，换一条通道即可解决，不要急于排除工具。

## GitHub 仓库下载

当 `git clone` 或 zip 下载超时、产出损坏文件时，可改走 GitHub 的 contents API（返回 base64，通常更稳定）：

```bash
python scripts/fetch_github_files.py OWNER REPO \
    --paths "SKILL.md,references/,scripts/" \
    --dest <目标技能目录> \
    [--strip-prefix skills/]
```

内置脚本 `scripts/fetch_github_files.py` 的能力：

- 通过 git tree 接口递归列出仓库全部文件，按 `--paths` 前缀过滤（`/` 结尾表示目录）。
- 逐文件走 contents API 取 base64 写入，带重试。
- `--strip-prefix` 可去掉路径前缀，便于把 `skills/xxx/` 直接装到技能根目录。

若某条通道不通，可尝试切换网络出口（直连 / 代理），先测连通性再决定用哪条。

## pip 依赖安装

当官方源超时或连接重置时，可换用国内镜像并去掉代理：

```bash
python -m pip install <pkg1> <pkg2> \
  -i https://mirrors.aliyun.com/pypi/simple/ \
  --trusted-host mirrors.aliyun.com --timeout 60 --retries 3
```

国内常见镜像：阿里云、清华、豆瓣、USTC，可按实测速度选择。

## 故障排查速查

| 现象 | 常见原因 | 处理方式 |
|---|---|---|
| 仓库 zip 损坏 / 下载中断 | 下载链路不稳定 | 弃用 zip，改走 contents API 逐文件下载 |
| "只有 SKILL.md，没有别的" | 只取了主文件，未拉子目录 | 用 tree 接口列出全部文件再批量拉取 |
| "没有可执行 CLI" | CLI 常从包源单独安装，不在仓库里 | 按工具文档用包管理器安装，用 `python -m <模块>` 调用 |
| pip 反复超时 | 源或代理问题 | 换镜像、去代理；必要时逐个安装依赖 |
