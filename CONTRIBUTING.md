# 贡献指南 (Contributing Guide)

欢迎通过 Issue 或 Pull Request 参与 `open-source-lab` 的改进！

## 参与流程

1. **Fork 本仓库**到你的个人账号下。
2. **克隆并新建功能分支**（请勿直接在 `main` 分支修改）：
   ```bash
   git clone <你的 Fork 仓库地址>
   cd open-source-lab
   git checkout -b feat/your-feature-name
   ```
3. **编写代码并运行单元测试**：
   ```bash
   python -m unittest discover -s tests -v
   ```
4. **遵循 Conventional Commits 规范提交**：
   - `feat: 新增功能`
   - `fix: 修复缺陷`
   - `docs: 完善文档`
   - `test: 补充测试`
5. **推送分支并发起 Pull Request**：在 PR 描述中说明修改背景、变更内容和测试结果。

## 开源合规要求

- 请确保你提交的代码和文档为个人原创，或已获得与本项目 `MIT` 许可证兼容的合法授权。
- 提交 PR 即表示你同意所贡献内容按照本项目根目录的 `LICENSE`（MIT License）对外发布。
