# open-source-lab

![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)
![Python: 3.8+](https://img.shields.io/badge/Python-3.8%2B-green.svg)
![Dependencies: Zero](https://img.shields.io/badge/Dependencies-Stdlib%20Only-brightgreen.svg)

`open-source-lab` 是一个面向开源工程实践的轻量级命令行工具项目，用于检查本地代码仓库的开源规范完整度（`README.md`、`LICENSE`、`.gitignore`、`CONTRIBUTING.md`、`COMPLIANCE.md`），识别常见开源许可证，并对项目与第三方依赖之间的**许可证兼容性进行合规判断**。

本项目同时作为开源课程实验仓库，完整演示了 GitHub / Gitee 公开仓库建设、规范 `README` 编写、开源许可证选型与合规判断流程。

---

## 功能特性

- **仓库开源健康度检查**：自动检测仓库核心文档与元数据文件，输出健康度评分与发布就绪状态。
- **常见开源许可证识别**：支持自动识别 `MIT`、`Apache-2.0`、`MulanPSL-2.0`、`GPL-3.0`、`BSD-3-Clause`。
- **许可证合规兼容性判断**：评估本项目许可证与第三方依赖许可证的组合是否兼容，并给出合规建议。
- **零第三方依赖**：纯 Python 标准库实现，无外部依赖合规风险，开箱即用。

---

## 环境要求

- Python 3.8 及以上版本（无需安装任何第三方依赖包）

---

## 快速开始

### 1. 克隆仓库

```bash
# GitHub
git clone https://github.com/19709830982/open-source-lab.git

# 或 Gitee
git clone https://gitee.com/Wangziliang9225/open-source-lab.git

cd open-source-lab
```

### 2. 检查仓库规范完整度

```bash
python -m src.license_checker inspect .
```

输出示例：

```json
{
  "repository": ".../open-source-lab",
  "files": {
    "README.md": true,
    "LICENSE": true,
    ".gitignore": true,
    "CONTRIBUTING.md": true,
    "COMPLIANCE.md": true
  },
  "detected_license": "MIT",
  "health_score": "5/5",
  "is_ready_for_open_source": true
}
```

### 3. 判断许可证合规兼容性

```bash
# 宽松兼容示例：MIT 项目引入 Apache-2.0 依赖
python -m src.license_checker compat --project MIT --dep Apache-2.0

# 传染性冲突示例：MIT 项目引入 GPL-3.0 依赖
python -m src.license_checker compat --project MIT --dep GPL-3.0
```

### 4. 运行单元测试

```bash
python -m unittest discover -s tests -v
```

---

## 项目结构

```text
open-source-lab/
├── src/
│   ├── __init__.py
│   └── license_checker.py      # 仓库自检与许可证合规判断 CLI 工具
├── tests/
│   └── test_license_checker.py # 单元测试
├── COMPLIANCE.md               # 开源许可证选型与合规判断说明
├── CONTRIBUTING.md             # 开源社区贡献指南
├── LICENSE                     # MIT 开源许可证
├── README.md                   # 项目说明文档
└── .gitignore                  # Git 忽略规则
```

---

## 开源合规与许可证说明

- 本项目采用 **[MIT License](./LICENSE)** 开源发布。
- 关于本项目为什么选择 MIT、主流开源许可证（MIT / BSD-3-Clause / Apache-2.0 / MulanPSL-2.0 / GPL-3.0）的对比，以及常见开发场景的合规判断依据，请查阅 **[COMPLIANCE.md](./COMPLIANCE.md)**。

---

## 参与贡献

欢迎提交 Issue 或 Pull Request 完善更多许可证识别与合规规则，具体规范请参考 **[CONTRIBUTING.md](./CONTRIBUTING.md)**。
