# arcloom-policy-basic

启用 `policy-basic`，通过 `policy.search@1` 提供本地政策检索。传入字符串，返回带资料编号的文本或 `None`。

## 安装和验证

Python 3.9+。在当前仓库根目录运行。下列命令假设依赖仓库已按原名检出到同级目录。

```shell
python -m pip install ../arcloom .
python -m unittest discover -s tests -v
```

[ArcLoom 核心](https://github.com/LittleBlacky/arcloom)
