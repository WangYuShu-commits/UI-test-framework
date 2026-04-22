# Git 分类管理指南（接口自动化 + UI 自动化）

这个仓库可以同时管理多套自动化代码，建议用「目录 + 分支 + 提交规范」三层分类。

## 1) 目录分类（代码物理隔离）

建议在仓库中按业务类型拆分目录，例如：

```text
POM/
api_framework/      # 接口自动化框架
ui_framework/       # UI 自动化框架
```

如果你暂时不想大改目录，也可以先保持当前结构，仅通过分支和提交信息分类。

## 2) 分支分类（开发过程隔离）

推荐分支命名：

- `feature/api-framework-xxx`
- `feature/ui-framework-xxx`
- `fix/api-framework-xxx`
- `fix/ui-framework-xxx`

示例：

```bash
git checkout -b feature/ui-framework-login
```

## 3) 提交信息分类（历史记录清晰）

建议统一使用前缀：

- `feat(api): 新增接口鉴权封装`
- `feat(ui): 新增登录页元素定位层`
- `fix(api): 修复 token 过期重试逻辑`
- `fix(ui): 修复点击等待超时问题`
- `chore(common): 调整公共配置`

这样在 `git log` 里一眼就能看出每次提交属于哪个模块。

## 4) 只提交某一类改动（避免混提交）

当你同时改了接口和 UI 代码时，按文件选择提交：

```bash
# 先提交 UI 相关文件
git add POM/ui_framework
git commit -m "feat(ui): 新增登录页面对象模型"

# 再提交 API 相关文件
git add POM/api_framework
git commit -m "feat(api): 新增用户查询接口封装"
```

如果是零散文件，也可以一个个 `git add <file>`。

## 5) 建议的协作流程

1. 从主分支拉最新代码：`git checkout main && git pull`
2. 创建功能分支：`git checkout -b feature/ui-framework-xxx`
3. 开发并按模块提交（小步提交）
4. 推送分支并发起合并请求
5. 合并后删除已完成分支

## 6) 版本标记（可选）

重要里程碑可以打标签：

- `api-v1.0.0`
- `ui-v1.0.0`

示例：

```bash
git tag ui-v1.0.0
git push origin ui-v1.0.0
```

## 7) 你当前仓库的落地建议

- 短期：先执行「分支 + 提交信息」分类，不改旧目录。
- 中期：逐步把接口自动化和 UI 自动化沉淀到 `api_framework/`、`ui_framework/`。
- 长期：配合 `tag` 做版本管理，形成可回溯发布节点。
