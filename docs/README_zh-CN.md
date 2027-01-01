# 评测文档

[GigaCompass](../README_zh-CN.md) · [评测结果](../results/s2s/README.md) · [English](README.md)

初次使用请从 [FDB v3.0 离线示例](../README_zh-CN.md#catalog)开始。已有产物时先[选择复算或回放方式](s2s-runner_zh-CN.md#verification)。

| 文档 | 内容 |
| --- | --- |
| [20 个基准的评测说明](../tasks/s2s/benchmarks/README_zh-CN.md) | 数据版本、输入、运行参数、判分依据、与上游的差异和离线检查 |
| [FDB v3.0 快速开始](../README_zh-CN.md#catalog) | 查询、离线示例和预检 |
| [20 个基准的一键跑测](s2s-runner_zh-CN.md) | 标准输入、模型依赖、推理与汇总 |
| [扩展与贡献](extensions.md) | 注册新模型、Provider 和 Benchmark |
| [执行协议](execution.md) | 多轮、流式、工具环境与离线演练 |
| [离线回放](trials.md) | 20 项本地样例和判分字段 |
| [批量音频采集](collection.md) | 模型服务模拟、录音校验和离线计分 |
| [提交与复核](review.md) | 脱敏结果包、资格判断和候选榜单 |
| [1 月 1 日榜单](../results/s2s/snapshots/2027-01-01/README.md) | 五项能力的计分方法、覆盖情况及完整明细 |
| [语音到语音评测计分方法](methodology.md) | 五项能力的计分方法、指标换算和排名条件 |
| [评测目录](../tasks/s2s/README.md) | 评测基准、样本规模和数据来源 |
| [VoiceBench](voicebench.md) | 语音问答评测与五项平均分复算 |
| [SpeechFCEval](speech-fc.md) | 函数调用评测与准确率复算 |
| [模型接入](providers.md) | 接口定义、示例和返回格式 |
| [贡献指南](../CONTRIBUTING.md) | 提交评测结果与代码的流程 |
| [如何查看模型配置](../results/s2s/records/README.md) | 子集覆盖、推理设置、评分规则与结果更正 |
| [发布检查清单](release.md) | 发布前的验证材料、数据使用范围和榜单部署步骤 |

## 发布在线交互榜单

**发布前请确认整份榜单可以公开。** 网页内嵌全部榜单数据和公开配置 JSON，筛选仅影响展示和表格导出范围。个人账号下的私有仓库需要 GitHub Pro 才能使用 Pages，网站发布后可公开访问。详见 [GitHub Pages 发布说明](https://docs.github.com/zh/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)。

[站点首页](https://speechcolab.github.io/GigaCompass/)和[原有的 /site/ 地址](https://speechcolab.github.io/GigaCompass/site/)展示同一份榜单。每次更新快照后，运行 `python3 scripts/build.py` 生成 `index.html` 和 `site/index.html`，再运行 `python3 scripts/build.py --check` 核对两份文件与快照一致。将生成文件与快照一起提交。

### 从分支发布

当 **Settings → Pages** 的发布源为 **Deploy from a branch**，并选用 `main` 的 `/ (root)` 时，改动合并后 GitHub Pages 会自动更新。仓库首页仍展示 README。此模式还会发布源目录下其他符合条件的文件。

### 仅用 GitHub Actions 发布榜单

如需只发布榜单，可选用以下流程。工作流在两个地址发布同一份网页。

1. 将[部署工作流](../.github/workflows/pages.yml)合并到默认分支 `main`。如需先检查，在当前仓库的 **Actions** 中选择 **Publish leaderboard → Run workflow**，选择 `main`，保持发布选项未勾选。此时只运行检查。
2. 确认可以公开后，由仓库管理员打开当前仓库的 **Settings → Pages**，在 **Build and deployment → Source** 选择 **GitHub Actions**。
3. 打开 **Actions → Publish leaderboard**，点击 **Run workflow**，选择 `main`，勾选 **Publish the reviewed leaderboard and all embedded results publicly**，再点击 **Run workflow**。
4. 等 `deploy` 成功后，打开运行记录中的站点链接，与[冻结总表](../results/s2s/snapshots/2027-01-01/overall.csv)核对模型名称、总分和排名。点击能力分查看计分组，再点击指标查看模型配置，逐个检查四个模块的 CSV 和 JSON 导出。中英文 README 直接链接到仓库内的榜单，部署前也可查看。

后续默认仍需手动发布。要启用自动更新，请参阅[自动部署设置](release.md#optional-automatic-updates)。
