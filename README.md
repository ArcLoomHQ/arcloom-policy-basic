# arcloom-policy-basic

通过 policy.search@1 暴露本地关键词检索，返回带来源的政策片段。

**Python 3.9+** · [版本 0.1.0](pyproject.toml) · [源码](src/) · [ArcLoom 内核](https://github.com/ArcLoomHQ/arcloom) · [Apache-2.0](LICENSE)

## 安装

在 [ArcLoomHQ](https://github.com/ArcLoomHQ) 下检出以下依赖仓库，与本仓库放在同一级目录。安装命令包含下方示例和测试所需的本地组件。

[arcloom](https://github.com/ArcLoomHQ/arcloom)

激活虚拟环境，在本仓库根目录执行。

```shell
python -m pip install ../arcloom .
```

## 快速开始

比较命中和未命中的查询。将以下代码保存到临时目录下的 `demo.py`，用当前环境执行 `python demo.py`。

```python
from arcloom_policy_basic import basic_search

print("returns#1" in basic_search("return"), basic_search("other"))
```

预期输出

```text
True None
```

## 使用说明

启用 `policy-basic`，通过 `policy.search@1` 提供本地政策检索。传入字符串，返回带资料编号的文本或 `None`。

## 测试与验证

在仓库根目录运行[测试用例](tests/)。

```shell
python -m unittest discover -s tests -v
```

上面的快速示例和回归测试不需要远程模型凭据。提交问题时请附上 Python 版本、最小输入和预期结果，并删去本地凭据与用户数据。

## 许可证

本项目采用 [Apache License 2.0](LICENSE)，SPDX 标识为 `Apache-2.0`。
