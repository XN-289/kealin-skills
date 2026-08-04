# CI/CD 流水线与密钥模板

> 流水线幂等可重放、密钥不落明文、失败可定位、破坏性步骤需确认。复制替换 `<...>`。

## 流水线阶段模板

```markdown
## 阶段（每步独立可缓存、失败即停并报具体原因）
1. lint          → 风格/静态检查（零错才放行）
2. build         → 构建（缓存依赖与产物，lockfile hash 作 key）
3. test          → 单元 + 集成（全绿 + 覆盖 >= N%）
4. security      → SAST + 依赖扫描 + 密钥检测
5. pack          → 打包镜像/制品
6. deploy        → 部署（需审批/限定分支）

## 门禁规则（基于可验证条件，不靠人感觉）
- test 全绿 AND 覆盖 >= N% AND lint 零错 → 才放行
- security 的 Critical/High → 阻断
```

## 密钥管理清单

- [ ] 用平台 secrets（GitHub Secrets / GitLab CI Variables），不写进 yaml/代码
- [ ] 最小权限 token（只授任务所需 scope，定期轮换）
- [ ] 日志脱敏（secrets 不进日志，失败时不打印命令行含密钥的部分）
- [ ] secrets 不传给 fork PR（防泄露）
- [ ] .env 与 secret 文件在 .gitignore，并加 pre-commit 密钥检测

## GitHub Actions 片段（参考，标平台与版本）

```yaml
# 引用时标平台与版本，语法随版本变，以本地文档为准
jobs:
  gate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with: { node-version: 20, cache: pnpm }
      - run: pnpm install --frozen-lockfile
      - run: pnpm lint
      - run: pnpm test --coverage
      - run: pnpm typecheck
  deploy-prod:
    needs: gate
    if: github.ref == 'refs/heads/main'  # 限定分支
    environment: production              # 需审批（environment protection）
    steps:
      - run: ./scripts/deploy.sh
```

## 失败可定位检查

- [ ] 每步输出：阶段名 / 执行命令 / 结果 / 错误摘要
- [ ] 不笼统"build failed"，指明哪一阶段哪个命令
- [ ] 缓存命中日志可追溯（便于排查"重跑就绿"的不可重放问题）

## 回滚预案（部署必须伴随）

- 蓝绿/灰度发布，可快速切回旧版。
- DB 迁移先向后兼容（加列不删列），删列推迟到确认稳定。
- 回滚演练：定期演练确认回滚真能用，而非纸面上能。
- 一键回滚命令写入文档，紧急时不靠记忆。

## 幂等可重放检查
- [ ] 固定依赖版本（lockfile frozen）
- [ ] 同输入同结果，不靠"重跑碰运气"
- [ ] 缓存命中不应掩盖真问题（失败不靠重试变绿）
